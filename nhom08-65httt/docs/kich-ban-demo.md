# Kịch bản demo và kiểm chứng CafeFlow Market BI

Cập nhật 03/12/2026 theo `7db505f`, **283/283 test backend** trên PostgreSQL test riêng. Đây là bộ kịch bản kiểm chứng theo chức năng. R17 còn cần ba luồng đầu cuối có minh chứng đầy đủ. [Tiến độ](tien-do-trien-khai.md) · [Bảng nghiệm thu](theo-doi-nghiem-thu.md)

## Chọn môi trường

| Môi trường | Minh chứng và giới hạn |
| --- | --- |
| Dữ liệu thị trường đã lưu | Đã đối chiếu chỉ đọc ICO 205/200 và FX 52. Môi trường này chưa có bảng snapshot, giữ nguyên dữ liệu. |
| PostgreSQL test riêng | Đã chạy suite và kiểm thử quyền, lưu/đọc snapshot, cạnh tranh ghi cảnh báo và audit. Dùng fixture, Django tạo và dọn DB test. |
| Kiểm tra giao diện | CF-007D–H đã mở bảy trang Django render từ fixture trong Edge, 1440 và 390 px. Bao gồm danh sách, form, lịch sử, rỗng và lỗi. |
| Hồ sơ TH5 | Tin dùng 18 bài mẫu có banner và đã review desktop. n8n có hai execution CLI đã lưu với kết quả 200 và 409 khi khóa. Đây là bằng chứng lịch sử; lịch chạy vẫn chưa được nghiệm thu. |

## Luồng 1 — Thị trường

1. Mở `/`, `/market/`, `/market/exchange-rates/` trên môi trường đang dùng. Tổng quan có bộ lọc 30 ngày, 90 ngày và toàn bộ. Hiển thị riêng ngày hiệu lực, lần thu thập và độ mới.
2. Đối chiếu `GET /api/v1/prices/?source=ico&series=robustas&price_type=indicator` và `GET /api/v1/exchange-rates/?currency=USD`. Trong dữ liệu đã kiểm chứng, ICO ID 205 là **140,2700 US cents/lb**, ID 200 là **136,2900 US cents/lb**; biến động **+2,9202%**. FX bán USD ID 52 là **26.030 VND/USD**.
3. Trên môi trường khác, lấy ID/ngày hiệu lực thực tế trước khi trình bày. Dùng [SQL ICO](../src/database/doi-chieu-kpi-ico.sql), [SQL FX](../src/database/doi-chieu-ty-gia-vcb.sql) và [hồ sơ nguồn](kiem-chung-ico.md).

## Luồng 2 — Kế hoạch và snapshot

Chạy luồng ghi bên dưới trên PostgreSQL thử nghiệm đã migrate, có tài khoản và giá/FX được cấp. `/procurement/` là trang tính nhanh. Điểm vào lưu kế hoạch là `/procurement/plans/`.

1. Đăng nhập tại `/procurement/login/` bằng Analyst hoặc Admin. Tạo kế hoạch, chọn mã hàng hóa tương ứng chuỗi Robustas, nhập khối lượng và ngân sách.
2. Mở **Lập kịch bản** từ kế hoạch. Chọn **Lập kế hoạch hiện tại**, chuỗi giá, loại FX bán và ID nếu cần. Dùng 1.000 kg và 85.000.000 VND giả định. Trên cặp ICO 205/FX 52 đã đối chiếu chỉ đọc, kết quả là **80.495.801 VND**, chênh **−4.504.199 VND (−5,30%)**. Chế độ lịch sử từ chối FX hiệu lực sau mốc giá.
3. Bấm **Tính và lưu kịch bản**, đọc bản ghi, quay về lịch sử rồi sửa kế hoạch. Mở lại snapshot cũ để xác nhận bản giá/FX, ngân sách và kết quả giữ nguyên. Gửi lại POST hợp lệ tạo revision mới, còn refresh trang chi tiết chỉ đọc. Flow lưu/đọc và ca sai quyền, stale version đã qua test PostgreSQL; chưa lưu snapshot trên CSDL thị trường hiện có. [Hợp đồng API](hop-dong-api-thu-mua.md)

