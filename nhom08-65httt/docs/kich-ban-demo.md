# Kịch bản demo CafeFlow Market BI

Chuẩn bị cho TH5 ngày 30/11/2026. Kiểm kê ngày 29/11/2026 theo giờ Việt Nam. Các thao tác dựng môi trường hoặc nạp dữ liệu dưới đây dành cho buổi demo đã được nhóm trưởng duyệt. Đợt rà soát này chỉ đọc Git, HTTP, SQL và metadata Docker. [Nhật ký tiến độ](tien-do-trien-khai.md)

## Chọn môi trường demo

| Vai trò | Mã và môi trường đã xác minh | URL và phạm vi |
| --- | --- | --- |
| Chính | Windows, Django snapshot `cf002b6-review` khớp cả 55 tệp `src/` tại `1c45f85`. Web dùng PostgreSQL kiểm thử cục bộ cổng 55486 ở chế độ chỉ đọc. | [Tổng quan 18089](http://127.0.0.1:18089/). Đã xác nhận HTTP, biểu đồ, dữ liệu nguồn, hai API và nội dung CF-002B.6. |
| Dự phòng web | Windows, snapshot `cf002b5-review` khớp 54 tệp `src/` tại `99a9e9e`. Cùng PostgreSQL cục bộ, web chỉ đọc. | [Tổng quan 18088](http://127.0.0.1:18088/). Có biểu đồ và tình trạng nguồn theo CF-002B.5. Thiếu các chỉnh sửa hiển thị CF-002B.6. |
| Bản tham chiếu lịch sử | Windows, snapshot `cf002b4-preview` khớp 51 tệp `src/` tại `5e69436`. Cùng PostgreSQL cục bộ. | [Tổng quan 18087](http://127.0.0.1:18087/), HTTP 200. Có KPI và tình trạng nguồn. Mốc này chưa có biểu đồ. |
| Phương án khi CSDL cục bộ không sẵn sàng | Dựng web/db bằng Compose từ Git snapshot sạch ở kịch bản 1 và nạp nguồn đúng phạm vi demo. | Dùng cổng đã đặt. Đây là phương án dựng mới, chưa chạy trong đợt kiểm kê. |

Ba preview dùng chung CSDL kiểm thử. Dự phòng web không thay thế được CSDL. Trước buổi demo, mở URL, đối chiếu một điểm với API và ghi lại tên snapshot/SHA, người trình bày và kết quả diễn tập. Ưu tiên giữ một preview chính và một dự phòng. Mọi quyết định dừng dàn môi trường hoặc dọn tài nguyên cần nhóm trưởng duyệt riêng.

### Docker kiểm kê chỉ đọc

| Project | Image web hoặc ứng dụng | Cổng host | Volume dữ liệu và tình trạng |
| --- | --- | --- | --- |
| `cafeflow-cf002a-preview` | `cafeflow-cf002a-preview-web` | 18082 | `cafeflow-cf002a-preview_postgres-data`. Web/db đã dừng. |
| `cafeflow-cfsync-366d3dc` | `cafeflow-cfsync-366d3dc-web` | 18083 | `cafeflow-cfsync-366d3dc_postgres-data`. Web/db đã dừng. |
| `cafeflow-cf002b2-preview` | `cafeflow-cf002b2-preview-web` | 18084 | `cafeflow-cf002b2-preview_postgres-data`. Web/db đã dừng. |
| `cafeflow-cf002b3-preview` | `cafeflow-cf002b3-preview-web` | 18085 | `cafeflow-cf002b3-preview_postgres-data`. Web/db đã dừng. |
| `cafeflow-cf002b3-integrated-7a90970` | `cafeflow-cf002b3-integrated-7a90970-web`, nhãn revision khớp `7a90970` | 18086 | `cafeflow-cf002b3-integrated-7a90970_postgres-data`. Web/db đã dừng. Bản này từng kiểm thử CF-002B.3, chưa có các mốc sau. |
| `cafeflow-ico-commit-fbe86ca1` | `cafeflow-ico-commit-fbe86ca1-web` | Không có cổng publish trong danh sách lúc kiểm kê | `cafeflow-ico-commit-fbe86ca1_postgres-data`. Web exit 137, `OOMKilled=false`. DB exit 0. |
| `superset` riêng | `apache/superset:latest-dev` qua registry khai báo trong Compose riêng | 8088 | Stack có 5 container chạy, HTTP 302 tới đăng nhập. Có các volume `superset_db_home`, `superset_redis`, `superset_superset_home`. Truy vấn chỉ đọc metadata thấy 0 kết nối và 0 dashboard có tên CafeFlow. Chưa xác minh theo dataset dưới tên khác. |

Các DB container CafeFlow dùng `postgres:17`. Cổng 18082–18086 không trả HTTP lúc kiểm kê. Compose nhóm có cấu hình n8n với cổng mặc định 5678 và volume `n8n-data`, nhưng không thấy image, container hoặc volume n8n thực tế và cổng không phản hồi. Lỗi tải/giải nén image vẫn mở. Endpoint ở `origin/BuiGiaHieu` chưa vào nhánh nhóm.

## 1. Chuẩn bị web/db bằng Compose nếu cần

- **Điều kiện** Docker Desktop dùng Linux containers. Chuẩn bị `.env` cục bộ như [README nhóm](../README.md#chạy-luồng-ico-trên-windows). Dùng PowerShell từ gốc repo. Ví dụ dùng Compose project riêng và cổng 18090. Đổi cổng nếu đang dùng.
- **An toàn build** Context hiện là `src/`, còn `.dockerignore` đặt tại `src/backend/`. Dùng Git snapshot sạch và truyền `.env` nằm ngoài bản xuất. Giữ lại thông số đăng nhập đã dùng nếu project demo đã có volume.
- **Mong đợi** DB healthy, web chạy và system check đạt. URL nằm ở `$baseUrl`. Compose đã khởi động được web/db ở các mốc trước. Phương án dựng mới từ HEAD chưa chạy ở đợt cập nhật tài liệu này.

```powershell
$repo = (Get-Location).Path
$sha = '1c45f85504421fc24084633fa09fcf2399c53f44'
$demoEnv = Join-Path $repo 'nhom08-65httt\src\.env'
if (-not (Test-Path -LiteralPath $demoEnv)) { throw 'Chuẩn bị .env theo README nhóm trước khi chạy.' }
$export = Join-Path $repo ('nhom08-65httt\.verification\th5-' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $export | Out-Null
$archive = Join-Path $export 'src.zip'
git archive --format=zip -o $archive $sha nhom08-65httt/src
if ($LASTEXITCODE -ne 0) { throw 'Không xuất được mã nguồn demo.' }
Expand-Archive -LiteralPath $archive -DestinationPath $export
$src = Join-Path $export 'nhom08-65httt\src'
$env:DJANGO_PORT = '18090'
$baseUrl = 'http://127.0.0.1:18090'
$compose = @('-p', 'cafeflow-th5', '--env-file', $demoEnv, '-f', (Join-Path $src 'compose.yaml'))
docker compose @compose config --quiet
if ($LASTEXITCODE -ne 0) { throw 'Cấu hình Compose không hợp lệ.' }
docker compose @compose up -d --build db web
docker compose @compose ps
docker compose @compose exec -T web python manage.py check
```

## 2. Thu thập thật và kiểm tra nạp lặp

Chỉ chạy trên Compose demo đã chuẩn bị. Preview chính và dự phòng dùng các thao tác đọc ở kịch bản 3–4. Nếu hội trường thiếu mạng, dùng preview đã nạp dữ liệu.

```powershell
docker compose @compose exec -T web python manage.py collect_ico --month 2026-10
if ($LASTEXITCODE -ne 0) { throw 'Thu thập ICO tháng 10 thất bại.' }
$before = (Invoke-RestMethod "$baseUrl/api/v1/prices/?source=ico").count
docker compose @compose exec -T web python manage.py collect_ico --month 2026-10
if ($LASTEXITCODE -ne 0) { throw 'Nạp lặp ICO thất bại.' }
$after = (Invoke-RestMethod "$baseUrl/api/v1/prices/?source=ico").count
if ($before -ne $after) { throw "Số quan sát thay đổi từ $before thành $after. Kiểm tra lại hash và dữ liệu nguồn." }
docker compose @compose exec -T web python manage.py collect_vcb
```

- **Mong đợi và đã thử** ICO tạo run riêng, lưu raw/hash và status. Hai lần cùng raw giữ nguyên số quan sát, với `created_prices=0` và `revised_prices=0` ở lần lặp. VCB ghi timestamp và tách ba loại tỷ giá USD/VND.
- **Mốc dữ liệu** CSDL kiểm thử ngày 28/11 từng có 205 giá ICO từ hai PDF tháng 10 và 11. Preview chính hiện có 110 giá tháng 10 và 52 tỷ giá VCB từ nguồn thật. Run ICO mới nhất ở preview là run 2, HTTP 404, tạo 0 giá. Kho tháng 11 vẫn trả 404 ngày 29/11. Demo trực tiếp dùng tháng 10 đã xác nhận GET 200. [Hồ sơ ICO](kiem-chung-ico.md)
- **Giới hạn** Cùng hash là điều kiện để kết luận nạp lặp. PDF thay đổi, FX công bố mới hoặc CSDL đã có dữ liệu sẽ làm số đếm khác ví dụ.

## 3. Đối chiếu SQL và API

Ở Compose, dùng các tệp SQL chỉ đọc dưới đây. Ở preview, dùng API và kết quả SQL đã ghi để trình bày. Dữ liệu preview được xác nhận bằng truy vấn PostgreSQL chỉ đọc.

```powershell
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$dbUser = (docker compose @compose exec -T db printenv POSTGRES_USER).Trim()
$dbName = (docker compose @compose exec -T db printenv POSTGRES_DB).Trim()
foreach ($file in 'kiem-tra-ico.sql','doi-chieu-kpi-ico.sql','kiem-tra-chat-luong-ico.sql','doi-chieu-ty-gia-vcb.sql') {
    Get-Content -LiteralPath (Join-Path $src "database\$file") -Encoding UTF8 |
        docker compose @compose exec -T -e 'PGOPTIONS=-c default_transaction_read_only=on' db psql -X -v ON_ERROR_STOP=1 -U $dbUser -d $dbName
    if ($LASTEXITCODE -ne 0) { throw "Đối chiếu SQL thất bại ở $file" }
}
```

```powershell
# Dùng dòng sau khi xem preview chính. Giữ $baseUrl đã chọn nếu đang dùng Compose.
$baseUrl = 'http://127.0.0.1:18089'
$prices = Invoke-RestMethod "$baseUrl/api/v1/prices/?source=ico&series=robustas&price_type=indicator"
$prices.results | Select-Object -First 2 effective_date,value,unit,run_id,collected_at
Invoke-RestMethod "$baseUrl/api/v1/exchange-rates/?currency=USD" |
    Select-Object rate_type,effective_at,value
```

- **Mong đợi và đã đối chiếu** Robustas gần nhất 30/10/2026, `156.8400` US cents/lb. Bản liền trước 29/10 là `155.4900`, tăng `1.3500` hay `0.8682%`. Cùng mốc tham chiếu 02:07:30 ngày 29/11 (UTC+7), SQL và giao diện cho tuổi ICO 30 ngày và ba tuổi FX 1,12 giờ.
- **FX thật trong preview** Hiệu lực 29/11/2026 lúc 01:00:01 UTC+7. USD mua tiền mặt 25.620, mua chuyển khoản 25.650 và bán 26.030 VND/USD. Tuổi hiển thị sẽ thay đổi theo thời điểm mở trang.
- **Giới hạn** Kết quả cụ thể thuộc snapshot dữ liệu ngày 29/11 và có thể đổi ở môi trường khác. [Hướng dẫn SQL của Trang](huong-dan-doi-chieu-kpi.md)

## 4. Trình bày Tổng quan, thị trường và quản trị

| URL hoặc thao tác | Nội dung demo |
| --- | --- |
| `$baseUrl/` | Hai KPI ICO, biểu đồ, bộ lọc, thông tin nguồn và tình trạng ICO thất bại. Dữ liệu hợp lệ của lần trước vẫn còn. |
| `$baseUrl/?range=30#price-trend-title`, `?range=90`, `?range=all` | Trên dữ liệu thật trong preview, cả ba chế độ có 22 điểm Robustas từ 01–30/10/2026, giá đầu `164.8700`, giá cuối `156.8400`. Mở bảng để xem từng quan sát. |
| `$baseUrl/market/` và `$baseUrl/api/v1/prices/` | Đọc bảng giá và đối chiếu ngày, đơn vị, giá và nguồn. API hỗ trợ lọc như phần 3. |
| `$baseUrl/market/exchange-rates/` và `$baseUrl/api/v1/exchange-rates/?currency=USD` | Xem dữ liệu VCB theo từng loại giao dịch, đối chiếu thời điểm hiệu lực và nguồn. |
| `$baseUrl/cms/` khi chưa đăng nhập | Chuyển tới đăng nhập Wagtail. Nếu trình bày thêm Admin/Analyst, chuẩn bị tài khoản demo phù hợp và diễn tập trước. |

- **Kiểm thử phiên bản chính** 43/43 test, system check, migration, các route và CSS qua HTTP. Tổng quan dùng ba truy vấn. Fixture riêng 517 quan sát chỉ dùng tại CSDL test. Kết quả là 28 điểm ở 30 ngày, 87 ở 90 ngày và 500 điểm mới nhất trên tổng 517 ở chế độ Toàn bộ. Ba bộ lọc neo vào ngày hiệu lực mới nhất.
- **Giới hạn cần nói khi demo** Chưa xác nhận trực quan bản cuối ở desktop/mobile. Khi diễn tập, kiểm tra 1440, 768, 390 và 320 px, dùng Tab/Enter với bộ lọc, bảng giá, chi tiết nguồn và liên kết. Superset độc lập, n8n theo lịch và các phân hệ nghiệp vụ chưa nằm trong luồng demo đã kiểm chứng.
- **Minh chứng nộp** Ghi SHA, URL, người trình bày, kết quả diễn tập, run/hash cần thiết và ảnh đã loại thông tin nhạy cảm. Đối chiếu [bảng nghiệm thu](theo-doi-nghiem-thu.md) và [README giảng viên](../../README.md).
