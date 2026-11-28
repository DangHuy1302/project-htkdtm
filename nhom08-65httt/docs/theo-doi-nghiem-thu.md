# Theo dõi nghiệm thu CafeFlow Market BI

Các cột **Đầu ra**, **Điều kiện hoàn thành và minh chứng** và **Chủ trì** trích từ mục 16.2 của [đề cương hiện hành](De_cuong_CafeFlow_Market_BI_Nhom8.docx). Cột trạng thái dùng ký hiệu của đề cương và phản ánh bằng chứng đã rà ngày 29/11/2026 tại `1c45f85`. Ngày trong bảng là ngày kiểm tra minh chứng.

| Ký hiệu | Ý nghĩa |
| --- | --- |
| CXN | Chưa xác nhận triển khai |
| ĐL | Đang làm, có commit |
| CKT | Chờ kiểm thử |
| ĐNT | Đã nghiệm thu, có minh chứng |

Một mốc CF hoàn thành có thể cung cấp minh chứng cho một phần đầu ra. Các dòng ĐL dưới đây có commit hoặc tài liệu kiểm chứng đầu ra đang thực hiện. Bản đặc tả chưa đi kèm triển khai giữ CXN. Chỉ chuyển ĐNT khi đáp ứng đủ tiêu chí và nhóm trưởng xác nhận minh chứng. **Hiện có 0/17 đầu ra ĐNT.**

## Bảng R01–R17

