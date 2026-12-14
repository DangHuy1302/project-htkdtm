# Rà soát quyền dùng dữ liệu và tin cho AI

**Ngày đối chiếu:** 14/12/2026 (giờ Việt Nam)
**Phạm vi:** ICO, Giacaphe, Vietcombank và VietnamBiz.
**Ý nghĩa:** rà soát trang/điều khoản công khai để nhóm chốt policy; đây không phải ý kiến pháp lý hay giấy phép do chủ nguồn cấp.

## Kết luận để chốt policy

Chưa nguồn nào xác nhận công khai đủ cả bốn quyền của dự án: **thu thập định kỳ, lưu dữ liệu thô/đoạn trích, hiển thị lại và gửi dữ liệu cho AI**. Trang mở được, có RSS/XML/PDF hoặc nút tải Excel chỉ chứng minh có đường truy cập; không tự cấp phép cho crawl thường xuyên, lưu lâu dài, tái phân phối hoặc xử lý qua nhà cung cấp AI.

Tạm áp dụng cho tới khi có xác nhận theo từng mục đích: chỉ đọc để khảo sát và ghi nguồn/URL; không nạp toàn văn hay excerpt tin vào corpus; không hiển thị lại dữ liệu nguồn ra ngoài nhóm; không gửi tin, PDF/raw hoặc tỷ giá nguồn tới dịch vụ AI. Mọi bản raw đã có trong môi trường kỹ thuật cần được giữ ở vùng hạn chế truy cập theo hồ sơ dự án hiện hành, không đưa vào bộ đánh giá hoặc phát hành lại khi chưa chốt phạm vi quyền.

## Ma trận quyền theo nguồn

“Chưa xác nhận” nghĩa là chưa có điều khoản cấp quyền đủ rõ hoặc văn bản cho dự án; không khẳng định việc sử dụng chắc chắn bị cấm.

| Nguồn | Thu thập | Lưu raw/metadata/excerpt | Hiển thị lại | Gửi dữ liệu cho AI | Quyết định vận hành tạm thời |
| --- | --- | --- | --- | --- | --- |
| **ICO — I-CIP** | PDF giá công khai và lịch công bố công khai. ICO nói giá đăng hằng ngày, tải lên trước 10:00 GMT; Excel miễn phí theo yêu cầu cho thành viên ICO, tổ chức liên chính phủ và nhà nghiên cứu học thuật; nhóm khác liên hệ để nhận báo giá. Chưa thấy giấy phép crawl tự động. | Chưa thấy giấy phép mở hoặc thời hạn lưu raw/copy. Miễn phí truy cập học thuật không đồng nghĩa với quyền lưu và tái phân phối. | Trang ghi © ICO; chưa thấy quyền phát hành lại bảng/chuỗi đã trích xuất. Cần xác nhận nếu dashboard ra ngoài nhóm. | Không thấy điều khoản cho phép gửi dữ liệu hoặc PDF vào mô hình AI. | Chỉ dùng để khảo sát/đối chiếu hạn chế; giữ nguồn, ngày và đơn vị; xin xác nhận cho collector lưu định kỳ, dashboard và AI. |
| **Giacaphe — giá và RSS tin** | Trang giá và RSS truy cập công khai. Điều khoản tại thời điểm đối chiếu chỉ ghi “Nội dung đang được cập nhật…”. Chưa xác nhận quyền crawl tự động. | Chưa xác nhận lưu giá, tiêu đề, excerpt hay raw RSS. Giới hạn excerpt 220 ký tự trong collector là giới hạn kỹ thuật, không phải giấy phép. | Chưa xác nhận quyền phát lại giá/tiêu đề/excerpt. Trang giá nói dữ liệu tham khảo và có thể khác theo thời điểm, khu vực, đơn vị thu mua. | Chưa xác nhận quyền gửi RSS description, tiêu đề hay thân bài cho AI. | Tắt nạp RSS vào corpus; giữ URL để xin phép. Với giá, không phát hành lại số liệu cho tới khi có phạm vi dùng được chốt. |
| **Vietcombank — FX** | Trang chính thức có nút Excel và liên kết XML; trang ghi thời điểm cập nhật và giá chỉ mang tính tham khảo. Chưa thấy điều khoản về tần suất thu thập tự động hoặc giới hạn gọi XML. | Chưa thấy quyền lưu raw XML dài hạn hoặc lưu/đồng bộ lịch sử. | Chưa thấy quyền phát lại bảng FX trong dashboard; cần ghi nguồn/timestamp nếu được cấp phép. | Không thấy điều khoản cho phép gửi FX/XML tới dịch vụ AI; hiện chưa có nhu cầu gửi số FX cho AI. | Chỉ lấy mẫu kỹ thuật để đối chiếu khi môi trường được bật; không phát hành/đồng bộ định kỳ nếu chưa chốt. Gửi số FX ra AI: tắt. |
| **VietnamBiz — tin** | Metadata/bài viết đọc được trên web. Yêu cầu dẫn đúng cơ quan báo chí phát hành khi trích dẫn không phải giấy phép crawl định kỳ. | Chưa xác nhận quyền lưu tiêu đề, excerpt hoặc bài. Với bài tổng hợp/đăng lại, chưa rõ VietnamBiz có quyền cấp phép toàn bộ nội dung. | Chưa xác nhận quyền hiển thị lại excerpt/toàn văn. Dẫn nguồn không thay cho giấy phép. | Chưa xác nhận quyền gửi excerpt/toàn văn cho mô hình AI; cần xác định thêm quyền của chủ bài gốc và điều kiện lưu/huấn luyện của nhà cung cấp AI. | Không đưa vào danh mục AI “đã sạch” cho tới khi có xác nhận bằng văn bản hoặc điều khoản cấp phép phù hợp. |

