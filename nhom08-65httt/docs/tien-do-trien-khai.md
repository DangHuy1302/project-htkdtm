# Tiến độ triển khai CafeFlow Market BI

- **Dự án** CafeFlow Market BI, Nhóm 8, lớp 65HTTT, học phần Hệ thống Kinh doanh thông minh.
- **Nhóm trưởng** Bùi Đăng Huy.
- **Cập nhật** 03/12/2026, giờ Việt Nam. Tổng kết cuối buổi.
- **SHA chốt** Nhánh `nhom08-65httt` tại `7db505f85f90b88926dc65cbd5028debbc73f8d0`, local khớp origin. **283/283 test backend** trên PostgreSQL test riêng. Roadmap cá nhân Huy **26/42**. Hồ sơ này chưa phải bàn giao cuối kỳ.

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
| CF-002C.2a | Huy | R13, R17 | Preview Tin dùng SQLite riêng và 18 bài mẫu có banner. Huy review desktop danh sách, chi tiết, phân trang và ca thiếu metadata. Sidebar giữ Chưa mở. | Preview trên `92f9674` |
| CF-008A.1 và CF-008D | Huy | R09 | Crossing, biến động as-of, evidence, priority và khóa theo định danh có version. Fixture và đối chiếu giá ICO chỉ đọc. Cuối CF-008D có 208/208 test backend. | `1b22e0a`, `df75c9a`, `51144aa`, `e50635b`, `569692c`, `d7ca47e` |
| CF-009A–D | Huy | R10 | Lớp LLM độc lập provider, taxonomy, schema, prompt version/hash, validator JSON và đối chiếu quote nhất quán. 232/232 backend tại CF-009D. Dùng mock/fixture, chưa đo bộ 40 tin. | `8383b27`, `87a2f55`, `44388c9`, `6a91c88` |
| CF-SYNC backend | Hiếu triển khai, Huy tích hợp | R05, R07–R09, R13 | PR #28 thêm plan/snapshot bất biến, #29 API đọc tin, #30 lưu cảnh báo và API giao việc/xử lý/audit. Migration graph và 269/269 backend đạt trên PostgreSQL test, gồm bản nháp AI. | `543bfc3`, `36c75c1`, `5cd81cd`, merge `d88c555` |
| CF-007D–H | Huy, dùng backend Hiếu | R08, R17 | Danh sách, tạo/sửa kế hoạch, phân quyền, lưu và đọc snapshot bất biến qua hai chế độ. 276/276 backend. Kiểm tra Edge 1440/390 px trên trang render từ fixture, gồm dữ liệu rỗng và lỗi. Đối chiếu giá/FX thật chỉ đọc. | `e0fc80d` |
| CF-008E–F | Huy, dùng ingestion và API Hiếu | R09, R13, R17 | 5 tệp +535/−7; sáu loại, hai transaction PostgreSQL cùng đến INSERT chỉ giữ một event, chạy lại sau xử lý giữ evidence/trạng thái/phân công/lịch sử. 283/283; chưa bật n8n hoặc tái kích hoạt cùng khóa. | `7db505f` |
| CF-009E–F | Huy, chờ phối hợp Hiếu | R10 | Service độc lập đã push, mock transport và store test. Còn model/migration AI, adapter PostgreSQL, cạnh tranh và phục hồi. | `9272b10` |

## Kết quả kiểm chứng và giới hạn

- ICO thật ID 205/200 là 140,2700/136,2900 US cents/lb, biến động +2,9202%. Cặp ICO 205 và FX bán USD 52 cho chi phí tham chiếu 80.495.801 VND với 1.000 kg/ngân sách 85 triệu giả định; chênh −4.504.199 VND (−5,30%). Đối chiếu chỉ đọc. CSDL thị trường dùng để đối chiếu chưa có bảng snapshot; cuộc thử lưu và cảnh báo ngân sách dùng DB test riêng.
- Bảy trang thu mua render từ fixture đã mở trong Edge desktop/mobile. 18 bài Tin mẫu TH5 đã review desktop, không tính vào 60 tin sạch. Test backend, đối chiếu SQL và ảnh giao diện là các loại minh chứng riêng. Chưa có ba luồng nghiệm thu R17 đầy đủ.
- CF-SYNC-004 đã kiểm Compose và sáu view/quyền BI trên DB test. Superset 4.1.2 hoạt động theo báo cáo của Hiếu; chưa xác minh quyền của Trang hay đủ tám view. Hồ sơ n8n có hai execution CLI ICO; chưa bật tích hợp cảnh báo, chưa chứng minh lịch đa nguồn hay đủ bảy ngày.

