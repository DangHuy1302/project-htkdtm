-- CF-005: Chọn 20 quan sát hiện hành mới nhất cho đối chiếu thủ công.
-- Tệp bảng đối chiếu lưu tại nhom08-65httt/docs/testing/doi-chieu-20-mau-gia-fx.xlsx:
-- hiện gồm 17 dòng ICO từ PDF và 3 dòng VCB từ biên bản nội bộ cũ (chưa đủ minh chứng raw trực tiếp), 0 dòng Giacaphe.
-- Chỉ đọc. Trả nguồn, ngày/giờ hiệu lực, giá, đơn vị, raw_document hash/byte-count.
-- Nếu nguồn chưa được nạp thì số trả về có thể dưới 20; không bù bằng dữ liệu giả.

WITH candidates AS (
    SELECT s.code AS source,
           'price'::text AS data_type,
           series.code AS item_code,
           series.name AS item_name,
           (o.effective_date::timestamp AT TIME ZONE 'Asia/Ho_Chi_Minh') AS effective_at,
           o.value AS value,
           series.currency AS currency_code,
           series.unit AS unit,
           o.id AS observation_id,
           r.id AS run_id,
           r.source_url AS source_url,
           d.id AS raw_document_id,
           d.content_hash AS raw_sha256,
           octet_length(d.payload) AS raw_bytes
    FROM dw_price_observation AS o
    JOIN dw_price_series AS series ON series.id = o.series_id
    JOIN market_source AS s ON s.id = series.source_id
    JOIN raw_collection_run AS r ON r.id = o.run_id
    LEFT JOIN raw_document AS d ON d.id = r.raw_document_id
    WHERE s.code IN ('ico', 'giacaphe')
      AND o.is_current = TRUE
      AND o.value > 0

    UNION ALL

    SELECT s.code AS source,
           'fx'::text AS data_type,
           fx.currency_code || ':' || fx.rate_type AS item_code,
           fx.currency_name || ' — ' || fx.rate_type AS item_name,
           fx.effective_at AS effective_at,
           fx.value AS value,
           fx.currency_code AS currency_code,
           'VND/' || fx.currency_code AS unit,
           fx.id AS observation_id,
           r.id AS run_id,
           r.source_url AS source_url,
           d.id AS raw_document_id,
           d.content_hash AS raw_sha256,
           octet_length(d.payload) AS raw_bytes
    FROM dw_fx_observation AS fx
    JOIN market_source AS s ON s.id = fx.source_id
    JOIN raw_collection_run AS r ON r.id = fx.run_id
    LEFT JOIN raw_document AS d ON d.id = r.raw_document_id
    WHERE s.code = 'vietcombank'
      AND fx.currency_code = 'USD'
      AND fx.is_current = TRUE
      AND fx.value > 0
), ranked AS (
    SELECT ROW_NUMBER() OVER (
               ORDER BY effective_at DESC, source, data_type, item_code, observation_id DESC
           ) AS sample_rank,
           COUNT(*) OVER () AS eligible_count,
           candidates.*
    FROM candidates
)
SELECT sample_rank,
       eligible_count,
       source,
       data_type,
       item_code,
       item_name,
       effective_at,
       value,
       currency_code,
       unit,
       observation_id,
       run_id,
       source_url,
       raw_document_id,
       raw_sha256,
       raw_bytes
FROM ranked
WHERE sample_rank <= 20
ORDER BY sample_rank;
