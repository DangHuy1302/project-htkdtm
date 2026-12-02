# Hợp đồng nền tảng AI phân tích tin R10

CF-009A–C cung cấp ranh giới LLM, schema và prompt. Luồng thu thập, gọi provider, kiểm chứng dẫn chứng và lưu kết quả chưa được nối vào ứng dụng.

## CF-009A — Cấu hình và ranh giới LLM

Module `cafeflow.llm_service` dùng dependency `requests` đã có. `LLMConfig.from_env()` đọc `CAFEFLOW_LLM_PROVIDER`, `CAFEFLOW_LLM_MODEL`, `CAFEFLOW_LLM_API_KEY` và hai tùy chọn `CAFEFLOW_LLM_TIMEOUT_SECONDS` (mặc định 10, tối đa 30 giây mỗi connect/read) và `CAFEFLOW_LLM_MAX_RETRIES` (mặc định 1, từ 0 đến 2 lần retry). Cấu hình chỉ được đọc khi lớp gọi yêu cầu. Giữ khóa trong môi trường cục bộ hoặc kho bí mật.

Chọn một transport triển khai `LLMTransport` khi nhóm chốt nhà cung cấp/model. Transport nhận vai trò system/user, phải áp dụng timeout, tắt retry nội bộ, giữ TLS, ánh xạ lỗi HTTP/mạng sang exception của requests và chỉ trả chuỗi nội dung model. Chưa có adapter vendor, endpoint hoặc SDK mới. Tests truyền transport giả lập và không gọi API thật.

`LLMService.complete_json()` yêu cầu JSON object thuần. Retry lỗi timeout, kết nối, HTTP 429 và 5xx với backoff 0,5 rồi 1 giây nếu được cấu hình. Lỗi cấu hình, xác thực, yêu cầu bị từ chối, TLS và đầu ra sai JSON kết thúc ngay. Lớp gọi dùng `LLMError.code` và không trả dữ liệu dự phòng. Giới hạn parse là 64.000 ký tự; adapter sẽ cần giới hạn đọc phản hồi trước khi trả chuỗi. Không ghi payload hoặc dữ liệu upstream vào log.

## CF-009B — Taxonomy và schema

`cafeflow.news_analysis_schema.news_analysis_schema()` cung cấp JSON Schema Draft 2020-12, version `1.0.0`. Năm mã theo đề cương: `supply_demand` (cung cầu), `weather_crop` (thời tiết/mùa vụ), `exports` (xuất khẩu), `policy` (chính sách), `other` (yếu tố khác). Đây là nhãn AI; giữ nguyên `NewsArticle.topic` từ nguồn.

- `article_id` là định danh bài do hệ thống cấp. Khi tích hợp, nối lại metadata nguồn bằng ID; URL, nội dung gốc và thời điểm thu thập vẫn do backend quản lý.
- `relevant` là true, false hoặc null khi thiếu căn cứ. Chỉ tạo chủ đề/sự kiện/dẫn chứng cho bài liên quan. Mỗi trường đơn chưa biết dùng null, danh sách không có mục dùng rỗng. Giữ nguyên số và đơn vị trích xuất trong `reported_value`.
- `assertion_kind` phân biệt sự kiện được tường thuật với nhận định do nguồn nêu. `market_impact_inference` là suy luận riêng của AI, có tham chiếu evidence ID. Dẫn chứng gồm mã cục bộ trong bài, trường nguồn và trích đoạn nguyên văn.
- CF-009D thực thi schema, đối chiếu article ID, đoạn trích và các tham chiếu evidence. Tích hợp sau này cần lưu model, phiên bản schema/prompt và hash để truy vết. Dữ liệu thiếu/vô căn cứ chưa được phép xuất bản.

## CF-009C — Prompt phiên bản

`cafeflow.news_event_prompt.build_news_event_prompt()` tạo riêng thông điệp system và JSON nguồn trong thông điệp user. Prompt `news-event-v1` mang SHA-256 của toàn bộ thông điệp system, gồm schema. Builder không gọi mạng hoặc làm thay đổi dữ liệu. Bên gọi chỉ bật `approved_for_external_processing` sau khi xác minh quyền gửi và loại thông tin nhạy cảm. Payload chỉ nhận ID, tiêu đề và trích đoạn đã duyệt, với giới hạn ký tự. Toàn văn, URL, metadata nguồn riêng và dữ liệu nhạy cảm không thuộc payload.

Nội dung tin là dữ liệu không đáng tin cậy. Prompt cấm thi hành chỉ dẫn từ bài, gọi công cụ, truy cập URL, tạo giao dịch và tự điền số/giá/ngày/địa danh/nguồn. Tách vai trong prompt giúp giảm rủi ro nhưng vẫn cần đối chiếu kết quả tại CF-009D. Fixture `src/backend/cafeflow/test_data/news_event_example.json` trong thư mục nhóm là bài giả lập cho unit test. Tập holdout 40 tin giữ riêng. Chưa đo các mục tiêu 80% nhãn đúng và 90% mệnh đề có căn cứ của CF-009G.

## CF-009D — Kiểm tra JSON và dẫn chứng

`cafeflow.news_analysis_validator.validate_news_analysis(response, article_id=…, title=…, excerpt=…)` nhận JSON thô hoặc object từ parser nghiêm ngặt của `LLMService`. Đầu vào bài phải là đúng ID và hai trường văn bản đã cấp cho prompt. JSON thô tối đa 64.000 ký tự, chỉ nhận object, từ chối key trùng, số JSON không hữu hạn và dữ liệu ngoài schema. Với object đã parse, key trùng phải được phát hiện ở bước parse. Module kiểm tra các từ khóa của schema v1.0.0 hiện tại, không cần thêm dependency.

