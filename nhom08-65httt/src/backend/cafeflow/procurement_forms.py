from decimal import Decimal

from django import forms
from django.db.models import Exists, OuterRef
from django.utils import timezone
from django.utils.dateparse import parse_datetime

from cafeflow.procurement_inputs import SelectionMode
from market.models import CollectionRun, ExchangeRateObservation, PriceObservation, PriceSeries


class PriceSeriesChoice(forms.ModelChoiceField):
    def label_from_instance(self, series):
        return f"{series.name} · {series.source.name}"


def observation_id(label, help_text):
    return forms.IntegerField(
        label=label, help_text=help_text, required=False, min_value=1, max_value=2**63 - 1,
    )


class ProcurementForm(forms.Form):
    selection_mode = forms.ChoiceField(
        label="Chế độ",
        choices=[
            ("", "Chọn chế độ"),
            (SelectionMode.CURRENT_PLANNING, "Lập kế hoạch hiện tại"),
            (SelectionMode.HISTORICAL_REFERENCE, "Tham chiếu lịch sử"),
        ],
        help_text="Chế độ hiện tại cho phép dùng FX có hiệu lực sau ngày giá gốc, tới thời điểm tính.",
    )
    price_series_id = PriceSeriesChoice(label="Chuỗi giá ICO", queryset=PriceSeries.objects.none(),
                                       empty_label="Chọn chuỗi giá")
    price_observation_id = observation_id(
        "ID quan sát giá", "Để trống để chọn giá hợp lệ gần nhất trong chuỗi theo mốc tham chiếu.",
    )
    fx_rate_type = forms.ChoiceField(
        label="Loại tỷ giá USD Vietcombank", required=False,
        choices=[("", "Chọn loại tỷ giá"), *ExchangeRateObservation.RateType.choices],
        help_text="Chọn loại để tự tìm tỷ giá, hoặc chỉ định một ID FX.",
    )
    fx_observation_id = observation_id(
        "ID quan sát tỷ giá", "Nếu nhập cả loại và ID, hai lựa chọn phải khớp.",
    )
    quantity_kg = forms.DecimalField(label="Khối lượng (kg)", min_value=Decimal("0.0001"),
                                     max_digits=14, decimal_places=4)
    budget_vnd = forms.DecimalField(label="Ngân sách (VND)", min_value=Decimal("1"),
                                     max_digits=18, decimal_places=0)
    reference_at = forms.CharField(
        label="Thời điểm tham chiếu lịch sử", required=False, max_length=40,
        help_text="Chỉ dùng cho chế độ lịch sử. Nhập ISO 8601 có múi giờ, ví dụ 2026-11-26T16:00:00+07:00.",
    )

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        prices = PriceObservation.objects.filter(
            series_id=OuterRef("pk"), is_current=True, value__gt=0, value__lt=Decimal("10000000000"),
            run__status=CollectionRun.Status.SUCCEEDED, run__source__code="ico",
        )
        self.fields["price_series_id"].queryset = PriceSeries.objects.filter(
            Exists(prices), source__code="ico", currency="USD", unit="usd_cent_per_lb",
            price_type=PriceSeries.PriceType.INDICATOR,
        ).select_related("source").order_by("name", "pk")
        for field_name in ("quantity_kg", "budget_vnd"):
            self.fields[field_name].widget.attrs["inputmode"] = "decimal" if field_name == "quantity_kg" else "numeric"

    def clean(self):
        values = super().clean()
        mode = values.get("selection_mode")
        if mode == SelectionMode.CURRENT_PLANNING:
            values["reference_at"] = timezone.now()
        elif mode == SelectionMode.HISTORICAL_REFERENCE and "reference_at" in values:
            try:
                reference = parse_datetime(values["reference_at"])
            except (ValueError, OverflowError):
                reference = None
            if reference is None or timezone.is_naive(reference):
                self.add_error("reference_at", "Nhập thời điểm ISO 8601 kèm múi giờ.")
            elif reference > timezone.now():
                self.add_error("reference_at", "Thời điểm tham chiếu lịch sử phải ở hiện tại hoặc quá khứ.")
            else:
                values["reference_at"] = reference
        return values
