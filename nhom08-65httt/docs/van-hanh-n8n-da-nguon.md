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

Để nghiệm thu, trước khi bật thật cần:

- **Hiệp và Huy:** xác nhận nguồn nào được thu tự động, lưu và hiển thị; chốt giờ công bố, lịch chạy và cách ghi nhận ngày nghỉ. Đối chiếu VCB/giá Giacaphe chạy thật, ca dữ liệu lỗi/chạy lặp và phạm vi trang vùng nếu cần.
- **Huy và Hiếu:** chốt rule ID trên đúng database triển khai và policy priority có version. Tạo record `AlertRule` với cấu hình và ngưỡng đã duyệt. Bước này không lấy fixture làm policy vận hành.
- **Hiếu:** chạy kiểm thử tích hợp trên Compose staging riêng, xác nhận credential trên từng node và lưu execution thực cho nhánh thành công, khóa bận, timeout và lỗi. Sau khi được phép bật lịch thật, ghi nhận ít nhất 7 ngày theo hướng dẫn bên dưới.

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

## Thu minh chứng R14

1. Sau khi chốt nguồn và policy, bật workflow đã duyệt trên môi trường chạy liên tục, dùng `Asia/Ho_Chi_Minh`. Giữ volume `n8n-data` và retention hiện có 336 giờ.
2. Ghi ít nhất 7 ngày lịch liên tiếp. Mỗi execution lưu ID, timestamp, mô thức chạy tự động, nguồn, run ID, trạng thái ETL và kết quả rule/event ID. Đối chiếu run qua API CF-003J. Ghi cả lỗi và kỳ nguồn không công bố. Manual/CLI dùng để chứng minh ca kiểm thử.
3. Khi cập nhật nhánh, kiểm thử bằng `python manage.py test market.tests.test_collection_workflow`. Báo cáo [staging trước CF-003K](testing/N8N-INTEGRATION-REPORT.md) ghi nhận các lần manual trước thay đổi này. Bản ghi đó không thay thế minh chứng lịch hoặc runtime các node mới.
