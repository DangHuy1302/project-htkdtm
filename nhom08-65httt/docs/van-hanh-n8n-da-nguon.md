# Vận hành n8n đa nguồn và cảnh báo (CF-003K)

## Luồng và điều kiện trước khi bật

| Nguồn | Workflow | Lịch trong bản xuất |
| --- | --- | --- |
| ICO | `ico-daily-collection.json` | 08:30 giờ Việt Nam, giữ lịch cũ. |
| VCB | `vcb-collection.json` | Manual Trigger. Chốt lịch VCB trước khi thêm Schedule Trigger. |
| Giá Giacaphe | `giacaphe-price-collection.json` | Manual Trigger. Lấy trang mới nhất có giá nội địa và kỳ hạn công bố lại; chạy vùng/archive là luồng riêng. |
| RSS Giacaphe | `giacaphe-news-daily-collection.json` | 08:45 giờ Việt Nam theo bản hiện có. Xác nhận lại giờ chạy và quyền nguồn trước khi bật. |
| Theo dõi độ mới RSS | `giacaphe-news-freshness-monitor.json` | 09:15 theo bản hiện có. Kiểm tra RSS riêng với lần thu giá Giacaphe. |

File export đều ở trạng thái inactive. Khi import hoặc cập nhật workflow, gán credential Header Auth **CafeFlow Internal Token** cho cả node collector và node `Evaluate Collection Alerts`. Tên header là `X-Internal-Token`. Giá trị lấy từ môi trường đang triển khai và chỉ lưu trong credential n8n.

## Bàn giao trước khi bật lịch thật

| Người | Phần đã có trên nhánh | Thông tin cần ghi lại |
| --- | --- | --- |
| Hiệp | ICO tháng lịch sử `045809c`/`fba2ee4`, VCB `8ac1505`, giá Giacaphe `4e28902`, RSS Giacaphe `a6b85df`. Có dữ liệu thật ICO/VCB và báo cáo staging RSS. | Cho từng nguồn, ghi URL và trường được phép thu/lưu/hiển thị, căn cứ hoặc xác nhận quyền, giờ công bố theo ICT và cách xử lý ngày nghỉ. Với giá Giacaphe, ghi phạm vi giá nội địa/kỳ hạn công bố lại và đính kèm run thật có kết quả kiểm tra chạy lặp. [R01–R03](theo-doi-nghiem-thu.md) · [Rà soát quyền nguồn tin](ra-soat-quyen-nguon-tin-ai.md) |
| Huy | CF-008D.2 `e50635b`, CF-008D.3 `d7ca47e`, CF-008E–F `7db505f`. | Chốt cùng Hiếu rule theo nguồn, loại dữ liệu, selector, ngưỡng và đơn vị, priority cơ sở, phiên bản policy. Nếu cần nâng priority theo độ nghiêm trọng, ghi thêm ngưỡng nâng mức để Hiếu đối chiếu khả năng cấu hình. [Hợp đồng pipeline](tich-hop-luu-canh-bao.md) |
| Hiếu | Endpoint và workflow CF-003K. | Sau khi có thông tin từng nguồn, đối chiếu hoặc tạo `AlertRule` trên đúng CSDL và cấu hình ID. Gắn credential, thêm Schedule Trigger cho VCB/giá Giacaphe theo lịch đã chốt, kiểm tra lần chạy đầu tiên và ghi đủ minh chứng R14. |

## Chạy trên staging

1. Từ `src/`, dùng `n8n/staging.env.example` làm mẫu tạo `n8n/.env.staging`. Chọn `STAGING_PROJECT` riêng và hai cổng loopback chưa dùng. Đặt token và khóa mã hóa riêng cho staging.
2. Chạy `docker compose --env-file n8n/.env.staging -f compose.n8n-staging.yaml up -d --build`. Mở n8n ở cổng staging đã chọn, import năm file JSON và gắn Header Auth cho các node HTTP. Giữ workflow inactive trong lúc chạy thử thủ công.
3. Dùng API giả lập hoặc fixture để thử luồng thu thành công, khóa bận, lỗi API và timeout. Khi đã có dữ liệu được phép dùng, kiểm một lượt với collector tương ứng và đối chiếu `CollectionRun`. Policy staging có thể dùng rule thử nghiệm với ID của CSDL staging. Bỏ trống policy nếu chỉ kiểm thu thập để nhận `skipped`.

## Endpoint nội bộ và cách xử lý lỗi

- `POST /api/v1/internal/collectors/vcb/` và `POST /api/v1/internal/collectors/giacaphe/` nhận `{}`. Backend chọn URL cấu hình của VCB và trang hiện hành Giacaphe. Luồng ICO và RSS tiếp tục dùng endpoint đã có.
- Collector trả `run_id`, trạng thái, HTTP của nguồn, các số đếm, thời gian và metadata raw phù hợp. Các khóa PostgreSQL là ICO `813001`, VCB `813002`, giá Giacaphe `813003`, RSS `813004`. Lỗi xác thực là `403` hoặc `503` nếu thiếu cấu hình, dữ liệu không hợp lệ là `400`, khóa bận là `409` và lỗi collector là `502`.
- Sau khi collector trả `200` và `status=succeeded`, workflow gọi `POST /api/v1/internal/collection-runs/{id}/alerts/` với `{}`. Endpoint chỉ nhận run đã hoàn thành thành công. Rule được đánh giá theo `finished_at` của run để việc gửi lại tham chiếu cùng mốc thời gian. Dùng endpoint này nếu cần thử lại bước cảnh báo; pipeline sẵn có chống trùng theo rule/evidence.
- Bước cảnh báo trả `200` gồm `run_id`, `stream`, `status=evaluated` hoặc `skipped` và kết quả mỗi rule. Trạng thái rule `not_met`, `unavailable` hoặc `skipped` vẫn được ghi để phân biệt với `created` và `existing`. Rule lỗi làm bước trả `502`. Cấu hình không hợp lệ hoặc lỗi database ở bước cảnh báo trả `503`. Run không có trả `404`, run chưa thành công hoặc không thuộc nguồn hỗ trợ trả `409`.
- Giữ retry GET có giới hạn ở collector. Node n8n dừng khi `POST` timeout hoặc mất phản hồi. Khi xảy ra trường hợp này, đối chiếu `CollectionRun` trước khi chạy lại vì backend có thể đã ghi dữ liệu. ICO dùng cùng chính sách để tránh tạo thêm run sau mất phản hồi. Các node log mã lỗi từ API; thông báo exception gốc nằm ở kênh vận hành.

