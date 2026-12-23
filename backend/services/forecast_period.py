"""Self-updating forecast period for the yearly prediction workflows.

Every workflow run gets {{forecast_th}}, {{forecast_tl}}, {{forecast_vi}},
{{forecast_id}}, {{forecast_en}} and {{current_year}}:

  1 Dec - 30 Apr  the whole year (in December that is already next year)
  1 May - 30 Nov  the second half of the current year
"""
from datetime import date, datetime
from zoneinfo import ZoneInfo

FULL_YEAR = {
    "th": "ปี {y}",
    "tl": "taong {y}",
    "vi": "năm {y}",
    "id": "tahun {y}",
    "en": "{y}",
}
SECOND_HALF = {
    "th": "ครึ่งปีหลังของปี {y}",
    "tl": "ikalawang hati ng taong {y}",
    "vi": "nửa cuối năm {y}",
    "id": "paruh kedua tahun {y}",
    "en": "the second half of {y}",
}


def forecast_variables(today: date | None = None) -> dict:
    today = today or datetime.now(ZoneInfo("Asia/Bangkok")).date()
    year = today.year + 1 if today.month == 12 else today.year
    phrases = SECOND_HALF if 5 <= today.month <= 11 else FULL_YEAR
    result = {f"forecast_{lang}": text.format(y=year) for lang, text in phrases.items()}
    result["current_year"] = str(today.year)
    return result
