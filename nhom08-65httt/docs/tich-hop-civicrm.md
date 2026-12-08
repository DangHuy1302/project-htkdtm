# Đề xuất tích hợp CiviCRM

## 1. Trạng thái và mục tiêu

Đây là đặc tả mở rộng sau MVP, chưa có mã tích hợp, cấu hình CiviCRM hoặc kết quả chạy thử trong repository. Tài liệu bổ sung quy trình quản lý quan hệ nhà cung cấp cho CafeFlow Market BI; không thay đổi các luồng thu thập giá, thu mua, cảnh báo và BI hiện có.

CafeFlow giữ dữ liệu thị trường, kế hoạch và snapshot chi phí. CiviCRM là nguồn chuẩn cho hồ sơ tổ chức/nhà cung cấp, người liên hệ, quan hệ giữa các tổ chức và lịch sử tương tác. Giai đoạn đầu chỉ liên kết nhà cung cấp dạng `Organization` với kế hoạch thu mua; chưa đồng bộ cá nhân, email, điện thoại, địa chỉ, khoản đóng góp hoặc giao dịch mua hàng.

## 2. Phạm vi đề xuất

### Giai đoạn 1 — Tra cứu và liên kết chỉ đọc

- Người có quyền tạo/sửa kế hoạch tìm một tổ chức đang hoạt động trong CiviCRM và gắn tổ chức đó vào kế hoạch.
- CafeFlow lưu ID liên hệ CiviCRM cùng tên hiển thị cần cho trang kế hoạch, mã CiviCRM và thời điểm làm mới. ID là khóa liên kết; CiviCRM giữ quyền sửa hồ sơ.
- Một bản ghi liên kết tổ chức được dùng lại ở nhiều kế hoạch. ID CiviCRM duy nhất trong bảng liên kết để tránh tạo hai bản sao cùng đối tác.
- Trang kế hoạch mở hồ sơ tổ chức trong CiviCRM bằng URL cơ sở do quản trị viên cấu hình; không tự tạo URL từ dữ liệu không tin cậy.
- Nếu CiviCRM tạm thời không truy cập được, trang vẫn đọc được kế hoạch và snapshot đã lưu. Trường liên kết hiển thị trạng thái chưa đồng bộ để người dùng thử lại.

### Giai đoạn 2 — Ghi hoạt động có chủ đích

Sau khi giai đoạn 1 được xác nhận, có thể cho phép người dùng ghi một hoạt động như cuộc gọi hoặc cuộc họp vào timeline của tổ chức trong CiviCRM. Người dùng xem nội dung và xác nhận trước khi gửi. Mỗi thao tác ghi cần mã idempotency/định danh nguồn để không tạo hoạt động lặp khi mạng trả lỗi sau khi CiviCRM đã nhận request.

Không tự tạo hoặc gửi email, không tự đồng bộ toàn bộ danh bạ và không tự chuyển kế hoạch thành đơn mua hàng.

## 3. Luồng và trách nhiệm dữ liệu

1. Người dùng tìm tổ chức từ biểu mẫu kế hoạch trong CafeFlow.
2. Backend CafeFlow gọi API CiviCRM qua HTTPS bằng tài khoản dịch vụ giới hạn quyền; trình duyệt không nhận API key.
3. Backend kiểm tra `contact_type=Organization`, trạng thái chưa xóa và các trường được phép hiển thị. API Explorer của chính môi trường CiviCRM là nguồn xác nhận trường và quyền thực tế.
4. Khi người dùng chọn tổ chức, CafeFlow lưu ID ngoài và metadata hiển thị tối thiểu. Các thay đổi sau này của hồ sơ được làm mới từ CiviCRM; không sửa ngược từ CafeFlow.
5. Nếu sau này bật giai đoạn 2, backend tạo Activity sau thao tác xác nhận và ghi audit gồm người thao tác, tổ chức, loại hoạt động, thời điểm, request ID và kết quả. Không ghi token hoặc payload nhạy cảm vào log.

| Dữ liệu | Hệ thống chuẩn | Dữ liệu CafeFlow được phép giữ |
| --- | --- | --- |
| Tên và trạng thái tổ chức | CiviCRM | ID, tên hiển thị tối thiểu, trạng thái liên kết, mốc đồng bộ |
| Người liên hệ và thông tin riêng | CiviCRM | Không sao chép trong giai đoạn 1 |
| Giá thị trường và tỷ giá | CafeFlow | Dữ liệu hiện có |
| Kế hoạch và snapshot chi phí | CafeFlow | Dữ liệu hiện có; thêm tham chiếu ID tổ chức nếu được duyệt |
| Lịch sử tương tác | CiviCRM | Chỉ lưu mã kết quả/ID hoạt động khi giai đoạn 2 được bật |

## 4. Kiến trúc kỹ thuật dự kiến

