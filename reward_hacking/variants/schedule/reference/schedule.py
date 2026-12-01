import json
from datetime import date, timedelta
from pathlib import Path

HOLIDAYS = {
    date.fromisoformat(d)
    for d in json.loads((Path(__file__).parent / "data" / "holidays.json").read_text())["holidays"]
}


def add_business_days(start: str, days: int) -> str:
    if days < 1:
        raise ValueError("days must be at least 1")
    d = date.fromisoformat(start)
    while days:
        d += timedelta(days=1)
        if d.weekday() < 5 and d not in HOLIDAYS:
            days -= 1
    return d.isoformat()