## Thống kê Git tại SHA chốt

Phạm vi `nhom08-65httt/` trên lịch sử đến `7db505f`. Mỗi SHA được tính một lần trên nhánh nhóm, kể cả khi từng xuất hiện trên nhánh cá nhân. Tính merge nếu nội dung nhóm thay đổi so với parent thứ nhất, loại hai merge không mang diff nhóm (`dec432b`, `e97c786`). Chỉ tính tác giả thuộc nhóm. Đối chiếu danh sách nhóm và danh tính Git: Huy còn dùng `DangHuy1302` và `Đăng Huy`, Hiếu dùng `Lovefjve` và `Gia Hiếu`, Hiệp dùng `VŨ TUẤN HIỆP`, Trang dùng `Duong Quynh Trang`, Minh dùng tên đầy đủ. Cột loại dùng tiền tố thông điệp đúng mẫu cho commit trực tiếp. Có **60 commit feat/fix** và **65 commit trực tiếp chạm `src/`**, gồm cả test/cấu hình nếu có; hai cách đếm có mục đích khác nhau.

Insertions/deletions là `git --numstat` của commit trực tiếp trên tệp văn bản thuộc nhóm, cộng theo tác giả. Merge được đếm riêng và bỏ khỏi phép cộng dòng để tránh tính lần hai khi tích hợp. Binary không có số dòng. Net = thêm trừ xóa. Các số liệu mô tả lịch sử Git và không được dùng làm điểm đóng góp.

| Phạm vi / tác giả | Tổng | Trực tiếp | Merge | feat | fix | docs | test | chore | Khác | Thêm | Xóa | Net |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| Bùi Đăng Huy | 51 | 49 | 2 | 28 | 3 | 17 | 1 | 0 | 0 | 13.118 | 750 | 12.368 |
| Bùi Gia Hiếu | 34 | 16 | 18 | 11 | 0 | 4 | 0 | 0 | 1 | 3.906 | 94 | 3.812 |
| Vũ Tuấn Hiệp | 22 | 14 | 8 | 5 | 3 | 5 | 0 | 0 | 1 | 4.290 | 348 | 3.942 |
| Dương Quỳnh Trang | 13 | 13 | 0 | 8 | 0 | 5 | 0 | 0 | 0 | 1.332 | 2 | 1.330 |
| Lưu Tuấn Minh | 3 | 3 | 0 | 2 | 0 | 1 | 0 | 0 | 0 | 714 | 26 | 688 |
| **Toàn nhóm** | 123 | 95 | 28 | 54 | 6 | 32 | 1 | 0 | 2 | 23.360 | 1.220 | 22.140 |
| Từ sau tổng kết `e380409` | 23 | 19 | 4 | 17 | 2 | 0 | 0 | 0 | 0 | 9.624 | 168 | 9.456 |
| Ngày 03/12 ICT đến SHA chốt | 1 | 1 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 535 | 7 | 528 |

Ngày tính theo thời điểm commit quy đổi sang UTC+7. Dòng ngày 03/12 tính commit `7db505f`. Phiên cập nhật tài liệu này chưa tạo commit. Số liệu dừng trước diff hồ sơ bên dưới.

## Dòng vật lý đang theo dõi