## Cấu hình policy theo môi trường

Đặt `N8N_ALERT_CONFIG` trong Compose mặc định hoặc `STAGING_N8N_ALERT_CONFIG` trong staging env. Bỏ trống hoặc dùng `{}` để trả `skipped` ở bước cảnh báo mà vẫn thu dữ liệu. Các stream là `ico`, `vcb`, `giacaphe-price`, `giacaphe-news`. Mỗi stream nhận tối đa 25 ID rule khác nhau. Backend kiểm tra rule giá theo nguồn của chuỗi giá và rule chất lượng theo nguồn/loại dữ liệu.

Ví dụ minh họa, thay ID và priority bằng giá trị đã được nhóm xác nhận:

```json
{
  "policy_version": "validated-policy-v1",
  "priority_by_type": {"data_quality_stale": "medium"},
  "rule_ids_by_stream": {"vcb": [12]}
}
```

Tầng cấu hình này ánh xạ **priority cơ sở** theo loại rule. Khi cần escalation theo ngưỡng priority, phối hợp Huy mở rộng cấu hình có version. Cảnh báo ngân sách cần snapshot thu mua nên không nằm trong luồng sau collector.

## Kết quả kiểm chứng CF-003K

n8n 1.106.3 chạy thủ công trong Docker cô lập, dùng HTTP giả lập có kiểm tra Header Auth và body JSON. Các ca sau đều đạt:

| Ca kiểm thử | Kết quả quan sát |
| --- | --- |
| ICO, VCB, giá Giacaphe | Mỗi lần gọi đúng collector, sau đó gọi API cảnh báo theo run ID trả về. Cả ba nhận kết quả đánh giá giả lập có event ID. |
| RSS Giacaphe | Gọi đúng API cảnh báo. Trạng thái `skipped` cho phép workflow kết thúc thành công khi chưa bật rule. |
| Độ mới RSS | Dữ liệu mới đi nhánh thành công. Dữ liệu quá hạn làm workflow báo lỗi. |
| Collector bận hoặc lỗi | VCB HTTP 409, giá Giacaphe HTTP 502. Mỗi ca chỉ gửi một request và dừng trước bước cảnh báo. |
| Phản hồi cảnh báo lỗi | RSS HTTP 503 và ICO HTTP 200 với `status=failed` cùng đi nhánh lỗi, không đến node `Log Success`. |
| Timeout | Bản sao thử nghiệm của VCB giảm timeout xuống 650 ms để tái hiện nhanh. n8n dừng sau đúng một request. File xuất vẫn giữ timeout 60 giây. |

Bộ test backend ở mốc `0dcbe23` đã đạt 400/400 trên PostgreSQL cô lập, gồm ca lưu và dùng lại event theo cùng rule/run. Kiểm thử n8n lần này xác nhận đường đi của workflow với phản hồi giả lập. Minh chứng R14 cần các lần chạy theo lịch trên nguồn thật đã chốt.

## Thu minh chứng R14

1. Sau khi chốt nguồn và policy, bật workflow đã duyệt trên môi trường chạy liên tục, dùng `Asia/Ho_Chi_Minh`. Giữ volume `n8n-data` và retention hiện có 336 giờ.
2. Ghi ít nhất 7 ngày lịch liên tiếp. Mỗi execution lưu ID, timestamp, mô thức chạy tự động, nguồn, run ID, trạng thái ETL và kết quả rule/event ID. Đối chiếu run qua API CF-003J. Ghi cả lỗi và kỳ nguồn không công bố. Ghi rõ lần nào cảnh báo trả `skipped` để tách khỏi lần đã đánh giá rule. Dùng manual/CLI làm minh chứng kiểm thử, và dùng execution theo lịch để nghiệm thu R14.
3. Khi cập nhật nhánh, kiểm thử bằng `python manage.py test market.tests.test_collection_workflow`. Báo cáo [staging trước CF-003K](testing/N8N-INTEGRATION-REPORT.md) ghi nhận các lần manual trước thay đổi này. Bản ghi đó không thay thế minh chứng lịch hoặc runtime các node mới.

Mẫu ghi một dòng cho mỗi lần chạy theo lịch:

| Ngày giờ ICT | Workflow / execution ID | Nguồn / run ID | Trạng thái ETL | Rule / event ID hoặc lý do bỏ qua |
| --- | --- | --- | --- | --- |
| YYYY-MM-DD HH:mm | Tên workflow / ID | Mã nguồn / ID | Thành công, lỗi hoặc kỳ không công bố | ID và trạng thái |