Kết quả bất biến có `valid`, `error` và `semantic_review`. Lỗi đầu tiên có `code` và đường dẫn trường, ví dụ `unknown_topic` tại `$.topics[0]`, `article_mismatch` tại `$.article_id`, `duplicate_evidence_id`, `quote_not_found` hoặc `unknown_evidence_id`. Lỗi parse không định vị được trường con dùng `$`. Không đưa key lạ, giá trị, nội dung nguồn hoặc chi tiết parser vào lỗi. Kết quả thất bại phải bị chặn trước khi ứng dụng dùng như phân tích thành công.

- Nhãn `e1`, `e2` là nhãn trong một phản hồi theo hợp đồng v1, không phải ID từ database hay nguồn tin. Chỉ chấp nhận nhãn đúng dạng, duy nhất, gắn với bài hiện tại thông qua trích dẫn có thật trong đúng `title` hoặc `excerpt`. Suy luận chỉ tham chiếu nhãn đã đối chiếu trong cùng phản hồi.
- Đối chiếu trích dẫn liên tục theo Unicode NFC và gom khoảng trắng, giữ nguyên dấu, chữ hoa/thường và dấu câu. Số/đơn vị của `reported_value` phải xuất hiện cùng nhau trong trích dẫn; không tự quy đổi. Ngày sự kiện phải là ngày lịch hợp lệ và có trong dẫn chứng theo ISO hoặc dạng tiếng Việt rõ ràng (`ngày D/M/YYYY`, `D tháng M năm YYYY`). Kiểm tra các token số/đơn vị nhận diện được trong mô tả và suy luận; suy luận dùng các trích dẫn mà nó tham chiếu.
- `semantic_review` chỉ ra phần cần rà lại, gồm liên quan/chủ đề, mệnh đề có thực sự được dẫn chứng hỗ trợ, phân biệt sự kiện/nhận định nguồn và suy luận tác động nếu có. Một đoạn trích đúng có thể chứa chỉ dẫn độc hại, phủ định hoặc lời đồn. Validator chỉ xử lý nó như văn bản. Các phép kiểm tất định không xác nhận sự thật, quan hệ nhân quả, cách gán nhãn hay mọi cách biểu diễn số và ngày. Dùng đánh giá độc lập CF-009G cho các phần này.

## CF-009E–F — Hợp đồng lưu trữ cần Huy và Hiếu chốt

Nhánh nhóm hiện chỉ có model `NewsArticle`, chưa có model lưu phân tích AI. `cafeflow.news_analysis_pipeline` điều phối một bài qua cổng lưu trữ độc lập, mới kiểm thử bằng mock transport và kho trong bộ nhớ. Chưa đăng ký adapter PostgreSQL, worker, API hoặc workflow. Không đưa kết quả fixture vào dữ liệu vận hành.

- Bên gọi chụp ID, `content_hash`, `quality_status` và đúng tiêu đề/trích đoạn được phép gửi từ cùng phiên bản `NewsArticle`. `valid` và `partial` được xét, với điều kiện vẫn có tiêu đề/trích đoạn hợp lệ theo prompt và quyền xử lý đã xác nhận tường minh. `quality_status` chỉ phản ánh metadata, quyền sử dụng nội dung phải được xác minh riêng.
- Lưu liên kết bài, content hash tại nguồn, hash của input JSON thực gửi, provider/model, phiên bản schema/prompt, prompt hash, thời điểm phân tích UTC và trạng thái. Thành công chỉ ghi JSON và dẫn chứng đã qua validator cùng dấu hiệu cần rà ngữ nghĩa. Thất bại chỉ ghi mã lỗi/vị trí; không ghi phản hồi thô. Kho không nhận API key, prompt chứa nội dung nguồn hoặc toàn văn.
- `dedup_key` là SHA-256 từ article ID, content hash, hash input, provider/model, schema version, prompt version/hash. Khóa không dùng giờ chạy. Cùng khóa thì bỏ qua, kể cả khi một claim đang xử lý. Phiên bản mới tạo lịch sử riêng. Provider/model trong service là cấu hình chuyển tới transport. Khi chạy thật phải chốt model đã ghim hoặc bổ sung cách ghi model thực do provider xác nhận nếu dùng alias.
- Adapter tương lai cần unique constraint trên `dedup_key`. `reserve()` phải giành claim nguyên tử và commit trước khi gọi LLM. `finish()` cập nhật có điều kiện theo claim còn hiệu lực và commit trước khi trả thành công. Caller không bọc toàn luồng trong một transaction, kể cả transaction theo request. Không thay phiên bản kết quả cũ khi nội dung/schema/model/prompt đổi.
- Cần chốt trạng thái đang xử lý/thành công/thất bại, cách đánh dấu lỗi tạm thời, timeout claim, phục hồi tiến trình chết và đồng thời. Service hiện chỉ retry trong một claim theo giới hạn CF-009A, không tự tái chạy cùng khóa sau khi đã ghi thất bại. Adapter cần chống finalize muộn từ claim cũ và kiểm thử bằng hai phiên PostgreSQL; một lần gọi LLM bị gián đoạn sau khi provider nhận có thể phát sinh thêm yêu cầu nếu cho phép phục hồi.

CF-009E chưa có lưu trữ thật. CF-009F chưa chứng minh unique constraint, cạnh tranh trên PostgreSQL hoặc tích hợp luồng tin mới. Cả hai mốc vẫn chờ nghiệm thu phần đó.