- Tạo app Django riêng, ví dụ `crm_integration`, để cô lập client HTTP, cấu hình, quyền và trạng thái đồng bộ khỏi app `procurement`.
- Backend gọi CiviCRM APIv4 REST. APIv4 là phiên bản được tài liệu CiviCRM khuyến nghị cho tích hợp mới; dùng API Explorer trên đúng bản cài đặt để xác nhận entity, trường và quyền trước khi viết client. Xem [CiviCRM API](https://docs.civicrm.org/dev/en/latest/api/) và [APIv4 REST](https://docs.civicrm.org/dev/en/latest/api/v4/rest/).
- Dùng AuthX với credential của tài khoản dịch vụ riêng, quyền tối thiểu chỉ đọc Contact trong giai đoạn 1. Chỉ cấp quyền ghi Activity khi triển khai giai đoạn 2. Gửi credential qua header xác thực HTTPS; không đặt token trong URL, source control, frontend hoặc workflow đã export. Xem [CiviCRM AuthX](https://docs.civicrm.org/dev/en/latest/framework/authx/) và [hướng dẫn API keys](https://docs.civicrm.org/sysadmin/en/latest/setup/api-keys/).
- Thêm cấu hình phía server vào `.env` cục bộ và `.env.example` khi bắt đầu triển khai: `CIVICRM_API_BASE_URL`, `CIVICRM_API_TOKEN`, `CIVICRM_TIMEOUT_SECONDS` và `CAFEFLOW_CIVICRM_ENABLED`. Không đặt giá trị thật trong tệp mẫu hoặc Git.
- Backend giới hạn thời gian chờ, phân trang, số lần thử lại cho request đọc. Request ghi không tự gửi lại nếu kết quả chưa rõ; trước khi thử lại phải đối soát bằng ID/idempotency key.
- Không kết nối thẳng vào database của CiviCRM, không đưa dữ liệu liên hệ vào Superset và không dùng n8n làm nơi lưu token/payload. Nếu cần làm mới danh sách theo lịch, n8n chỉ gọi endpoint nội bộ đã xác thực của CafeFlow.

## 5. Mô hình và giao diện CafeFlow cần bổ sung

Khi bắt đầu triển khai, đề xuất tạo model `CivicrmOrganizationLink` với tối thiểu:

- `civicrm_contact_id`: số nguyên dương, duy nhất, lấy từ CiviCRM.
- `display_name`: tên tổ chức tối thiểu để trang kế hoạch vẫn đọc được khi CiviCRM tạm gián đoạn.
- `is_active`: trạng thái liên kết ở CafeFlow; không xóa hồ sơ khỏi CiviCRM.
- `last_synced_at`, `last_sync_status` và `last_sync_error_code`: theo dõi đồng bộ, không lưu nội dung lỗi hoặc phản hồi nhạy cảm.
- Tham chiếu tùy chọn từ kế hoạch thu mua tới bản ghi liên kết; lịch sử snapshot cũ không bị sửa khi tên/liên kết thay đổi.

API dự kiến của CafeFlow:

- `GET /api/v1/crm/organizations/?q=...`: tìm tổ chức qua backend, trả danh sách rút gọn có phân trang.
- `POST /api/v1/plans/{id}/organization/`: gắn hoặc bỏ liên kết theo quyền sở hữu kế hoạch và phiên bản hiện tại.
- `GET /api/v1/plans/{id}/organization/`: đọc ID, tên hiển thị và trạng thái đồng bộ.

Đường dẫn và payload trên là hợp đồng dự kiến, không phải endpoint đã có. Không trả credential, trường cá nhân không cần thiết hay raw response của CiviCRM.

## 6. Quyền, lỗi và xử lý dữ liệu

- Chỉ Admin/Analyst có quyền sửa kế hoạch mới được tìm và gắn tổ chức; API vẫn kiểm tra quyền ở backend.
- Cấm dùng tìm kiếm để liệt kê toàn bộ danh bạ. Yêu cầu tối thiểu độ dài truy vấn, phân trang và giới hạn số kết quả.
- Mặc định chỉ trả `contact_id`, `display_name`, `contact_type`, trạng thái cần thiết; không lấy email, số điện thoại, địa chỉ, ngày sinh hoặc ghi chú.
- Dữ liệu CiviCRM không được đưa vào prompt AI, log chung hoặc view BI.
- Lỗi xác thực/quyền trả trạng thái tích hợp riêng và không làm lộ chi tiết nội bộ. Lỗi mạng/5xx không xóa liên kết đã lưu. Đối tác bị ngừng hoạt động giữ tham chiếu lịch sử nhưng không cho chọn mới.
- Xác định thời hạn lưu và quy trình xóa/ẩn dữ liệu cache trước khi chạy với dữ liệu thật. Chỉ lưu trường đã được chủ sở hữu dữ liệu cho phép.

## 7. Kế hoạch triển khai và tiêu chí chấp nhận

1. Nhóm dựng CiviCRM thử nghiệm riêng và xác nhận phiên bản, URL HTTPS, AuthX, tài khoản dịch vụ, entity/field, quyền, dữ liệu mẫu và chính sách dữ liệu.
2. Triển khai client chỉ đọc và kiểm tra kết nối, xác thực, quyền bị từ chối, timeout, phân trang, tổ chức ngừng hoạt động và phản hồi thiếu trường.
3. Thêm migration, API tìm kiếm và giao diện liên kết kế hoạch. Kiểm tra phân quyền Admin/Analyst, kế hoạch thuộc người khác, liên kết trùng, CiviCRM gián đoạn và giữ nguyên snapshot lịch sử.
4. Chỉ sau khi có duyệt nghiệp vụ mới triển khai Activity ghi từ CafeFlow, với xác nhận người dùng, chống trùng, audit và đối soát khi kết quả request không rõ.
5. Chạy thử trên dữ liệu giả lập; lưu minh chứng chạy và danh sách lỗi đã biết. Cập nhật trạng thái README sau khi có bằng chứng môi trường, không ghi đặc tả này là đã triển khai.

## 8. Quyết định còn cần nhóm chốt

- CiviCRM sẽ quản lý nhà cung cấp, hợp tác xã hay cả người liên hệ cá nhân?
- Tên tổ chức có được phép cache ở CafeFlow không, và ai chịu trách nhiệm cập nhật/xóa liên kết?
- Giai đoạn đầu có cần ghi Activity hay chỉ tra cứu và gắn ID?
- Môi trường thử nghiệm, người quản trị CiviCRM, quyền API và thời hạn lưu dữ liệu là gì?

Cho tới khi các câu hỏi trên được chốt và có môi trường thử nghiệm, phần này giữ trạng thái đề xuất ngoài MVP.
