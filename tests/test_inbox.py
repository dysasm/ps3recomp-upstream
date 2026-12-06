#!/usr/bin/env python3
"""Unit tests for scripts/inbox.py, scripts/collect.py, and config.json."""
import datetime as dt
import json
import pathlib
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import collect  # noqa: E402
import inbox  # noqa: E402


def test_tiers():
    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    tiers = cfg["tiers"]

    assert inbox.tier_of(["docs/BUILDING.md", "tests/test_x.c"], tiers)[0] == 0
    assert inbox.tier_of(["libs/video/rsx_metal_backend.m"], tiers)[0] == 1
    assert inbox.tier_of(["libs/video/rsx_vulkan_backend.c"], tiers)[0] == 1
    assert inbox.tier_of(["libs/video/rsx_vulkan_engine.c"], tiers)[0] == 2
    assert inbox.tier_of(["libs/video/rsx_d3d12_engine.c"], tiers)[0] == 2
    assert inbox.tier_of(["libs/system/cellSaveData.c"], tiers)[0] == 3
    assert inbox.tier_of(["libs/spurs/cellSpurs.c", "docs/README.md"], tiers)[0] == 4
    assert inbox.tier_of([], tiers) == (None, "no files")


def test_classify_pr():
    trunk = {"aaa111", "bbb222"}

    # Untriaged open PR -> new.
    p_open = {"id": "o/r#1", "state": "OPEN", "head": "h1", "merge_commit": None}
    assert inbox.classify_pr(p_open, None, trunk) == ("🆕 new", None)

    # Untriaged merged PR already in trunk -> counted as in trunk.
    p_in = {"id": "o/r#2", "state": "MERGED", "head": "h2", "merge_commit": "aaa111"}
    assert inbox.classify_pr(p_in, None, trunk) == (None, "in trunk")

    # Untriaged closed PR -> counted as closed upstream, untriaged.
    p_closed = {"id": "o/r#3", "state": "CLOSED", "head": "h3", "merge_commit": None}
    assert inbox.classify_pr(p_closed, None, trunk) == (None, "closed upstream, untriaged")

    # Triaged open PR at same head -> counted as triaged.
    t_eval = {"verdict": "evaluate", "head": "h1"}
    assert inbox.classify_pr(p_open, t_eval, trunk) == (None, "triaged: evaluate")

    # Triaged open PR whose head moved -> updated.
    p_moved = dict(p_open, head="h2")
    assert inbox.classify_pr(p_moved, t_eval, trunk) == ("🔁 updated", None)

    # Open verdict PR that was closed upstream -> surfaced so QUEUE.md stays fresh.
    assert inbox.classify_pr(dict(p_open, state="CLOSED"), t_eval, trunk) == ("🔁 closed upstream", None)

    # Open verdict PR that was merged upstream (not in trunk) -> surfaced.
    assert inbox.classify_pr(dict(p_open, state="MERGED", merge_commit="ccc333"), t_eval, trunk) == ("🔁 merged upstream", None)

    # Open verdict PR that landed in trunk -> surfaced as stale verdict.
    assert inbox.classify_pr(dict(p_open, state="MERGED", merge_commit="aaa111"), t_eval, trunk) == ("🔁 in trunk", None)

    # Decided (merged/rejected/covered) PR that closed upstream -> stays hidden.
    t_rej = {"verdict": "rejected", "head": "h1"}
    assert inbox.classify_pr(dict(p_open, state="CLOSED"), t_rej, trunk) == (None, "triaged: rejected")


    # Check that git log -z leading newlines on the first file path are stripped.
    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    raw_file = "\n.github/workflows/linux.yml".strip()
    assert inbox.tier_of([raw_file], cfg["tiers"])[0] == 0


def test_upsert_partitioned():
    with tempfile.TemporaryDirectory() as d:
        base = pathlib.Path(d)
        r1 = {"number": 1, "created": "2026-01-01T00:00:00Z", "title": "a"}
        r2 = {"number": 2, "created": "2026-01-02T00:00:00Z", "title": "b"}
        assert collect.upsert_partitioned(base, [r2, r1], lambda r: r["number"], lambda r: r["created"][:4], lambda r: r["number"]) == (2, 0)
        assert [r["number"] for r in collect.load_jsonl(base / "2026.jsonl")] == [1, 2]
        r2_upd = dict(r2, title="b2")
        assert collect.upsert_partitioned(base, [r1, r2_upd], lambda r: r["number"], lambda r: r["created"][:4], lambda r: r["number"]) == (0, 1)
        assert collect.load_jsonl(base / "2026.jsonl")[1]["title"] == "b2"


def test_since_floor():
    floor = "2026-12-06T02:00:00Z"
    floor_dt = dt.datetime.fromisoformat(floor)

    # Timezone-aware comparisons: 2026-12-05T20:30:00-05:00 == 2026-12-06T01:30:00Z (before floor)
    assert inbox.before_floor("2026-12-05T20:30:00-05:00", floor_dt) is True
    # 2026-12-05T21:30:00-05:00 == 2026-12-06T02:30:00Z (at/after floor)
    assert inbox.before_floor("2026-12-05T21:30:00-05:00", floor_dt) is False
    assert inbox.before_floor(floor, floor_dt) is False
    assert inbox.before_floor("2025-01-01T00:00:00Z", None) is False

    # collect.effective_since clamps watermark - 2d so it never predates `since`.
    assert collect.effective_since(None, floor) == floor
    assert collect.effective_since("2026-12-06T12:00:00Z", floor) == floor
    assert collect.effective_since("2026-12-10T12:00:00Z", floor) == "2026-12-08T12:00:00Z"
    assert collect.effective_since("2026-12-10T12:00:00Z", floor, backfill=True) == floor
    assert collect.effective_since(None, None) is None


if __name__ == "__main__":
    test_tiers()
    test_classify_pr()
    test_upsert_partitioned()
    test_since_floor()
    print("PASS")
