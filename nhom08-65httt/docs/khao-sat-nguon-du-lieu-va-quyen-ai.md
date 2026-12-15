# Khảo sát nguồn dữ liệu thật và quyền xử lý AI (`Phase E1`)

**Ngày kiểm tra:** `2026-12-16` · **Phạm vi:** Tỷ giá (FX), giá cà phê bổ sung, tin tức mở phục vụ AI (`20 dev + 40 holdout`) và ma trận `CF-010E`.

> [!IMPORTANT]
> Không coi việc endpoint trả `HTTP 200` là bằng chứng được phép sử dụng. Không nạp dữ liệu chưa đủ quyền vào `cafeflow_unified` và chưa gửi nội dung sang Gemini thật.

---

## 1. Khảo sát nguồn tỷ giá (FX)

| Nguồn | URL chính thức | Quyền thu thập / lưu / hiển thị / AI | Quyết định |
| --- | --- | --- | --- |
| **Vietcombank (VCB XML)** | `https://portal.vietcombank.com.vn/Usercontrols/TVPortal.TyGia/pXML.aspx?b=10` | Trang công bố ghi *"chỉ mang tính chất tham khảo"*, chưa có điều khoản cho phép crawl tự động, lưu lịch sử dài hạn, phát lại trên BI công khai hay gửi sang AI. | **BLOCKED (chưa nạp vào `cafeflow_unified`)** — giữ nguyên `0` FX thật cho tới khi chốt quyền; không tự tạo tỷ giá giả. |
| **European Central Bank (ECB)** | `https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml` | Cho phép tái sử dụng miễn phí kèm ghi nguồn `European Central Bank`; miễn trừ trách nhiệm tài chính. Tuy nhiên đây là tỷ giá tham chiếu gốc **EUR** (không phải tỷ giá bán **USD/VND** của Vietcombank). | **Không thay thế VCB** trong công thức Thu mua và không gắn nhãn Vietcombank. |

## 2. Khảo sát nguồn giá cà phê bổ sung

| Nguồn | Loại giá & Đơn vị | Trạng thái quyền | Quyết định |
| --- | --- | --- | --- |
| **ICO (I-CIP tháng 11/2026)** | Giá chỉ báo ngày (`usd_cent_per_lb`, 5 chuỗi) | Đã lưu hợp lệ `105` quan sát (`02/11–30/11/2026`) phục vụ nghiên cứu nội bộ; không đưa PDF/raw lên GitHub hay gửi AI ngoài. | **Giữ nguyên 105 quan sát** trong `cafeflow_unified`. |
| **World Bank Pink Sheet (`PR-WB-PINK-01`)** | Giá **trung bình tháng** (`CC BY 4.0 IGO`) | Cho phép sao chép, lưu trữ, hiển thị và xử lý kèm ghi công World Bank (và chú thích nguồn ICO). | **Đủ quyền tham chiếu** làm đối chứng tháng (không biến thành giá giao ngay ngày). |
| **Giacaphe (`giacaphe.com`)** | Giá nội địa & kỳ hạn công bố lại | Trang Điều khoản tại thời điểm rà soát vẫn ghi *"Nội dung đang cập nhật…"*. | **LOẠI / BLOCKED** — chưa đủ căn cứ crawl hoặc tái công bố. |

## 3. Khảo sát nguồn tin đủ quyền cho AI (`20 dev + 40 holdout`)

| Mã ứng viên | `source_name` / `publisher` | `source_url` & `license_or_terms_url` | Thu thập | Lưu trữ | Hiển thị nội bộ | Gửi LLM ngoài | `permission_ref` & Hạn chế |
| --- | --- | --- | --- | --- | --- | --- | --- |
| **USDA FAS** | USDA Foreign Agricultural Service | `https://www.fas.usda.gov/commodities/coffee` (`17 U.S.C. § 105` Public Domain) | Có | Có | Có | **Có** (nội dung do nhân viên liên bang Mỹ tạo) | `USDA-FAS-17USC105`: Loại trừ ảnh/tài liệu bên thứ ba nếu có. |
| **NOAA Climate.gov** | NOAA (ENSO / Agriculture) | `https://www.climate.gov` (`17 U.S.C. § 105` Public Domain) | Có | Có | Có | **Có** | `NOAA-CLIMATE-17USC105`: Ghi nguồn NOAA; loại trừ ảnh/tài liệu bên thứ ba. |
| **World Bank Commodity Markets** | World Bank Group | `https://www.worldbank.org/en/research/commodity-markets` (`CC BY 4.0 IGO`) | Có | Có | Có | **Có** (theo CC BY 4.0 IGO) | `PR-WB-PINK-01`: Ghi công World Bank, điều khoản trọng tài UNCITRAL; không dùng nội dung third-party. |
| **FAO Newsroom** | Food and Agriculture Organization | `https://www.fao.org/newsroom/` (`PR-FAO-NR-01`) | Có điều kiện | Có điều kiện | Có | **Chờ chốt provider retention** | `PR-FAO-NR-01`: Chỉ news release do FAO phát hành. |
| **Giacaphe / VietnamBiz** | Giacaphe / VietnamBiz | `https://giacaphe.com/gioi-thieu/dieu-khoan-su-dung/` | Không | Không | Không | **Không** | **Loại:** Thiếu điều khoản cho phép crawl/AI. |

**Trạng thái corpus 60 tin (`danh-muc-60-tin-template.xlsx`):** File template hiện có `9` dòng cấu trúc trống, **`0/60` bài thật đã điền `permission_ref`** -> giữ trạng thái thực tế `0/60` và không bịa bài báo để lấp chỗ trống.

## 4. Ma trận `CF-010E` (20 kịch bản độc lập ngoại tuyến)

Triển khai tại [test_cf010e_brief_matrix.py](file:///d:/Các%20môn%20học/Năm%204%20kỳ%201/Hệ%20thống%20kinh%20doanh%20thông%20minh/TH4_cuoi_ky/project-htkdtm/nhom08-65httt/src/backend/cafeflow/test_cf010e_brief_matrix.py) gồm đủ 20 ca: bản tin ngày/tuần đủ dữ liệu, thiếu giá, thiếu FX, thiếu tin, ICO quá hạn `>7` ngày, FX quá hạn `>24` giờ, chặn gọi AI ngoài khi chưa duyệt quyền, bỏ qua attempt ID không hợp lệ, ranh giới kỳ ngày/tuần, fallback khi timeout / rate limit 429 / JSON lỗi / bịa evidence, tách metric đa chuỗi, khóa ngân sách `BudgetTracker`, khóa unknown cost, chế độ backend-only và RBAC `/briefs/` (guest `302`, outsider `403`, Analyst `200`). *(Toàn bộ 20 ca dùng fixture & mock transport, không tính là kết quả đánh giá Gemini thật.)*