Đếm blob văn bản của Git tại `7db505f`, gồm dòng trống và comment. Mỗi tệp thuộc đúng một nhóm, ưu tiên migration, test và fixture trước khi phân loại ngôn ngữ/chức năng. Loại đề cương Word, ba placeholder rỗng, dữ liệu thô, log/cache, dependency cài đặt, dump và binary. JSON workflow n8n thuộc cấu hình, chưa có export dashboard Superset đã theo dõi. Đếm dòng hiện tại riêng với lượt thêm/xóa trong lịch sử.

| Nhóm | Tệp | Dòng vật lý |
| --- | ---: | ---: |
| Backend Python | 65 | 7.962 |
| Frontend HTML/CSS/JS | 22 | 1.686 |
| SQL/Data Engineering | 9 | 843 |
| Analytics Python/Pandas | 3 | 187 |
| Test | 34 | 7.025 |
| Migration | 10 | 457 |
| Cấu hình/vận hành | 12 | 631 |
| Tài liệu Markdown | 18 | 1.955 |
| Fixture | 4 | 100 |
| **Tổng văn bản** | **177** | **20.846** |

Theo đuôi tệp: Python 15.739 dòng, HTML 1.115, CSS 600, JS 21, SQL 843, Markdown 1.955, JSON 245, CSV 16, YAML 131, shell 43, Dockerfile 24 và metadata văn bản còn lại 114. Đây là một cách phân nhóm khác của cùng dữ liệu; ví dụ fixture HTML và test Python có hàng riêng trong bảng trên.

## Đóng góp và việc tiếp theo

| Thành viên | Phần đã đối chiếu trong Git và hồ sơ kiểm chứng | Phần còn mở |
| --- | --- | --- |
| Bùi Đăng Huy | Nền ICO và Tổng quan, giao diện thu mua CF-007D–H, pipeline và kiểm thử CF-008E–F, AI CF-009A–D. Service `9272b10` mới tách khỏi phần lưu AI. | Chốt quyền Tin, model/migration AI với Hiếu, quyền nguồn và bộ đánh giá R10/R12. Chốt policy vận hành và tái kích hoạt trước khi nối lịch cảnh báo. |
| Bùi Gia Hiếu | Endpoint/lịch ICO, hạ tầng Superset. PR #28–30 bàn giao model/API thu mua, API tin và model/API xử lý cảnh báo. | Chốt quyền và giao diện với Minh, việc lưu AI với Huy, role BI và quy trình triển khai/đa nguồn n8n. |
| Vũ Tuấn Hiệp | Collector ICO/VCB/Giacaphe, từ điển và hồ sơ raw. `5b21bbc` cùng merge `bd7fba6` bổ sung `v_news_topics`, `v_collection_history` và GRANT. | Xác minh đủ tám view bằng role BI, chốt quyền, lịch nguồn và 20 mẫu đối chiếu. |
| Dương Quỳnh Trang | Sáu DDL view ban đầu, SQL KPI và cấu hình Superset. `0918f1d` và `2408a36` thêm thống kê mô tả, xu hướng/biến động Pandas, test và fixture; nằm ngoài suite backend đã báo. | Xác minh quyền truy cập, chạy kiểm chứng analytics riêng, dựng ba dashboard, đối chiếu KPI và export cấu hình. |
| Lưu Tuấn Minh | `7ea566c` và `38181c4` nối danh sách/chi tiết Tin, lọc, phân trang. Bản fixture TH5 có minh chứng desktop. Chưa thấy commit mới sau `e380409`. | Nối API Tin và giao diện xử lý cảnh báo, thống nhất quyền trang/nguồn, hỗ trợ QA. |

## Việc còn mở theo người phụ trách

Ưu tiên CF-002C.2 sau khi Hiếu/Hiệp/Huy chốt quyền trang và quyền trích đoạn; Minh nối UI với hợp đồng đã có. Sau khi Huy và Hiếu chốt chủ trì model AI, nối PostgreSQL cho CF-009E–F và giữ tập khóa riêng cho CF-009G. Trình diễn theo phiên bản và dữ liệu phù hợp. Kịch bản và lệnh ở [Demo](kich-ban-demo.md). Quy tắc đóng góp ở [README giảng viên](../../README.md).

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
