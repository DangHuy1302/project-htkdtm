# Kịch bản demo TH5 — CafeFlow Market BI

Ngày 30/11/2026, giờ Việt Nam. Mốc nhánh nhóm `92f9674d4e3ed99d2ddb087182a35e71a3ccaace` đạt **163/163 test repository**. Video gồm hai luồng trực tiếp, minh chứng service cảnh báo và phần Tin dùng bài mẫu. R17 vẫn thiếu ba luồng nghiệp vụ hoàn chỉnh. [Tiến độ](tien-do-trien-khai.md) · [Bảng nghiệm thu](theo-doi-nghiem-thu.md)

## Chọn môi trường

| Môi trường | Cách dùng |
| --- | --- |
| [Preview chính 18092](http://127.0.0.1:18092/) | Máy Huy, bản review giao diện CF-002C.1a (`fee12ef`), giữ nguyên khi cập nhật tài liệu. Dùng cho thị trường và thu mua với dữ liệu ICO/VCB thật trên PostgreSQL. HTTP và dữ liệu API đã kiểm tra lại ngày 30/11. |
| [Dự phòng 18090](http://127.0.0.1:18090/) | Django nền đang chạy, HTTP 200. Dùng cho Tổng quan/thị trường; trước khi trình bày thử lại từng URL. Cùng PostgreSQL với 18092, nên chỉ dự phòng lỗi tiến trình web. |
| [Preview Tin 18094](http://127.0.0.1:18094/news/) | Preview cục bộ dựa trên `92f9674`, dùng SQLite riêng với 18 bài mẫu có banner dữ liệu kiểm thử. Huy đã review desktop. Sidebar Tin chưa mở chính thức; mở trực tiếp URL. |
| Mã cuối CF-008C | Kết quả service dưới đây lấy từ test và đối chiếu PostgreSQL chỉ đọc ở `2927217`, tách khỏi bản preview giao diện. |

CSDL đang phục vụ 18092 có **205 giá ICO qua 41 ngày** (01/10–26/11) và **52 quan sát VCB**. Hồ sơ **315 giá ICO qua 63 ngày** trong tháng 9–11 thuộc CSDL kiểm chứng riêng. Dữ liệu fixture dùng để test, gồm bộ 517 quan sát cho giới hạn biểu đồ. [Hồ sơ ICO](kiem-chung-ico.md)

## Luồng 1 — Thị trường và đối chiếu số liệu

1. Mở [Tổng quan](http://127.0.0.1:18092/). Giá chỉ báo Robustas **140,2700 US cents/lb ngày 26/11/2026**, ID `205`. Quan sát trước **136,2900 ngày 25/11**, ID `200`. Biến động **+2,9202%** theo SQL. Tuổi dữ liệu được tính theo ngày lịch Việt Nam, là **4 ngày** tại mốc đối chiếu 30/11.
2. Đổi [30 ngày](http://127.0.0.1:18092/?range=30#price-trend-title), [90 ngày](http://127.0.0.1:18092/?range=90#price-trend-title) và [Toàn bộ](http://127.0.0.1:18092/?range=all#price-trend-title). Preview lần lượt trả **22, 41, 41 điểm**. Mở bảng chi tiết dưới biểu đồ. Vùng nguồn phân biệt thời điểm hiệu lực, thu thập và lần chạy collector.
3. Mở [Giá](http://127.0.0.1:18092/market/) và [Tỷ giá](http://127.0.0.1:18092/market/exchange-rates/). VCB USD ngày 29/11 lúc 13:18:45 có mua tiền mặt **25.620**, mua chuyển khoản **25.650**, bán **26.030 VND/USD**. Đối chiếu [API giá Robustas](http://127.0.0.1:18092/api/v1/prices/?source=ico&series=robustas&price_type=indicator) hoặc [API USD](http://127.0.0.1:18092/api/v1/exchange-rates/?currency=USD). SQL kiểm tra tại [doi-chieu-kpi-ico.sql](../src/database/doi-chieu-kpi-ico.sql) và [doi-chieu-ty-gia-vcb.sql](../src/database/doi-chieu-ty-gia-vcb.sql).

Các số liệu trên thuộc snapshot 18092 đã kiểm tra lại. Nếu chuyển môi trường, lấy lại mốc mới nhất và quan sát trước từ API/SQL của chính môi trường đang trình bày.

## Luồng 2 — Tính chi phí thu mua

1. Mở [Kế hoạch thu mua](http://127.0.0.1:18092/procurement/) và đăng nhập bằng tài khoản Analyst kiểm thử được cấp riêng.
2. Chọn **Lập kế hoạch hiện tại** (`current_planning`), chuỗi **Robustas · ICO**, tỷ giá VCB **Bán**, nhập khối lượng giả định `1000` kg và ngân sách `85000000` VND.
3. Mở **Tùy chọn nâng cao** để nhập ID giá `205`, FX `52`. Bấm **Tính chi phí tham chiếu**. Kết quả đã kiểm chứng là **80.495.801 VND**, chênh lệch **−4.504.199 VND (−5,30%)**. Chỉ rõ giá gốc, giá quy đổi, nguồn, ID/revision, thời điểm hiệu lực và độ mới trên form. Nếu cần đối chiếu thời điểm thu thập, mở API giá hoặc SQL. Trên bản review, bỏ trống hai ID cũng tự chọn đúng cặp này.
4. Chuyển sang **Tham chiếu lịch sử** (`historical_reference`) và chọn **26/11/2026 16:00**, giờ Việt Nam. Giữ ID FX `52` để minh họa FX sai mốc (`fx_after_reference`). Bỏ ID FX và giữ loại **Bán** để minh họa không có FX phù hợp (`fx_not_found`). Giao diện giữ đầu vào khi lỗi.

Đây là ca tính tham chiếu. Các số lượng và ngân sách là giả định. Trang chưa lưu `PurchasePlan` hoặc snapshot.

## Phần 3 — Minh chứng service cảnh báo

Dùng kết quả kiểm thử và đối chiếu trên mã CF-008C, không mở một trang cảnh báo giả.

| Mốc | Cách trình bày và kết quả |
| --- | --- |
| CF-008A · `eb8773a` | Giá ICO **140,2700** với ngưỡng giả định **140,0000** và toán tử `gte` trả `met`; ngưỡng **145,0000** trả `not_met`. Tại đúng **140,2700**, `gte` thỏa, `gt` không thỏa. |
| CF-008B · `16f1353` | Chi phí **80.495.801 VND**, ngân sách giả định **80.495.800 VND**. Vượt **1 VND** vẫn `met` dù tỷ lệ hiển thị **0,00%**. Thiếu FX lịch sử trả `unavailable`. |
| CF-008C · `2927217` | Tại **00:50:43 ngày 30/11**, ICO ID 205 có tuổi **4 ngày lịch**, FX ID 52 khoảng **11 giờ 32 phút**. Ngưỡng giả định nhỏ hơn tuổi trả `met`, bằng hoặc lớn hơn trả `not_met`. Chưa đặt ngưỡng trả `unavailable/threshold_unconfigured`. Fixture kiểm tra thiếu quan sát đã đến hạn và còn bản hợp lệ khi collector thất bại. |

Các service đánh giá chỉ đọc và giữ bằng chứng. Chưa tạo, lưu hoặc gửi sự kiện cảnh báo. Có thể chỉ ra test trong `cafeflow.test_price_alerts`, `cafeflow.test_budget_alerts` và `cafeflow.test_data_quality_alerts`. Kết quả **158/158** là test toàn repository tại `2927217`, gồm các ca này.

## Phần 4 — Tin thị trường (45–60 giây)

1. **0–10 giây** — Mở [danh sách Tin](http://127.0.0.1:18094/news/) và chỉ vào banner dữ liệu kiểm thử. Nói rõ preview dùng 18 bài mẫu trong SQLite riêng.
2. **10–25 giây** — Chỉ tên nguồn, chủ đề và mở trang tiếp theo để minh họa phân trang.
3. **25–45 giây** — Mở chi tiết từ danh sách. Chỉ trích đoạn, ngày đăng, ngày thu thập, vị trí liên kết nguồn và nhãn **Chưa phân tích AI**. Dùng liên kết quay lại danh sách.
4. **45–55 giây** — Mở một bài thiếu metadata và chỉ ra cách trang hiển thị thông tin còn thiếu. Kết thúc tại danh sách.

Huy đã review trực quan trên desktop. CF-SYNC-005 kiểm thử tích hợp CF-006B của Minh (`38181c4`); CF-006B.1 của Huy (`92f9674`) kiểm tra URL nguồn trước khi render và giữ nhãn AI riêng với chất lượng metadata. Chưa xác minh trực quan mobile. Sidebar Tin, quyền truy cập, quyền sử dụng nội dung nguồn, API và tin thật tiếp tục sau TH5. 18 bài mẫu không tính vào chỉ tiêu 60 tin sạch; R13 vẫn ĐL.

## Phần trình diễn của thành viên

- **Superset** — Chỉ chạy trực tiếp khi Hiếu/Trang xác nhận URL, đăng nhập, dataset và chart ở môi trường CafeFlow. Dữ liệu demo của Huy chưa có sáu views và migration tin. Cổng 8088 trên máy Huy thuộc stack khác. [Hướng dẫn bàn giao](../README.md#khởi-tạo-và-bàn-giao-apache-superset-bi)
- **Collector/n8n** — Mở [n8n 15679](http://127.0.0.1:15679/signin), vào workflow **CafeFlow - ICO Daily Collection** và mở **Executions**. Huy đã review trực quan hai execution CLI đã lưu, `#1` trả HTTP 200 và `#2` trả HTTP 409 (`collection_locked`). Chỉ vào lịch cấu hình **08:30 ICT**, giữ workflow **Inactive** và dùng lịch sử có sẵn. Tránh quay thông tin đăng nhập hoặc token. Chưa đủ minh chứng bảy ngày log theo lịch. [Hồ sơ ICO](kiem-chung-ico.md) · [Đặc tả n8n](dac-ta-tich-hop-n8n.md)

## 1. Chuẩn bị web/db bằng Compose nếu cần

Ưu tiên preview đã nạp dữ liệu. Chỉ dựng môi trường riêng khi được nhóm trưởng duyệt và đủ dung lượng. Chuẩn bị `.env` theo [README nhóm](../README.md#chạy-luồng-ico-trên-windows). Compose yêu cầu biến metadata/secret của Superset kể cả khi chọn `db web`. Dùng PowerShell ở gốc repository. Kiểm tra cổng `18093` còn trống, hoặc đổi cổng trước khi chạy.

```powershell
$repo = (Get-Location).Path
$sha = '92f9674d4e3ed99d2ddb087182a35e71a3ccaace'
$demoEnv = Join-Path $repo 'nhom08-65httt\src\.env'
if (-not (Test-Path -LiteralPath $demoEnv)) { throw 'Chuẩn bị .env theo README nhóm.' }
$export = Join-Path $repo ('nhom08-65httt\.verification\th5-' + [Guid]::NewGuid().ToString('N'))
New-Item -ItemType Directory -Path $export | Out-Null
$archive = Join-Path $export 'src.zip'
git archive --format=zip -o $archive $sha nhom08-65httt/src
if ($LASTEXITCODE -ne 0) { throw 'Không xuất được mã nguồn demo.' }
Expand-Archive -LiteralPath $archive -DestinationPath $export
$src = Join-Path $export 'nhom08-65httt\src'
$env:DJANGO_PORT = '18093'
$baseUrl = 'http://127.0.0.1:18093'
$compose = @('-p', 'cafeflow-th5', '--env-file', $demoEnv, '-f', (Join-Path $src 'compose.yaml'))
docker compose @compose config --quiet
if ($LASTEXITCODE -ne 0) { throw 'Cấu hình Compose không hợp lệ.' }
docker compose @compose up -d --build db web
if ($LASTEXITCODE -ne 0) { throw 'Không khởi động được môi trường demo.' }
docker compose @compose ps
docker compose @compose exec -T web python manage.py check
```

DB mới cần dữ liệu và tài khoản demo phù hợp. ID quan sát có thể khác snapshot 18092. Dùng hồ sơ đã có nếu thiếu mạng hoặc không thể dựng DB. Việc dựng mới, nạp dữ liệu và chỉnh schema không nằm trong đợt cập nhật này.

## Kiểm tra trước buổi báo cáo

Chạy thử các phần trong video; kiểm tra API, đăng nhập và banner dữ liệu mẫu trước buổi báo cáo. Ghi URL, SHA, người trình bày và ảnh đã loại thông tin nhạy cảm. [README giảng viên](../../README.md)