## Điều khoản pháp luật cần lưu ý khi Hiếu chốt

Luật sửa đổi Luật Sở hữu trí tuệ 131/2025/QH15 có hiệu lực 01/04/2026; Nghị định 134/2026/NĐ-CP có hiệu lực 09/04/2026. Nghị định bổ sung cơ chế có điều kiện cho việc dùng văn bản/dữ liệu được bảo hộ nhằm nghiên cứu khoa học, thử nghiệm hoặc huấn luyện AI phi thương mại: phải có quyền tiếp cận hợp pháp, không né biện pháp bảo vệ, không gây thiệt hại bất hợp lý, tôn trọng quyền bảo lưu và không tạo đầu ra thay thế thị trường của tác phẩm. Cơ chế này không phải giấy phép chung để crawl, giữ raw, phát hành lại hoặc gửi dữ liệu cho bất kỳ nhà cung cấp nào. Nhóm nên ghi rõ mục đích, người nhận dữ liệu, retention/training của provider và căn cứ áp dụng trước khi coi một tin là “được phép”.

## Cần hỏi chủ nguồn trước khi đưa vào corpus 60 tin

Xin trả lời bằng văn bản hoặc điều khoản/API license có hiệu lực cho các câu hỏi sau:

1. Có được thu thập tự động những trường nào, theo tần suất nào, qua RSS/API nào và có giới hạn request không?
2. Có được lưu raw, tiêu đề, ngày, URL, excerpt bao nhiêu ký tự, trong bao lâu; cần xóa/ẩn dữ liệu khi nào?
3. Có được hiển thị lại nội bộ và công khai không; attribution, link, số liệu/đồ thị nào bắt buộc?
4. Có được gửi dữ liệu sang AI phục vụ nghiên cứu/thử nghiệm không; provider có được lưu, dùng để huấn luyện, chuyển tiếp hoặc lưu ngoài lãnh thổ không?
5. Quyền có bao gồm bài viết bên thứ ba/đăng lại, ảnh, bảng và nội dung người dùng gửi không?

Trong hồ sơ mỗi nguồn cần có `permission_ref`, phiên bản URL điều khoản, ngày kiểm tra, người xác nhận, phạm vi trường/mục đích, nơi nhận, thời hạn lưu và ngày hết hiệu lực. Chỉ gán `ready_for_ai=true` sau khi các trường bắt buộc được chốt.

## Nguồn công khai đã đối chiếu

- [ICO Public Market Information](https://ico.org/resources/public-market-information/) — công bố hằng ngày trước 10:00 GMT; Excel theo yêu cầu miễn phí cho thành viên, tổ chức liên chính phủ và nhà nghiên cứu học thuật; trang ghi © ICO.
- [Điều khoản sử dụng Giacaphe](https://giacaphe.com/gioi-thieu/dieu-khoan-su-dung/) — nội dung đang cập nhật; [RSS](https://feeds.feedburner.com/giacaphe) được liên kết trên site.
- [Trang giá Giacaphe](https://giacaphe.com/gia-ca-phe-noi-dia/) — ngày giá và tuyên bố dữ liệu tham khảo.
- [Tỷ giá Vietcombank](https://www.vietcombank.com.vn/vi-VN/KHCN/Cong-cu-Tien-ich/Ty-gia) — timestamp, tải Excel, liên kết XML và ghi chú “chỉ mang tính chất tham khảo”.
- [VietnamBiz](https://vietnambiz.vn/) — trang chủ và thông tin bản quyền/trách nhiệm nguồn đã đối chiếu; cần làm rõ quyền với nguồn bài gốc khi đăng lại.
- [Luật 131/2025/QH15](https://vanban.chinhphu.vn/?classid=1&docid=216511&org=&pageid=27160) · [Nghị định 134/2026/NĐ-CP](https://vanban.chinhphu.vn/?docid=217833&pageid=27160&typegroupid=4).
