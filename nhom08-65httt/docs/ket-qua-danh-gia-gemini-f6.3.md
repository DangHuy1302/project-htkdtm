# Kết quả Đánh giá Gemini Thực tế — Phase F6.3 (17/12/2026)

## 1. Cấu hình & Căn cứ Free Tier

- **Model đã chọn:** `gemini-3.5-flash-lite` (xác minh khả dụng qua `GET /v1beta/models` → `HTTP 200`, `73` model; `in=1,048,576`, `out=65,536`).
- **Ngân sách:** `0 USD` (Free Tier theo bảng giá Gemini Developer API; không bật billing, không mua credits).
- **Cấu hình khóa (`temperature=0.0`, `schema_version=1.0.0`, `prompt_version=news_event_prompt.v1`):**
  - `development` `settings_hash`: `f6b93c4354e842d26d76f598b103b37963ffb32cfd5689b4d1f5e164fb048181`
  - `holdout` `settings_hash`: `c03674c7fe2378ad114002599e2d199409913dd1844ac8eeda14e2b855341d5c`
- **Phương pháp nhãn:** `AI_ASSISTED_PROVISIONAL` (`CafeFlow_AI_Nhan_tham_chieu_da_chap_thuan.xlsx`, đã được Huy chấp thuận; không phải independent human gold; chưa có phiếu Minh độc lập nên không tính Cohen's kappa).

## 2. Kết quả Tổng hợp Development (20) & Holdout (40)

| Chỉ số | Development (`20`) | Holdout (`40`) |
| --- | ---: | ---: |
| Số mẫu đủ quyền gửi Gemini | `20` | `39` (`HO-017` `BLOCKED_RIGHTS`) |
| Số request HTTP `200` | `20 / 20` | `39 / 39` |
| Đạt schema & evidence validation | `17 / 20` | `36 / 39` |
| Lỗi validation / JSON | `3` (`DEV-009`, `DEV-013`, `DEV-016`) | `3` (`HO-024`, `HO-026`, `HO-028`) |
| Mẫu số nhị phân (`TRUE` + `FALSE`) | `11` (`10 TRUE`, `1 FALSE`) | `11` (`8 TRUE`, `3 FALSE`) |
| Confusion Matrix (`TP / FP / TN / FN`) | `7 / 0 / 1 / 3` | `8 / 0 / 3 / 0` |
| `Accuracy` (trên ca xác định) | `0.7273` (`72.73%`) | `1.0000` (`100.00%`) |
| `Precision` / `Recall` / `F1` | `1.0000` / `0.7000` / `0.8235` | `1.0000` / `1.0000` / `1.0000` |
| `Topics` khớp chính xác (`TRUE` đúng) | `1 / 10` | `1 / 8` |
| `Evidence` hợp lệ trên `relevant=True` | `5 / 5` | `6 / 6` |
| Mẫu `UNCERTAIN` (giữ nguyên, không ép `FALSE`) | `9` (dự đoán: `8 False`, `1 None`) | `28` (dự đoán: `27 False`, `1 True`) |
| Token (`prompt + output = total`) | `29,033 + 4,349 = 33,382` | `59,268 + 7,944 = 67,212` |
| Latency trung bình (`min`–`max`) | `3,569.3 ms` (`1,481`–`18,898`) | `2,621.4 ms` (`1,131`–`15,587`) |

## 3. Rủi ro & Giới hạn ghi nhận

- Các ca `UNCERTAIN` (`37/59`) không bị xóa hay ép thành `FALSE`; phần lớn dự đoán của model trên nhóm ENSO tổng quát là `False` (`35/37`), phù hợp nguyên tắc thận trọng nhưng cần lưu ý tương quan nội dung giữa các bản tin ENSO 2023–25 ở cả hai split.
- Bộ kết quả chi tiết từng mẫu (kèm response thô) được lưu ngoài Git tại `CafeFlow_Data/Verified_Data/ai_eval_v2/runs/`.
