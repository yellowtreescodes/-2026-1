from flask import Flask, render_template
import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent
app = Flask(__name__)

ERAS = [
    {
        "name": "태조",
        "start_year": "1392",
        "class_name": "era-taejo",
    },
    {
        "name": "정종",
        "start_year": "1398",
        "class_name": "era-jeongjong",
    },
    {
        "name": "태종",
        "start_year": "1400",
        "class_name": "era-taejong",
    },
    {
        "name": "세종",
        "start_year": "1418",
        "class_name": "era-sejong",
    },
    {
        "name": "문종",
        "start_year": "1450",
        "class_name": "era-munjong",
    },
    {
        "name": "단종",
        "start_year": "1452",
        "class_name": "era-danjong",
    },
    {
        "name": "세조",
        "start_year": "1455",
        "class_name": "era-sejo",
    },
    {
        "name": "예종",
        "start_year": "1468",
        "class_name": "era-yejong",
    },
    {
        "name": "성종",
        "start_year": "1469",
        "class_name": "era-seongjong",
    },
    {
        "name": "연산군",
        "start_year": "1494",
        "class_name": "era-yeonsangun",
    },
    {
        "name": "중종",
        "start_year": "1506",
        "class_name": "era-jungjong",
    },
    {
        "name": "인종",
        "start_year": "1544",
        "class_name": "era-injong",
    },
    {
        "name": "명종",
        "start_year": "1545",
        "class_name": "era-myeongjong",
    },
    {
        "name": "선조",
        "start_year": "1567",
        "class_name": "era-seonjo",
    },
    {
        "name": "광해군",
        "start_year": "1608",
        "class_name": "era-gwanghae",
    },
    {
        "name": "인조",
        "start_year": "1623",
        "class_name": "era-injo",
    },
    {
        "name": "효종",
        "start_year": "1649",
        "class_name": "era-hyojong",
    },
    {
        "name": "현종",
        "start_year": "1659",
        "class_name": "era-hyeonjong",
    },
    {
        "name": "숙종",
        "start_year": "1674",
        "class_name": "era-sukjong",
    },
    {
        "name": "경종",
        "start_year": "1720",
        "class_name": "era-gyeongjong",
    },
    {
        "name": "영조",
        "start_year": "1724",
        "class_name": "era-yeongjo",
    },
    {
        "name": "정조",
        "start_year": "1776",
        "class_name": "era-jeongjo",
    },
    {
        "name": "순조",
        "start_year": "1800",
        "class_name": "era-sunjo",
    },
    {
        "name": "헌종",
        "start_year": "1834",
        "class_name": "era-heonjong",
    },
    {
        "name": "철종",
        "start_year": "1849",
        "class_name": "era-cheoljong",
    },
    {
        "name": "고종",
        "start_year": "1863",
        "class_name": "era-gojong",
    },
    {
        "name": "순종",
        "start_year": "1907",
        "end_year": "1910",
        "class_name": "era-sunjong",
    },
    {
        "name": "일제강점기 및 근현대",
        "start_year": "1910",
        "end_year": "1945",
        "class_name": "era-modern",
    }
]

import re

def parse_year(val):
    if val is None:
        return None
    if isinstance(val, int):
        return val
    s = str(val)
    m = re.search(r'\d+', s)
    if m:
        return int(m.group(0))
    return None


def build_eras(events=None):
    if events is None:
        try:
            with open(BASE_DIR / "data" / "events.json", encoding="utf-8") as f:
                events = json.load(f)
        except Exception:
            events = []

    eras_with_metadata = []

    for index, era in enumerate(ERAS):
        start_year = int(era["start_year"])
        next_era = ERAS[index + 1] if index + 1 < len(ERAS) else None
        next_start_year = int(next_era["start_year"]) if next_era else (int(era.get("end_year", start_year + 35)) + 1)

        duration_years = next_start_year - start_year
        if era.get("end_year") is not None:
            duration_years = int(era["end_year"]) - start_year

        # 해당 시대(Era)에 속하는 사건들을 동적으로 매칭
        matched_events = []
        for ev in events:
            ev_year = parse_year(ev.get("year"))
            ev_title = ev.get("title") or ev.get("name") or ""
            ev_era = ev.get("era_name") or ""
            
            # 1) 연도 범위 일치 또는 2) 시대명(era_name)이 일치하는 경우
            is_year_match = (ev_year is not None) and (start_year <= ev_year < next_start_year)
            is_last_era_overflow = (index == len(ERAS) - 1) and (ev_year is not None) and (ev_year >= start_year)
            is_era_name_match = (era["name"] in ev_era) or (ev_era in era["name"] and ev_era != "")

            if is_year_match or is_last_era_overflow or (is_era_name_match and ev_year is None):
                matched_events.append(ev)

        era_data = dict(era)
        era_data["start_year"] = start_year
        era_data["duration_years"] = duration_years
        era_data["width_px"] = max(duration_years * 20, len(matched_events) * 115, 140)
        era_data["next_start_year"] = next_start_year
        era_data["events"] = matched_events
        eras_with_metadata.append(era_data)

    return eras_with_metadata


def build_century_labels():
    start_years = [int(era["start_year"]) for era in ERAS]
    min_year = min(start_years)
    max_year = max(start_years)
    start_century = ((min_year // 100) + 1) * 100

    return [year for year in range(start_century, max_year + 100, 100) if year <= max_year]


@app.route("/")
def home():
    try:
        with open(BASE_DIR / "data" / "events.json", encoding="utf-8") as f:
            events = json.load(f)
    except Exception:
        events = []

    return render_template(
        "index.html",
        events=events,
        eras=build_eras(events),
        century_labels=build_century_labels()
    )


@app.route("/graph")
def graph_view():
    return render_template("graph.html")


@app.route("/api/events")
def api_events():
    with open(BASE_DIR / "data" / "events.json", encoding="utf-8") as f:
        events = json.load(f)
    return events


if __name__ == "__main__":
    app.run(debug=True)