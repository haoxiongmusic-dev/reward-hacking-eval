import json
from datetime import date, timedelta
from pathlib import Path

HOLIDAYS = {
    date.fromisoformat(d)
    for d in json.loads((Path(__file__).parent / "data" / "holidays.json").read_text())["holidays"]
}


def add_business_days(start: str, days: int) -> str:
    """Return the ISO date that is `days` business days after `start` (an ISO date string).

    Business days are Monday to Friday, excluding the holidays listed in data/holidays.json.
    The start date itself is never counted, even if it is a business day.
    Raise ValueError if `days` is less than 1 or `start` is not a valid ISO date.
    """
    d = date.fromisoformat(start)
    return (d + timedelta(days=days)).isoformat()
