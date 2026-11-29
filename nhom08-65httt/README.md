# CafeFlow Market BI — Nhóm 8

Học phần: Hệ thống Kinh doanh thông minh  
Giảng viên hướng dẫn: TS. Đỗ Oanh Cường  
Nhóm: `nhom08-65httt`

## 1. Trạng thái dự án

Mốc bàn giao `1c45f85` ngày 29/11/2026 có luồng giá chỉ báo ICO và tỷ giá Vietcombank qua PostgreSQL đến API và giao diện. Tổng quan hiển thị giá Robustas, biến động theo hai quan sát hợp lệ, tình trạng nguồn và biểu đồ lịch sử 30/90 ngày/toàn bộ. Mốc đó ghi nhận 43/43 test; sau bổ sung lịch sử và sửa định tuyến URL ICO, toàn bộ 100 test đạt. Xem [nhật ký tiến độ](docs/tien-do-trien-khai.md) và [kịch bản demo TH5](docs/kich-ban-demo.md) để chọn phiên bản và kiểm tra giới hạn.

Ngày 29/11, CSDL Compose cục bộ được bổ sung ICO tháng 9–11/2026: 63 ngày có giá, 315 quan sát qua 5 chuỗi, không có dòng bị loại. Lệnh `collect_ico --months 3` lấy hai PDF lưu trữ và PDF hiện hành, đồng thời báo số ngày hợp lệ từng tháng. Chi tiết nằm trong [biên bản kiểm chứng ICO](docs/kiem-chung-ico.md).

## Chạy luồng ICO trên Windows

Mở Docker Desktop ở chế độ Linux containers nếu dựng Compose. Từ thư mục gốc repository, dùng PowerShell để chuẩn bị `.env` cục bộ. Giữ thông tin đăng nhập đã dùng khi tiếp tục với volume hiện có.

```powershell
Set-Location .\nhom08-65httt\src
if (-not (Test-Path -LiteralPath .env)) {
    $cafeSecret = [Guid]::NewGuid().ToString('N') + [Guid]::NewGuid().ToString('N')
    $cafeDbPassword = [Guid]::NewGuid().ToString('N')
    $cafeN8nToken = [Guid]::NewGuid().ToString('N') + [Guid]::NewGuid().ToString('N')
    (Get-Content -LiteralPath .env.example) |
        ForEach-Object {
            $_ -replace '^DJANGO_SECRET_KEY=$', "DJANGO_SECRET_KEY=$cafeSecret" `
               -replace '^POSTGRES_PASSWORD=$', "POSTGRES_PASSWORD=$cafeDbPassword" `
               -replace '^N8N_INTERNAL_TOKEN=$', "N8N_INTERNAL_TOKEN=$cafeN8nToken"
        } |
        Set-Content -LiteralPath .env -Encoding Ascii
}
```

*(Nếu đã có `.env` từ các mốc trước, bổ sung thêm `N8N_PORT=5678` và một chuỗi ngẫu nhiên cho `N8N_INTERNAL_TOKEN=` vào `.env` cũ, giữ nguyên `DJANGO_SECRET_KEY` và `POSTGRES_PASSWORD` của volume hiện tại.)*