## Luồng 3 — Cảnh báo và audit

1. Chạy ca `alerts.test_pipeline` để tái hiện sáu loại cảnh báo với rule/priority fixture. Ba loại giá đã đối chiếu thêm chỉ đọc trên cặp ICO 200/205, với ngưỡng minh họa 140 US cents/lb và 2%. Cảnh báo ngân sách đọc snapshot test; chất lượng dữ liệu PRICE/FX/NEWS dùng fixture.
2. Trong test, hai transaction cùng tới INSERT phải trả một `created`, một `existing` và cùng ID. Kiểm tra đọc event qua `GET /api/v1/alerts/{id}/` và lịch sử qua `/actions/`. Dùng Admin phân công, người được giao xử lý theo `expected_version` và `request_id`.
3. Sau khi resolve, chạy lại cùng khóa để kiểm tra evidence, trạng thái, người phụ trách và audit giữ nguyên. Cùng khóa không mở lại resolved/dismissed. Chưa bật n8n tích hợp cảnh báo hoặc mở giao diện xử lý. [Điểm gọi nội bộ](tich-hop-luu-canh-bao.md) · [Hợp đồng API](hop-dong-api-canh-bao.md)

## Tin, AI, n8n và Superset

- **Tin** — Dùng `GET /api/v1/news/` và detail với session Admin/Analyst. Có thể trình bày bản fixture TH5 với banner dữ liệu mẫu, phân trang, trích đoạn và ca thiếu metadata. 18 bài mẫu không tính vào 60 tin sạch. Sidebar/quyền trang và quyền trích đoạn còn mở. [Hợp đồng Tin](hop-dong-api-tin-thi-truong.md)
- **AI** — Trình bày schema, validator và service mock. CF-009E–F chưa có model/migration, adapter PostgreSQL hay bằng chứng chạy đồng thời. Chưa có AI thật, bộ 40 tin đã chấm hoặc số đo chất lượng. [Đặc tả AI](dac-ta-ai-phan-tich-tin.md)
- **n8n** — Dùng lịch sử CLI ICO đã lưu nếu cần minh họa. Workflow có cấu hình 08:30 ICT nhưng không có bằng chứng chạy đa nguồn, bước cảnh báo hoặc đủ bảy ngày theo lịch. [Đặc tả n8n](dac-ta-tich-hop-n8n.md)
- **Superset** — Chỉ demo khi đã xác nhận môi trường, quyền role, dataset và chart. Sáu view đã thực thi trên DB test. Hai view mới cần kiểm lại. [Hướng dẫn bàn giao](../README.md#khởi-tạo-và-bàn-giao-apache-superset-bi)

## 1. Chuẩn bị web/db bằng Compose nếu cần

Thực hiện khi được phép trên môi trường demo riêng với PostgreSQL. Dùng worktree hoặc bản xuất Git sạch tại SHA kiểm chứng để tránh đưa tệp cục bộ vào build context. Chuẩn bị `.env` riêng theo [README nhóm](../README.md#chạy-luồng-ico-trên-windows), chọn cổng trống và tên project khác với môi trường đang bảo toàn. Cấu hình Compose cần cả biến metadata/secret Superset khi chỉ chạy web/db.

```powershell
Set-Location nhom08-65httt/src
docker compose -p cafeflow-demo config --quiet
docker compose -p cafeflow-demo up -d --build db web
docker compose -p cafeflow-demo exec -T web python manage.py migrate --check
docker compose -p cafeflow-demo exec -T web python manage.py check
docker compose -p cafeflow-demo exec -T web python manage.py init_groups
docker compose -p cafeflow-demo exec -T web python manage.py test --noinput
```

Lệnh khởi động web áp dụng migration vào DB của project đã chọn. Django suite dùng DB test riêng, không nạp dữ liệu demo. Chỉ seed fixture có nhãn hoặc thu thập nguồn có quyền trên môi trường demo đã được phép. Mở cổng `DJANGO_PORT` (mặc định 8000), xác nhận SHA, vai trò, ngày dữ liệu và số quan sát trước buổi demo. Tài liệu ghi kết quả đã có, chưa chạy lại Compose trong phiên cập nhật hồ sơ này.