| Mã | Đầu ra | Điều kiện hoàn thành và minh chứng | Chủ trì | Trạng thái | Minh chứng, kết quả đã kiểm tra và phần còn thiếu | Ngày kiểm tra |
| --- | --- | --- | --- | --- | --- | --- |
| R01 | Nguồn và quyền | Danh mục URL, loại giá, lịch chạy, trường dữ liệu và điều khoản; ghi rõ nguồn kỳ hạn trực tiếp/công bố lại. Có biên bản chốt nguồn. | Hiệp, Huy phối hợp | ĐL | [Hồ sơ ICO](kiem-chung-ico.md) có URL, loại giá và mẫu kỹ thuật. VCB XML đã tích hợp qua [PR #12][fx]. Cần biên bản chốt quyền/lịch từng nguồn, phân loại kỳ hạn công bố lại và xác nhận điều kiện feed sàn. | 29/11/2026 |
| R02 | Collector nguồn | Thu tự động PDF, HTML, XML và tin theo nguồn đã chốt; raw, status, hash, timestamp và lỗi được lưu. Có mẫu đối chiếu từng parser. | Hiệp | ĐL | [f63ee2e][ico] có PDF, [PR #12][fx] có XML Vietcombank. Preview có 110 giá ICO và 52 tỷ giá, raw/hash/thời điểm/log được lưu. Kho tháng 11 GET 404 ngày 29/11. Hai tháng đã có hồ sơ, cần tối thiểu ba tháng, collector Giacaphe HTML, tin và mẫu từng parser. | 29/11/2026 |
| R03 | ETL tăng dần | Chạy lại cùng đầu vào không tạo trùng; giữ bản sửa; không tự điền giá thiếu; có test và log. | Hiệp | ĐL | [Hồ sơ ICO](kiem-chung-ico.md) có nạp lặp cùng raw và bỏ ngày trống. [PR #12][fx] thêm kiểm thử chạy lặp, bản sửa và truy vết FX. Test Tổng quan kiểm tra chọn bản hiện hành. Cần minh chứng lần nguồn sửa giá thực và nạp lặp ở các nguồn mới. | 29/11/2026 |
| R04 | Chất lượng dữ liệu | Cách ly giá sai đơn vị/ngày/high-low; báo tuổi dữ liệu và tỷ lệ lỗi. Có 20 mẫu đối chiếu và ca lỗi tái hiện. | Hiệp | ĐL | Có \u0060QualityIssue\u0060, số dòng bị loại, [SQL chất lượng ICO][quality] và độ mới ICO/FX trên Tổng quan [5e69436][fresh]. Lần ICO 404 được ghi nhận, dữ liệu hợp lệ trước vẫn hiển thị. Cần 20 mẫu, ca lỗi đơn vị/ngày/high-low và tỷ lệ lỗi đa nguồn. | 29/11/2026 |
| R05 | Kho dữ liệu | Migration/DDL, fact/dimension và grain đúng mục 8; raw_id/observation_id truy ngược được. Có từ điển và sơ đồ. | Hiệp, Hiếu hỗ trợ | ĐL | Migration giá và FX trong [f63ee2e][ico] và [PR #12][fx] đã chạy qua PostgreSQL, truy vết về run/raw. Cần từ điển và sơ đồ đủ phạm vi, cùng grain cho tin, kế hoạch, cảnh báo và bản tin. | 29/11/2026 |
| R06 | View và KPI | View giá, FX, chủ đề, kế hoạch, cảnh báo và pipeline; SQL đối chiếu ít nhất 3 KPI, không nhân bản khi nối fact. | Hiệp | ĐL | [SQL ICO][market] và [SQL VCB][fxtest] có đối chiếu KPI giá, biến động và tuổi dữ liệu. Tổng quan từ [936b21e][kpi] đến [1c45f85][head] khớp SQL/API. Cần DDL/view đúng grain cho đủ phân hệ và kiểm thử chống nhân bản khi nối fact. | 29/11/2026 |
| R07 | Tài khoản và API | Hai vai trò; CRUD đúng quyền/đối tượng; hợp đồng JSON và mã lỗi; demo hợp lệ, thiếu trường và bị từ chối. | Hiếu | ĐL | [bce18d6][roles] và [122abbb][roles_test] thêm Admin/Analyst, test Wagtail, sai quyền, CSRF và API giá/FX công khai chỉ đọc. Cần API CRUD nghiệp vụ, quyền theo đối tượng, hợp đồng JSON và demo hợp lệ/thiếu trường/bị từ chối. | 29/11/2026 |
| R08 | Kế hoạch và kịch bản | Nhập Q/ngân sách, chọn observation, tính đúng quy đổi/chi phí, lưu và đọc lại đầy đủ. Đối chiếu phép tính bằng một ca tay. | Huy, Hiếu hỗ trợ | CXN | Có [đề xuất hợp đồng](ke-hoach-trien-khai.md). CF-007A, CF-007B và CF-007C chưa triển khai. Cần chốt đơn vị, loại FX, độ mới, làm tròn, snapshot, quyền chủ sở hữu và ca tính tay. | 29/11/2026 |
| R09 | Cảnh báo | Ngưỡng giá/ngân sách/độ mới; có chứng cứ và khóa chống lặp; không tạo lặp cùng sự kiện; có ca test vượt/không vượt. | Huy | CXN | Có [đặc tả cảnh báo](dac-ta-tin-va-canh-bao.md). Cần chốt ngưỡng, evidence, khóa chống lặp, cập nhật đồng thời và chuẩn bị ca vượt/không vượt. Chưa có rule chạy. | 29/11/2026 |
| R10 | AI trích sự kiện | JSON hợp lệ, chủ đề và dẫn chứng; lưu model/prompt/hash; đủ 40 tin kiểm thử, điểm thực đo và phân tích lỗi. | Huy, Cả nhóm rà mẫu | CXN | Chưa có triển khai AI hoặc điểm thực đo. Cần quyền lưu/gửi nội dung, taxonomy, schema JSON, model/prompt/hash và 40 tin kiểm thử độc lập. | 29/11/2026 |
| R11 | Ba dashboard | Đủ 3 dashboard và 10 biểu đồ/bảng tổng; lọc nguồn/ngày/loại giá; 3 KPI khớp SQL; có tệp xuất và demo. | Trang, Hiệp cấp view | ĐL | [Đặc tả dashboard](dac-ta-dashboard.md), truy vấn SQL và [hướng dẫn đối chiếu](huong-dan-doi-chieu-kpi.md) đã có. Superset riêng trả HTTP tới đăng nhập. Cần view BI, quyền đọc, đủ ba dashboard với bộ lọc, tệp xuất và demo. Biểu đồ Django là phần Tổng quan. | 29/11/2026 |
| R12 | Bản tin AI | Số liệu lấy từ mã tính, mỗi nhận định có evidence/URL; kỳ dữ liệu và bản thiếu nguồn rõ. Kiểm tra 20 bản tin/tình huống. | Huy, Minh hỗ trợ QA | CXN | Có [đề xuất API bản tin](ke-hoach-trien-khai.md). Cần KPI từ mã tính, kỳ dữ liệu, evidence ID/URL, quy tắc thiếu nguồn và 20 tình huống. Chưa có bản tin chạy. | 29/11/2026 |
| R13 | Tin và xử lý việc | Danh sách/chi tiết tin lọc được; link nguồn; form trạng thái/ghi chú lưu qua API; lịch sử đọc lại đúng. Có ca UI và ảnh demo. | Minh, Hiếu cấp API | CXN | [8ad4843][news] có đặc tả. Cần dữ liệu tin, API/quyền, giao diện chạy, kiểm tra lưu/đọc lại và ảnh demo. | 29/11/2026 |
| R14 | Lịch n8n | Workflow gọi collector → ETL → cảnh báo theo lịch; có xác thực, khóa chạy chồng, retry giới hạn và ít nhất 7 ngày log. | Hiếu, Hiệp phối hợp | ĐL | [ba46d28][n8n] đã thêm dịch vụ và [đặc tả](dac-ta-tich-hop-n8n.md). [91fe455][endpoint] có endpoint, test và host web trên nhánh riêng. Chưa xác minh n8n chạy, workflow lịch/ETL/cảnh báo, retry và 7 ngày log. | 29/11/2026 |
| R15 | Môi trường Docker | Web, PostgreSQL, Superset, n8n khởi động theo README; volume giữ dữ liệu khi khởi động lại; .env.example không có khóa thật. | Hiếu | ĐL | Compose web/db đã kiểm tra giữ volume. Nhánh nhóm có cấu hình n8n và mẫu env. Lỗi kéo image n8n còn mở. Superset chạy riêng. Cần chạy bốn dịch vụ theo README, xử lý ignore tại context src/ và kiểm tra lại lỗi web exit 137. | 29/11/2026 |
| R16 | Mã nguồn và tài liệu | Thư mục nhóm, commit/PR; README, API, từ điển, workflow/dashboard xuất, báo cáo nguồn/test và danh mục lỗi còn mở. | Hiếu, Cả nhóm bổ sung | ĐL | Có nền tảng [f63ee2e][ico], layout [d6d4601][layout], Tổng quan [19c7b39][overview] và [1c45f85][head], README, CF-DOC-001 và bằng chứng kiểm thử. Cần từ điển đầy đủ, tài liệu API nghiệp vụ, file workflow/dashboard xuất. | 29/11/2026 |
| R17 | Demo và nghiệm thu | 3 luồng đầu cuối có kết quả; ít nhất một luồng dùng giá thu thật; ca giả lập có nhãn; kiểm thử sai quyền, nguồn lỗi và nạp lặp. | Huy, Cả nhóm demo | ĐL | [Hồ sơ ICO](kiem-chung-ico.md) có luồng thật, nguồn lỗi và nạp lặp. [1c45f85][head] có 43/43 test, gồm quyền sai và fixture Tổng quan tách dữ liệu demo. Cần đủ ba luồng, diễn tập và kiểm tra trực quan desktop/mobile trên bản cuối. | 29/11/2026 |

Đối chiếu thêm [nhật ký tiến độ CF](tien-do-trien-khai.md) và [kịch bản demo](kich-ban-demo.md). Khi xác nhận một mã R, ghi ngày, người kiểm tra, môi trường/SHA và liên kết bằng chứng hoặc Issue/PR.

[ico]: https://github.com/DangHuy1302/project-htkdtm/commit/f63ee2ea605ed86e9193c904015ef4fb6cc28a91
[layout]: https://github.com/DangHuy1302/project-htkdtm/commit/d6d4601a0e5b886639fec5b584d8914d7c3dbbc7
[overview]: https://github.com/DangHuy1302/project-htkdtm/commit/19c7b399dd8eaa657a376664b0da993e8a0e749b
[fx]: https://github.com/DangHuy1302/project-htkdtm/pull/12
[quality]: https://github.com/DangHuy1302/project-htkdtm/commit/89b80b3
[fresh]: https://github.com/DangHuy1302/project-htkdtm/commit/5e69436
[market]: https://github.com/DangHuy1302/project-htkdtm/commit/e34ece5
[fxtest]: https://github.com/DangHuy1302/project-htkdtm/commit/7dd19d0
[kpi]: https://github.com/DangHuy1302/project-htkdtm/commit/936b21e
[head]: https://github.com/DangHuy1302/project-htkdtm/commit/1c45f85
[roles]: https://github.com/DangHuy1302/project-htkdtm/commit/bce18d6
[roles_test]: https://github.com/DangHuy1302/project-htkdtm/commit/122abbb
[news]: https://github.com/DangHuy1302/project-htkdtm/commit/8ad4843
[n8n]: https://github.com/DangHuy1302/project-htkdtm/commit/ba46d28
[endpoint]: https://github.com/DangHuy1302/project-htkdtm/commit/91fe455
