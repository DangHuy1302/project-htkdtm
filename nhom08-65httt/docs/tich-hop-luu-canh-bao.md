# Tích hợp lưu sự kiện cảnh báo (CF-003H)

Tài liệu dành cho Huy khi nối service đánh giá (CF-008D.3 / CF-008E), và cho Hiệp/Trang khi đọc dữ liệu BI.

## Điểm tích hợp backend

```python
from alerts.ingestion import record_alert_event

event, created = record_alert_event(
    rule=stored_rule,
    evidence=normalized_evidence,
    priority=priority_result.priority,
    dedup_key=dedup_key,
    scenario=saved_snapshot,  # None cho cảnh báo ngoài thu mua
)
```

- `AlertRule` lưu mỗi phiên bản tại một dòng riêng, duy nhất theo `(code, rule_version)`. Dùng mã quy tắc `code` cho `AlertContext.rule_id`. `AlertContext.rule_version` phải khớp chuỗi `rule_version` của dòng quy tắc. Khi thay ngưỡng, cấu hình hoặc ý nghĩa của quy tắc, tạo phiên bản mới. `configuration` là JSON do service của Huy diễn giải; pipeline dùng `enabled` để chọn quy tắc trước khi đánh giá.
- Truyền đối tượng `NormalizedAlertEvidence` do `normalize_alert_evidence()` trả về. Service lưu yêu cầu schema `1.0`, kết quả `met`, `is_actionable=true`, reason code và mức ưu tiên tường minh `low`, `medium` hoặc `high`. Nếu kết quả là `met` mà priority bị thiếu, service báo `AlertIngestionError`; pipeline cần ghi nhận lỗi để xử lý.
- `dedup_key` là khóa SHA-256 dạng 64 ký tự hex thường do service CF-008D.3 của Huy cung cấp. DB đặt unique toàn bảng. Lần chạy lặp trả `(event, False)`, giữ nguyên evidence, priority, trạng thái, người phụ trách và lịch sử đã có. Nếu cùng khóa đến từ rule/version hoặc snapshot khác, service báo lỗi. Hợp đồng khóa của Huy cần chứa `rule_id` và `rule_version`; thời điểm đánh giá không tham gia khóa.
- Với cảnh báo ngân sách, truyền đúng bản ghi `ScenarioSnapshot`. Gán `AlertContext.plan_id = snapshot.plan_id`, `AlertContext.scenario_id = snapshot.pk` và `AlertContext.scenario_revision = snapshot.revision`. `scenario_id` trong evidence là cùng định danh bất biến mà API thu mua gọi là `snapshot_id`. Khóa chống trùng dùng cặp `plan_id` và `snapshot_id`.
- Trace giữ mã nguồn, ID quan sát/run/raw, hash và revision khi có. Giá trị `source_url` trong evidence lưu là `null` để tránh lưu URL collector chứa thông tin xác thực. Các số Decimal tiếp tục ở dạng chuỗi theo schema của Huy.

## Dữ liệu lưu

- `alerts_alertrule` là danh mục phiên bản quy tắc.
- `alerts_alertevent` có một dòng cho mỗi `dedup_key`. Sự kiện bắt đầu với `status=open`, `version=1`. PostgreSQL chặn sửa bằng chứng, khóa, rule, priority, snapshot và chặn xóa sự kiện.
- `alerts_alertassignment` lưu tối đa một người phụ trách hiện tại cho mỗi sự kiện. `alerts_alertactionlog` lưu các thao tác giao việc và đổi trạng thái từ CF-003I. PostgreSQL chặn sửa/xóa từng bản ghi lịch sử.
- Đối với view BI tương lai, grain là một dòng trên `alerts_alertevent.id`. Lấy trạng thái hiện hành từ event và tổng hợp log trước khi nối nếu cần số lần xử lý. Quyền đọc BI cho view tương lai vẫn cần phối hợp Hiệp/Trang.

Mốc này cung cấp điểm lưu dữ liệu. Tác vụ tự đánh giá và gọi service thuộc CF-008E. Chạy `python manage.py test alerts.test_ingestion` trên PostgreSQL để kiểm tra riêng CF-003H.
