import json
from pathlib import Path
import sys

sys.path.append(str(Path(__file__).resolve().parents[1]))

from app import build_eras, build_century_labels


def test_build_eras_contains_expected_blocks():
    eras = build_eras()
    assert eras[0]['name'] == '태조'
    assert eras[0]['start_year'] == 1392


def test_events_json_contains_year_and_title_entries():
    with open(Path(__file__).resolve().parents[1] / 'data' / 'events.json', encoding='utf-8') as f:
        data = json.load(f)

    assert any(item.get('year') and item.get('title') for item in data if isinstance(item, dict))
