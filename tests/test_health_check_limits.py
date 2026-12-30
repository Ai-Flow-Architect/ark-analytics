"""点検の上限時間が、実行間隔より1日以上長いことを確かめる（2026-12-30）。

2026-12-14 の誤報の再発防止: 上限が間隔ちょうどだと、GitHub 側の数時間の遅れで鳴る。
"""
import os
import re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
YML = os.path.join(ROOT, ".github", "workflows", "health_check.yml")
INTERVAL_HOURS = {
    "daily_refresh.yml": 24,
    "weekly_report.yml": 7 * 24,
    "monthly_report.yml": 31 * 24,
}


def test_limits_have_one_day_margin():
    with open(YML, encoding="utf-8") as f:
        limits = dict(re.findall(r"(\w+\.yml)\)\s+LIMIT=(\d+)", f.read()))
    assert set(limits) == set(INTERVAL_HOURS)
    for wf, interval in INTERVAL_HOURS.items():
        assert int(limits[wf]) >= interval + 24, f"{wf}: 余裕が1日未満"
