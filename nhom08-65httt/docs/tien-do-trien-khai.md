# Tiến độ triển khai CafeFlow Market BI

- **Dự án** CafeFlow Market BI, Nhóm 8, lớp 65HTTT, học phần Hệ thống Kinh doanh thông minh.
- **Nhóm trưởng** Bùi Đăng Huy.
- **Cập nhật** 30/11/2026, giờ Việt Nam. Hồ sơ bàn giao TH5.
- **Mốc bàn giao** Nhánh `nhom08-65httt` tại `92f9674d4e3ed99d2ddb087182a35e71a3ccaace` (CF-006B.1), đồng bộ origin `0/0` tại lần fetch. **163/163 test repository đạt** trên bản mã này.

## Nhiệm vụ và minh chứng

Mã R là phạm vi mà nhiệm vụ CF đóng góp. Trạng thái nghiệm thu đầy đủ nằm trong [bảng R01–R17](theo-doi-nghiem-thu.md).

| Mốc | Phụ trách | Mã R | Nội dung và kết quả | SHA hoặc PR |
| --- | --- | --- | --- | --- |
| Nền tảng ICO | Huy khởi tạo, Hiệp và Hiếu tiếp nhận | R01–R07, R15–R17 | PDF → raw/ETL → PostgreSQL → API và trang giá. Hồ sơ ngày 28/11 ghi 205 giá từ hai PDF, nạp lặp, lỗi kết nối, khóa chạy chồng và đối chiếu SQL/API/trang. Compose web/db đã thử giữ dữ liệu qua stop/start. [Hồ sơ ICO](kiem-chung-ico.md) | [f63ee2e][ico], [c33dae6][handoff] |
| CF-001 | Huy | R01–R17 | Rà soát Git, phạm vi và hiện trạng. Nhánh khớp remote, cú pháp 14 tệp Python qua. Dùng hồ sơ runtime có sẵn. | Căn cứ [7b62b50][audit]. Không tạo commit riêng. |
| CF-002A | Huy | R16–R17 | Layout Django và menu dùng chung. System check, static, trang giá, API và CMS tới màn đăng nhập đã kiểm tra. Chrome đã thử 1440/390/320 px ở mốc này. | [d6d4601][layout] |
| CF-002B.1 | Huy | R16–R17 | Tổng quan ở `/`, bảng giá ở `/market/`, điều hướng bằng named URL. HTTP, CSS, menu và Chrome 1440/390/320 px đã thử. Bốn phản hồi API trước/sau khớp từng byte. | [19c7b39][home] |
| CF-DOC-001 | Huy | R16–R17 | Đã push nhật ký, bảng nghiệm thu và kịch bản demo sau khi đối chiếu đề cương, Git và mã. | [23c6274][doc1], [9115e49][doc2], [181db94][doc3] |
| CF-SYNC-001 | Huy kiểm tra tích hợp. Hiệp, Hiếu, Trang thực hiện phần chuyên môn | R02–R07, R11, R15–R17 | Đồng bộ từ `181db94` đến `366d3dc`. Đã tích hợp collector XML VCB, model/migration FX, trang/API tỷ giá, nhóm Admin/Analyst và SQL đối chiếu ICO/FX. Kiểm thử tích hợp 17/17 đạt ở mốc này. | [366d3dc][sync], [PR #12][pr12], [PR #13][pr13], [PR #14][pr14] |
| CF-003, mốc C | Hiếu | R14–R16 | Đặc tả n8n, Compose và hướng dẫn đã tích hợp. Compose đã qua `config --quiet` trong lần thử CF-002B.3. Lần kéo image n8n thất bại. Nhánh cá nhân có endpoint, test và cấu hình host nội bộ. | [584a427][n8nspec], [891a224][n8nrev], [ba46d28][n8n], [0f2386c][n8nreadme], [PR #15][pr15], [PR #16][pr16], [PR #17][pr17]. [91fe455][n8nendpoint] được tích hợp ở CF-SYNC-002. |
| CF-002B.2 | Huy | R06, R16–R17 | KPI giá ICO Robustas hiện hành theo ngày hiệu lực. Giá, đơn vị và ngày khớp SQL KPI-01. | [936b21e][b2] |
| CF-002B.3 | Huy | R06, R16–R17 | So hai quan sát hợp lệ liền nhau. SQL/API/giao diện khớp. 27/27 test sau rebase. | [7a90970][b3] |
| CF-002B.4 | Huy | R04, R06, R16–R17 | Tình trạng nguồn, độ mới ICO và ba loại USD/VND. SQL/API khớp với cùng thời điểm tham chiếu. Ca ICO HTTP 404 vẫn hiển thị bản hợp lệ trước và ẩn lỗi nội bộ. 33/33 test. | [5e69436][b4] |
| CF-002B.5 | Huy | R06, R16–R17 | SVG lịch sử, bảng chi tiết và lọc 30/90 ngày/toàn bộ. Dữ liệu thật khớp SQL/API. 41/41 test. | [99a9e9e][b5] |
| CF-002B.6 | Huy | R04, R06, R16–R17 | Hoàn thiện nội dung và hiển thị nguồn khi thu gọn, thêm hai test tích hợp. 43/43 test, system check và kiểm tra migration đạt. HTTP trang, API, static và luồng tới đăng nhập CMS đạt. | [b464524][b6ui], [1c45f85][b6test] |
| CF-DOC-002 | Huy | R16–R17 | Tổng kết buổi 28–29/11 và hồ sơ Tổng quan tại mốc 43/43 test. | `ead09bc` |
| CF-SYNC-002 | Huy tích hợp phần Hiếu | R14–R17 | Nhận endpoint nội bộ ICO, workflow n8n 08:30 ICT và sửa cấu hình. 51/51 test. | `9bb9745`, PR #18–19 |
| CF-007A | Huy | R08 | Quy đổi VND/kg, USD/tấn và US cents/lb bằng Decimal. 62/62 test. | `9190c24` |
| CF-007B | Huy | R08 | Chi phí, chênh lệch VND và tỷ lệ, làm tròn ROUND_HALF_UP. 74/74 test. | `ebadc97` |
| CF-007C | Huy | R08 | Chọn giá/FX hợp lệ, hiện hành, có truy vết và kiểm tra mốc hiệu lực. 86/86 test. | `5a907e3` |
| CF-007C.1 | Huy | R08 | `historical_reference` mặc định, `current_planning` chọn tường minh. 94/94 test; ca lịch sử từ chối FX sai mốc. | `db76bdf` |
| CF-SYNC-003 | Huy tích hợp phần Hiệp, Minh | R02–R06, R13, R17 | Nhận lịch sử ICO, collector giá/tin Giacaphe, từ điển và trang tin. 118/118 test với CF-002C.1. Tái hiện `/news/` trả 500 khi có bài vì thiếu route `news-detail`. | `8a02233`, PR #20–23/#25 |
| CF-002C.1 | Huy | R07–R08, R17 | Trang thu mua có Admin/Analyst, CSRF và truy vết. Tính rồi hiển thị, chưa lưu kế hoạch/snapshot. | `cb63158` |
| CF-002C.1a | Huy | R08, R17 | Hướng dẫn theo chế độ, ngày giờ lịch sử UTC+7 và tùy chọn ID nâng cao. Huy review desktop và mobile 390 × 616 px. 122/122 test. | `fee12ef` |
| CF-008A | Huy | R09 | Ngưỡng giá tuyệt đối, đối chiếu bốn ca ICO thật. Điều kiện thỏa ngưỡng chưa xác định lần vừa vượt ngưỡng. 134/134 test. | `eb8773a` |
| CF-008B | Huy | R09 | Đánh giá ngân sách theo số đồng đã tính, giữ mã lỗi upstream. Vượt 1 VND vẫn `met` dù tỷ lệ hiển thị 0,00%. 145/145 test. | `16f1353` |
| CF-SYNC-004 | Huy tích hợp phần Hiếu, dùng SQL của Trang | R06, R11, R14–R17 | Compose đạt, sáu view và quyền BI kiểm tra trên DB test riêng. 145/145 test. | `794b1d7`, PR #26 |
| CF-AUDIT-001 | Huy | R01–R17 | Audit chỉ đọc tại `794b1d7`. Đề xuất 15 ĐL, 2 CXN, 0 ĐNT. | Không có commit riêng |
| CF-008C | Huy | R09 | Giá tính theo ngày lịch Việt Nam; FX/tin tính theo thời lượng thực. Phân biệt thiếu, lỗi, tương lai và chưa đặt ngưỡng; test tránh dùng dữ liệu thu sau mốc lịch sử. Đối chiếu ICO/VCB thật; giá Giacaphe/tin dùng fixture. 158/158 test. | `2927217` |
| CF-006B và CF-SYNC-005 | Minh triển khai, Huy kiểm tra tích hợp | R13, R17 | Đồng bộ danh sách và chi tiết theo `NewsArticle`, khắc phục lỗi `news-detail`. 158 test repository và 8 ca bổ sung chạy trên PostgreSQL test. Một ca tái hiện giới hạn kiểm tra URL trước bản sửa. | `38181c4` |
| CF-006B.1 | Huy | R13 | Backend loại URL nguồn không an toàn; nhãn Chưa phân tích AI tách khỏi chất lượng metadata. Bổ sung 5 test repository. Tổng 163/163 đạt. | `92f9674` |
| CF-002C.2a | Huy | R13, R17 | Preview Tin 18094 dùng SQLite riêng và 18 bài mẫu có banner. Huy review desktop danh sách, chi tiết, phân trang và ca thiếu metadata. Sidebar giữ Chưa mở. | Preview trên `92f9674` |

## Kết quả TH5 và nguồn minh chứng

- Preview 18092 dùng PostgreSQL với **205 quan sát ICO thật qua 41 ngày và 52 quan sát FX thật**. API ngày 30/11 trả Robustas 140,2700 US cents/lb ngày 26/11 và 136,2900 ngày 25/11; biến động +2,9202% theo SQL của audit. Tập **315 quan sát ICO qua 63 ngày từ tháng 9–11** thuộc CSDL kiểm chứng riêng trong hồ sơ Hiệp. Fixture 517 quan sát chỉ có ở bộ test. [Kịch bản demo](kich-ban-demo.md) · [Hồ sơ ICO](kiem-chung-ico.md)
- Với ICO ID 205 và FX bán USD ID 52, khối lượng 1.000 kg và ngân sách 85.000.000 VND giả định cho chi phí 80.495.801 VND, chênh lệch −4.504.199 VND (−5,30%). CF-008A/B/C chỉ đánh giá điều kiện. Ngưỡng kiểm thử là giả định.
- Hiếu báo Superset 4.1.2 healthy trên máy mình, có DB metadata riêng, giữ metadata qua restart, kết nối BI chặn ghi và đọc `auth_user`, một dataset và một chart thử, web/n8n hoạt động và 145/145 test ở mốc tương ứng. CF-SYNC-004 trực tiếp kiểm tra Compose và sáu view/quyền BI trên DB test riêng. Chưa xác minh máy Hiếu hoặc việc Trang truy cập. Cổng 8088 của Huy là stack riêng.
- n8n 15679 hoạt động với workflow ICO **Inactive**. Huy đã review trực quan hai execution CLI đã lưu, một thành công và một lỗi khóa. Chưa có bằng chứng đủ bảy ngày theo lịch.

## Đóng góp từ sau CF-DOC-002

Bảng ghi đóng góp đã đối chiếu với mã, tài liệu hoặc kết quả kiểm thử. Không quy đổi số commit thành tỷ lệ đóng góp.

| Thành viên | Đóng góp đã xác nhận |
| --- | --- |
| Bùi Đăng Huy | Service và giao diện thu mua, ba service đánh giá cảnh báo, đồng bộ và audit. Các mốc và số test nằm trong bảng trên. |
| Bùi Gia Hiếu | Endpoint và workflow n8n ICO `91fe455`, `fe20f65`, `001e6e0`. PR #26 thêm Superset (`13eca0a`), quyền/kết nối BI (`6fa85b1`) và hướng dẫn bàn giao (`9063c23`). |
| Vũ Tuấn Hiệp | `045809c`, `fba2ee4` cho lịch sử ICO và PDF tháng hiện hành; `4e28902`, `a6b85df` cho collector HTML/RSS; `a332f59` cho từ điển dữ liệu. |
| Dương Quỳnh Trang | `8da462d` thêm DDL sáu view, `1c76d15` cập nhật đặc tả, `e675cb6` và `7ca07cf` thêm truy vấn, `931e03b` thiết kế dataset/chart/filter/layout. |
| Lưu Tuấn Minh | `7ea566c` thêm danh sách có tìm kiếm, lọc và phân trang. `38181c4` hoàn thiện chi tiết và mapping `NewsArticle`. |

## Việc còn mở theo người phụ trách

| Chủ trì | Phụ thuộc và việc tiếp theo |
| --- | --- |
| Huy | Chốt snapshot và API với Hiếu, kỳ so sánh, ngưỡng vận hành và khóa chống lặp cho cảnh báo. AI cần quyền nguồn, tập đánh giá và rubric. |
| Hiếu | Xác minh tài khoản/quyền Superset của Trang. Làm model/API kế hoạch và snapshot, rồi API tin, model/API cảnh báo, quyền đối tượng, API nguồn/run và n8n đa nguồn. |
| Hiệp | Chốt điều khoản và kỳ công bố, kiểm chứng Giacaphe giá/tin, chuẩn bị 20 mẫu giá/FX và báo cáo raw, revision, dòng lỗi. |
| Trang | Kiểm tra quyền Superset, dựng Thị trường và Chất lượng, đối chiếu ba KPI và xuất cấu hình. Dashboard Thu mua chờ dữ liệu kế hoạch/cảnh báo. |
| Minh | Sau TH5, phối hợp Hiếu chốt quyền truy cập và nối API tin; cùng Hiệp xác nhận quyền sử dụng excerpt và dữ liệu tin thật. Sidebar mở sau khi đủ điều kiện. Tiếp tục QA UI và tích hợp xử lý cảnh báo khi có API. |

## Bàn giao trước TH5 ngày 30/11/2026

1. Dùng 18092 cho thị trường và thu mua. Cổng 18090 chỉ dự phòng thị trường; cả hai dùng cùng PostgreSQL.
2. Trình bày cảnh báo bằng kết quả CF-008A/B/C. Quay phần Tin trên 18094 với banner dữ liệu mẫu; 18 bài mẫu không tính vào 60 tin sạch. Nếu trình bày n8n, mở hai execution cũ trên 15679 và giữ workflow Inactive. Superset chỉ demo trực tiếp khi môi trường và quyền đã được xác minh.
3. Ghi SHA, URL, người trình bày và kết quả diễn tập. Giữ nguyên preview, volume và phân công. [Kịch bản demo](kich-ban-demo.md) · [README giảng viên](../../README.md)

[ico]: https://github.com/DangHuy1302/project-htkdtm/commit/f63ee2e
[handoff]: https://github.com/DangHuy1302/project-htkdtm/commit/c33dae6
[audit]: https://github.com/DangHuy1302/project-htkdtm/commit/7b62b50
[layout]: https://github.com/DangHuy1302/project-htkdtm/commit/d6d4601
[home]: https://github.com/DangHuy1302/project-htkdtm/commit/19c7b39
[doc1]: https://github.com/DangHuy1302/project-htkdtm/commit/23c6274
[doc2]: https://github.com/DangHuy1302/project-htkdtm/commit/9115e49
[doc3]: https://github.com/DangHuy1302/project-htkdtm/commit/181db94
[sync]: https://github.com/DangHuy1302/project-htkdtm/commit/366d3dc
[pr12]: https://github.com/DangHuy1302/project-htkdtm/pull/12
[pr13]: https://github.com/DangHuy1302/project-htkdtm/pull/13
[pr14]: https://github.com/DangHuy1302/project-htkdtm/pull/14
[pr15]: https://github.com/DangHuy1302/project-htkdtm/pull/15
[pr16]: https://github.com/DangHuy1302/project-htkdtm/pull/16
[pr17]: https://github.com/DangHuy1302/project-htkdtm/pull/17
[n8nspec]: https://github.com/DangHuy1302/project-htkdtm/commit/584a427
[n8nrev]: https://github.com/DangHuy1302/project-htkdtm/commit/891a224
[n8n]: https://github.com/DangHuy1302/project-htkdtm/commit/ba46d28
[n8nreadme]: https://github.com/DangHuy1302/project-htkdtm/commit/0f2386c
[n8nendpoint]: https://github.com/DangHuy1302/project-htkdtm/commit/91fe455
[b2]: https://github.com/DangHuy1302/project-htkdtm/commit/936b21e
[b3]: https://github.com/DangHuy1302/project-htkdtm/commit/7a90970
[b4]: https://github.com/DangHuy1302/project-htkdtm/commit/5e69436
[b5]: https://github.com/DangHuy1302/project-htkdtm/commit/99a9e9e
[b6ui]: https://github.com/DangHuy1302/project-htkdtm/commit/b464524
[b6test]: https://github.com/DangHuy1302/project-htkdtm/commit/1c45f85
