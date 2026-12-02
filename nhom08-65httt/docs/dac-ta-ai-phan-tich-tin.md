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
- CF-009D sẽ thực thi schema, đối chiếu article ID, đoạn trích và các tham chiếu evidence. Tích hợp sau này cần lưu model, phiên bản schema/prompt và hash để truy vết. Dữ liệu thiếu/vô căn cứ chưa được phép xuất bản.

## CF-009C — Prompt phiên bản

`cafeflow.news_event_prompt.build_news_event_prompt()` tạo riêng thông điệp system và JSON nguồn trong thông điệp user. Prompt `news-event-v1` mang SHA-256 của toàn bộ thông điệp system, gồm schema. Builder không gọi mạng hoặc làm thay đổi dữ liệu. Bên gọi chỉ bật `approved_for_external_processing` sau khi xác minh quyền gửi và loại thông tin nhạy cảm. Payload chỉ nhận ID, tiêu đề và trích đoạn đã duyệt, với giới hạn ký tự. Toàn văn, URL, metadata nguồn riêng và dữ liệu nhạy cảm không thuộc payload.

Nội dung tin là dữ liệu không đáng tin cậy. Prompt cấm thi hành chỉ dẫn từ bài, gọi công cụ, truy cập URL, tạo giao dịch và tự điền số/giá/ngày/địa danh/nguồn. Tách vai trong prompt giúp giảm rủi ro nhưng vẫn cần đối chiếu kết quả tại CF-009D. Fixture `src/backend/cafeflow/test_data/news_event_example.json` trong thư mục nhóm là bài giả lập cho unit test. Tập holdout 40 tin giữ riêng. Chưa đo các mục tiêu 80% nhãn đúng và 90% mệnh đề có căn cứ của CF-009G.
