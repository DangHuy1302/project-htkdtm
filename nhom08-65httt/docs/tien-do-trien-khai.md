# Tiến độ triển khai CafeFlow Market BI

- **Dự án** CafeFlow Market BI, Nhóm 8, lớp 65HTTT, học phần Hệ thống Kinh doanh thông minh.
- **Nhóm trưởng** Bùi Đăng Huy.
- **Cập nhật** Cuối buổi 28–29/11/2026, giờ Việt Nam. Chuẩn bị TH5 ngày 30/11/2026.
- **Mốc bàn giao** `nhom08-65httt` tại `1c45f85504421fc24084633fa09fcf2399c53f44`, khớp `origin/nhom08-65httt` sau fetch (0 trước, 0 sau). Trước CF-DOC-002, Git chỉ báo `debug.log` chưa được theo dõi.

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
| CF-003, mốc C | Hiếu | R14–R16 | Đặc tả n8n, Compose và hướng dẫn đã tích hợp. Compose đã qua `config --quiet` trong lần thử CF-002B.3. Lần kéo image n8n thất bại. Nhánh cá nhân có endpoint, test và cấu hình host nội bộ. | [584a427][n8nspec], [891a224][n8nrev], [ba46d28][n8n], [0f2386c][n8nreadme], [PR #15][pr15], [PR #16][pr16], [PR #17][pr17]. [91fe455][n8nendpoint] chưa vào nhánh nhóm. |
| CF-002B.2 | Huy | R06, R16–R17 | KPI giá ICO Robustas hiện hành theo ngày hiệu lực. Giá, đơn vị và ngày khớp SQL KPI-01. | [936b21e][b2] |
| CF-002B.3 | Huy | R06, R16–R17 | So hai quan sát hợp lệ liền nhau. SQL/API/giao diện khớp. 27/27 test sau rebase. | [7a90970][b3] |
| CF-002B.4 | Huy | R04, R06, R16–R17 | Tình trạng nguồn, độ mới ICO và ba loại USD/VND. SQL/API khớp với cùng thời điểm tham chiếu. Ca ICO HTTP 404 vẫn hiển thị bản hợp lệ trước và ẩn lỗi nội bộ. 33/33 test. | [5e69436][b4] |
| CF-002B.5 | Huy | R06, R16–R17 | SVG lịch sử, bảng chi tiết và lọc 30/90 ngày/toàn bộ. Dữ liệu thật khớp SQL/API. 41/41 test. | [99a9e9e][b5] |
| CF-002B.6 | Huy | R04, R06, R16–R17 | Hoàn thiện nội dung và hiển thị nguồn khi thu gọn, thêm hai test tích hợp. 43/43 test, system check và kiểm tra migration đạt. HTTP trang, API, static và luồng tới đăng nhập CMS đạt. | [b464524][b6ui], [1c45f85][b6test] |

## Kết quả Tổng quan tại HEAD bàn giao

- Preview dùng dữ liệu thật gồm 110 giá ICO tháng 10/2026 cho 5 chuỗi và 52 tỷ giá hiện hành VCB. Robustas có 22 điểm từ 01–30/10, giá đầu 164,8700 và giá cuối 156,8400 US cents/lb. Hai điểm cuối là 155,4900 ngày 29/10 và 156,8400 ngày 30/10, tăng 1,3500 US cents/lb, tương đương 0,8682%.
- Ba bộ lọc cho cùng 22 điểm trên bộ dữ liệu tháng 10. Fixture riêng của test chứa 517 quan sát hợp lệ, tạo 28 điểm ở 30 ngày, 87 ở 90 ngày và hiển thị 500 ở chế độ Toàn bộ kèm tổng 517. Fixture chỉ nằm trong CSDL test.
- Tổng quan dùng 3 truy vấn. Lượt đọc ICO trả tối đa 30, 90 hoặc 500 hàng theo bộ lọc. Chế độ Toàn bộ vẫn cần PostgreSQL tính tổng và ngày đầu trên chuỗi hợp lệ. Tuổi dữ liệu và giá đối chiếu với SQL/API. Chưa kiểm tra trực quan desktop/mobile ở phiên bản cuối. Kiểm tra trình duyệt mốc CF-002A và CF-002B.1 là bằng chứng cho các phiên bản đó. [Kịch bản và môi trường](kich-ban-demo.md)

## Đóng góp từ sau CF-DOC-001

Đếm theo phạm vi `181db94..1c45f85`. Commit thường được phân loại theo tệp thay đổi. SQL, cấu hình và test dưới `src/` nằm cùng nhóm kỹ thuật. Merge được đếm riêng theo số cha của commit, gồm merge nhánh cá nhân và các PR. Bảng không dùng số commit để tính tỷ lệ đóng góp.

| Thành viên | Kỹ thuật / tài liệu / merge | Đóng góp xác nhận và phần tiếp theo |
| --- | --- | --- |
| Bùi Đăng Huy | 6 / 0 / 0 | Các mốc CF-002B.2–B.6, SQL/API đối chiếu trên dữ liệu thật và bộ test 43 ca tại HEAD. Tiếp theo CF-007A, rồi CF-007B và CF-007C. |
| Bùi Gia Hiếu | 3 / 3 / 7 | [bce18d6][roles], [122abbb][rolestest] thêm quyền và test, [ba46d28][n8n] thêm Compose, tài liệu và merge PR #13–17. `91fe455` nằm ngoài phép đếm nhánh nhóm. Tiếp theo endpoint/workflow, cấu hình môi trường, quyền đối tượng và API nghiệp vụ. |
| Vũ Tuấn Hiệp | 4 / 0 / 6 | [PR #12][pr12] tích hợp parser/collector VCB, bảng FX, kiểm tra nạp lặp và trang/API. [28808f2][fxmarkup] thêm markup cho tỷ giá và test. Các merge trong lịch sử FX không đại diện sáu chức năng riêng. Tiếp theo chuẩn hóa nguồn, dữ liệu lỗi, lịch sử ICO và bàn giao view BI. |
| Dương Quỳnh Trang | 3 / 2 / 0 | Trong CF-005, [e34ece5][sqlkpi], [89b80b3][sqlquality], [7dd19d0][sqlfx] là truy vấn SQL đối chiếu. [38cea00][bimap] và [366d3dc][sync] ghi mapping và hướng dẫn. Cần view/tài khoản chỉ đọc để dựng, đối chiếu và xuất ba dashboard. |
| Lưu Tuấn Minh | 0 / 0 / 0 | [8ad4843][news] trước CF-DOC-001 là đặc tả giao diện tin/cảnh báo. Chưa thấy commit mới của Minh trong nhánh đã fetch. Tiếp theo UI và QA khi có tin sạch, API, tài khoản và hợp đồng cảnh báo. |

## Việc còn mở theo người phụ trách

| Chủ trì | Việc cần giải quyết | Bằng chứng cuối buổi |
| --- | --- | --- |
| Hiệp, Huy phối hợp R01 | Chốt quyền nguồn, lịch sử ICO tối thiểu ba tháng, collector Giacaphe và tin. Chốt bản sửa thật, bộ 20 mẫu chất lượng và view BI. | Hai tháng trong hồ sơ cũ, một tháng trong preview hiện tại. URL kho tháng 11 trả HTTP 404 ở lần chạy và lần GET kiểm tra ngày 29/11. Collector Giacaphe và tin chưa có trên nhánh nhóm. |
| Hiệp và Trang, Hiếu hỗ trợ quyền | Bàn giao view theo grain, quyền đọc PostgreSQL và kết nối Superset trước khi dựng dashboard. | Nhánh nhóm có SQL SELECT đối chiếu, chưa có DDL view BI hoặc file dashboard xuất. Superset riêng trả HTTP đến trang đăng nhập. Kiểm tra metadata chỉ đọc thấy 0 dashboard hoặc kết nối mang tên CafeFlow. |
| Hiếu, Hiệp phối hợp R14 | Tích hợp và kiểm thử endpoint, host Compose, workflow, lịch, retry, khóa và 7 ngày log. Rà `.dockerignore` tại build context `src/`. | `91fe455` có endpoint/test và thêm host `web` trên nhánh cá nhân. Nhánh nhóm có cấu hình dịch vụ n8n nhưng chưa có image/container/volume n8n thực tế trong lần kiểm kê. Tệp ignore nằm dưới `src/backend/`, không nằm tại context `src/`. |
| Hiếu | Kiểm tra vòng đời web, phân quyền và API nghiệp vụ. | Container cũ thoát 137 với `OOMKilled=false`, nguyên nhân chưa xác minh. API giá/FX công khai chỉ đọc. Có test Admin/Analyst, Wagtail và CSRF, chưa có CRUD nghiệp vụ/quyền theo đối tượng. |
| Huy và Minh, Hiếu cấp API | Chốt hợp đồng thao tác cảnh báo, API tin/cảnh báo và ca QA. | Có đặc tả và test nền tảng. Chưa có form trạng thái lưu và đọc lại qua API. |

## Bàn giao trước TH5 ngày 30/11/2026

1. Dùng preview chính `18089` tại `1c45f85`, dự phòng `18088` tại `99a9e9e`. Hai bản cùng dùng PostgreSQL kiểm thử, nên dự phòng này thay thế lỗi tiến trình web, còn sự cố CSDL dùng quy trình dựng riêng trong [kịch bản demo](kich-ban-demo.md).
2. Chốt người trình bày và chạy thử luồng Tổng quan → Thị trường → API/SQL, FX và trạng thái nguồn lỗi. Chụp màn hình sạch thông tin nhạy cảm, ghi SHA/test/giới hạn và kiểm tra danh sách nộp theo [README giảng viên](../../README.md). Các luồng dự kiến chỉ minh họa qua đặc tả.
3. Sau phần chuẩn bị TH5, Huy bắt đầu **CF-007A — Service quy đổi đơn vị giá**, tiếp theo **CF-007B** và **CF-007C**. Giữ ba mốc riêng, chốt phạm vi hai mốc sau trước khi viết mã.
4. Trước R08, chốt với Hiệp và Hiếu đơn vị/cặp tiền, loại FX và quy tắc chọn theo ngày hiệu lực, Decimal/làm tròn, dữ liệu thiếu hoặc cũ, mẫu tính tay, snapshot giá/FX và quyền chủ sở hữu. Trước R09, chốt ngưỡng, độ mới theo nguồn, dấu vết chứng cứ, khóa sự kiện và hành động cập nhật đồng thời. Trước R10, chốt quyền lưu/gửi tin, taxonomy, schema JSON và tập đánh giá 20 tin phát triển/40 tin kiểm thử. Trước R12, chốt KPI do mã tính, kỳ dữ liệu, evidence ID/URL, xử lý thiếu nguồn và bộ 20 tình huống với Minh. [Kế hoạch triển khai](ke-hoach-trien-khai.md)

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
[roles]: https://github.com/DangHuy1302/project-htkdtm/commit/bce18d6
[rolestest]: https://github.com/DangHuy1302/project-htkdtm/commit/122abbb
[fxmarkup]: https://github.com/DangHuy1302/project-htkdtm/commit/28808f2
[sqlkpi]: https://github.com/DangHuy1302/project-htkdtm/commit/e34ece5
[sqlquality]: https://github.com/DangHuy1302/project-htkdtm/commit/89b80b3
[sqlfx]: https://github.com/DangHuy1302/project-htkdtm/commit/7dd19d0
[bimap]: https://github.com/DangHuy1302/project-htkdtm/commit/38cea00
[news]: https://github.com/DangHuy1302/project-htkdtm/commit/8ad4843