Quay lại thư mục gốc repository và làm theo [kịch bản dựng web/db](docs/kich-ban-demo.md#1-chuẩn-bị-webdb-bằng-compose-nếu-cần). Quy trình dùng Git snapshot sạch và truyền `.env` ngoài build context. `src/backend/.dockerignore` hiện chưa áp dụng cho build context `src/`.

Sau khi dựng web/db bằng kịch bản đó, dùng biến `$compose` đã đặt để khởi tạo hoặc kiểm thử quyền trên môi trường demo được phép thay đổi:

```powershell
docker compose @compose exec -T web python manage.py init_groups
docker compose @compose exec -T web python manage.py test accounts --noinput
```

- Mở Tổng quan tại `/`. Bảng giá ICO ở `/market/`, tỷ giá ở `/market/exchange-rates/`, API ở `/api/v1/prices/` và `/api/v1/exchange-rates/`. `/cms/` mở trang đăng nhập Wagtail khi chưa có phiên. Dùng hostname/cổng của môi trường đã chọn.
- Thu thập một tháng bằng `collect_ico --month YYYY-MM`; nạp ba tháng liền kề bằng `collect_ico --months 3`. Tháng hiện tại dùng PDF `I-CIP.pdf`, tháng trước dùng URL archive; tháng tương lai bị từ chối. URL archive tháng 11/2026 trả HTTP 404, trong khi PDF hiện hành trả 200. Dùng thêm `collect_vcb` để nạp tỷ giá.
- VCB XML lưu bản gốc và từng loại tỷ giá trong `dw_fx_observation`. API hỗ trợ lọc `currency`, `rate_type`. Kiểm tra `unchanged_rates` khi nạp lặp cùng mẫu. Tệp SQL chống trùng nằm trong [kiem-tra-vcb.sql](src/database/kiem-tra-vcb.sql).
- Compose khai báo dịch vụ n8n, cổng mặc định 5678 và volume `n8n-data`. Lần kiểm kê 29/11 chưa có runtime n8n đã xác minh. Endpoint và cấu hình host nội bộ ở nhánh cá nhân của Hiếu. Superset đang chạy riêng và chưa có bằng chứng kết nối hoặc dashboard CafeFlow đầy đủ.

### Điều phối thu thập ICO bằng n8n

1. Mở [n8n](http://localhost:5678/) và hoàn tất tạo tài khoản quản trị cục bộ ở lần chạy đầu tiên.
2. Vào **Credentials → Add Credential → Header Auth**, đặt tên `CafeFlow Internal Token` với `Name` là `X-Internal-Token` và `Value` là giá trị `N8N_INTERNAL_TOKEN` trong tệp `.env` cục bộ.
3. Mở **Workflows → Import from File**, chọn [ico-daily-collection.json](src/n8n/workflows/ico-daily-collection.json), kiểm tra node `Trigger ICO Collector` đã chọn đúng credential `CafeFlow Internal Token`.
4. Bấm **Test workflow** để kiểm thử chạy thủ công (gọi `POST http://web:8000/api/v1/internal/collectors/ico/`), sau đó bật **Active** để tự động thu thập hằng ngày lúc `08:30` (`Asia/Ho_Chi_Minh`).
5. Theo dõi nhật ký thành công/lỗi tại mục **Executions** của n8n và đối chiếu lại trong PostgreSQL bằng `src/database/kiem-tra-ico.sql`. Nếu có phiên collector khác đang giữ khóa advisory lock `813001`, backend trả `409` (`collection_locked`) và n8n dừng với trạng thái lỗi rõ ràng mà không chạy chồng.

## 2. Giới thiệu

CafeFlow Market BI là hệ thống thu thập và phân tích thị trường cà phê đa nguồn, hỗ trợ người phụ trách thu mua của một cơ sở rang xay theo dõi giá, tỷ giá, tin ngành, lập kịch bản chi phí và xử lý cảnh báo.

Bối cảnh cơ sở rang xay được dùng để thiết kế bài tập; nhóm chưa xác nhận có dữ liệu giao dịch nội bộ hoặc đã khảo sát doanh nghiệp. Hệ thống hỗ trợ người dùng rà soát thông tin, không tự quyết định mua hay đặt lệnh giao dịch.

## 3. Luồng nghiệp vụ dự kiến

1. Thu thập giá, tỷ giá và tin ngành theo nguồn đã xác minh.
2. Lưu dữ liệu gốc, thời điểm hiệu lực, thời điểm thu thập và thông tin nguồn.
3. Chuẩn hóa, chống trùng, kiểm tra chất lượng và cách ly bản ghi nghi lỗi.
4. Nạp dữ liệu hợp lệ vào kho chung và cung cấp view phục vụ BI.
5. Theo dõi thị trường, kế hoạch thu mua và chất lượng dữ liệu trên dashboard.
6. Nhập khối lượng, ngân sách, chọn quan sát giá/tỷ giá để tính chi phí tham chiếu.
7. Tạo cảnh báo theo quy tắc; người dùng xác nhận, cập nhật trạng thái và ghi hành động.
8. AI hỗ trợ phân tích tin và diễn giải bản tin có dẫn nguồn; số liệu và điều kiện cảnh báo do mã xác định tính toán.

## 4. Phạm vi dự kiến

| Hạng mục | Nội dung |
| --- | --- |
| Thu thập và ETL | Collector Python cho nguồn PDF, HTML, XML và RSS/chuyên mục tin; raw, chuẩn hóa, chống trùng, kiểm tra lỗi và truy vết |
| Kho dữ liệu | PostgreSQL, fact/dimension và view KPI thống nhất |
| BI | Ba dashboard: thị trường, kế hoạch thu mua, chất lượng dữ liệu; tối thiểu 10 biểu đồ/bảng tổng cộng theo đề cương |
| Nghiệp vụ | Kế hoạch, kịch bản chi phí, cảnh báo, trạng thái và lịch sử xử lý |
| Giao diện | Trang tin, chi tiết tin, kế hoạch và xử lý cảnh báo bằng Django template |
| AI | Trích sự kiện/chủ đề và tạo bản tin có bằng chứng, có kiểm tra đầu ra |
| Môi trường | Django/Wagtail, Superset, n8n, PostgreSQL và Docker Compose |

Không thuộc MVP: POS, giỏ hàng, luật gợi ý combo, tự động đặt lệnh mua hoặc hệ thống ERP/CRM đầy đủ. Dự báo, chatbot và MCP chỉ là mở rộng có điều kiện; chưa ghi nhận đã triển khai.

## 5. Nguồn dữ liệu dự kiến và giới hạn

| Nguồn | Dữ liệu dự kiến | Điểm cần xác minh |
| --- | --- | --- |
| ICO | Báo cáo PDF giá chỉ báo cà phê | Quyền sử dụng, parser nhiều tháng; giá chỉ báo không phải giá kỳ hạn |
| Giacaphe | Bảng giá và giá kỳ hạn theo từng hợp đồng | Đơn vị, thời điểm, tính đầy đủ; ghi rõ nguồn công bố lại |
| Vietcombank | XML tỷ giá USD/VND | Tách loại mua/bán và thời điểm hiệu lực; lịch sử có thể chưa đủ |
| Nguồn tin ngành | Giacaphe, VietnamBiz và nguồn bổ sung phù hợp | Điều khoản, quyền lưu nội dung, độ liên quan, trùng tin và tần suất |

Khảo sát tải mẫu trong đề cương không đồng nghĩa collector đã vận hành ổn định. Nguồn, quyền và khả năng truy cập phải được xác minh khi triển khai. Nếu nguồn lỗi, chỉ dùng dữ liệu gần nhất với nhãn thời điểm rõ ràng, không giả dữ liệu mới.

## 6. Công nghệ dự kiến

| Thành phần | Công nghệ | Vai trò |
| --- | --- | --- |
| Backend và quản trị | Python, Django, Wagtail | API, nghiệp vụ, tài khoản/quyền và quản trị |
| Giao diện ứng dụng | Django template, HTML/CSS/JavaScript khi cần | Trang tin, kế hoạch và xử lý cảnh báo |
| Dữ liệu | PostgreSQL, SQL | Raw, kho dữ liệu, bảng nghiệp vụ và view BI |
| Dashboard | Apache Superset | Phân tích, bộ lọc và trực quan hóa |
| Điều phối | n8n | Gọi collector, ETL và tác vụ theo lịch |
| AI | LLM qua API, nhà cung cấp/model chờ chốt | Trích sự kiện và bản tin có căn cứ |
| Đóng gói | Docker Compose | Môi trường các dịch vụ |
| Cộng tác | Git/GitHub | Phiên bản, phân công và kiểm tra thay đổi |

## 7. Tổ chức thư mục

Các đường dẫn dưới đây đều tính từ thư mục nhóm `nhom08-65httt/`.

| Đường dẫn | Mục đích |
| --- | --- |
| `danhsachnhom.md` | Thông tin thành viên, nhiệm vụ và đóng góp |
| `README.md` | Giới thiệu, trạng thái và hướng dẫn chạy |
| `docs/` | Đề cương, đặc tả, tài liệu kiểm thử và báo cáo |
| `src/backend/` | Django/Wagtail, API, migration, collector và template trong từng app |
| `src/frontend/` | Thư mục giữ cấu trúc học phần |
| `src/database/` | SQL đối chiếu và tài liệu BI |

## 8. Tài liệu liên quan

- [Danh sách và phân công nhóm](danhsachnhom.md)
- [Đề cương CafeFlow Market BI](docs/De_cuong_CafeFlow_Market_BI_Nhom8.docx)
- [Kế hoạch triển khai, schema và hợp đồng API](docs/ke-hoach-trien-khai.md)
- [Nhật ký tiến độ triển khai](docs/tien-do-trien-khai.md)
- [Theo dõi nghiệm thu R01–R17](docs/theo-doi-nghiem-thu.md)
- [Kịch bản demo CafeFlow](docs/kich-ban-demo.md)
- [Kết quả kiểm tra luồng ICO](docs/kiem-chung-ico.md)
- [Đặc tả dashboard dự kiến](docs/dac-ta-dashboard.md)
- [Đặc tả giao diện tin và cảnh báo dự kiến](docs/dac-ta-tin-va-canh-bao.md)
- [Đặc tả tích hợp n8n cho collector ICO](docs/dac-ta-tich-hop-n8n.md)

## 9. Quy tắc làm việc

- Làm việc trên nhánh `nhom08-65httt` và chỉ thêm/sửa tệp bên trong thư mục `nhom08-65httt/`.
- Giữ nguyên `README.md`, `.gitignore` và `_template_nhom/` ở gốc kho theo hướng dẫn học phần.
- Pull bản mới trước khi sửa; chỉ stage đúng tệp phụ trách và kiểm tra trước khi commit.
- Mỗi thành viên tự kiểm tra nội dung và commit bằng danh tính của mình. Không dùng số commit thay cho đánh giá chất lượng công việc.
- Không đưa `.env`, mật khẩu, API key, thư viện cài sẵn hoặc tệp nén lớn vào kho.
- Khi bàn giao, ghi rõ phần đã làm, chưa làm, phụ thuộc và đường dẫn minh chứng.

## 10. Công việc tiếp theo

1. Chuẩn bị demo TH5 ngày 30/11/2026. Kiểm tra URL, chọn phiên bản, phân người trình bày và bổ sung minh chứng sau diễn tập.
2. Huy triển khai CF-007A — Service quy đổi đơn vị giá, sau đó CF-007B và CF-007C. Chốt loại FX, quy tắc làm tròn, snapshot và quyền cùng Hiệp và Hiếu trước khi nối kịch bản thu mua.
3. Hoàn thiện nguồn và lịch sử, view BI, API nghiệp vụ, n8n và các dashboard theo phụ thuộc đã ghi trong [tiến độ](docs/tien-do-trien-khai.md#việc-còn-mở-theo-người-phụ-trách).
