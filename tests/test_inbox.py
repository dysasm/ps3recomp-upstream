#!/usr/bin/env python3
"""Unit and replay tests for scripts/inbox.py, scripts/replay.py, scripts/collect.py, and config.json."""
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import tempfile

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import collect  # noqa: E402
import inbox  # noqa: E402


def _git(cwd, *args):
    env = dict(os.environ, GIT_AUTHOR_NAME="Test", GIT_AUTHOR_EMAIL="test@example.com",
               GIT_COMMITTER_NAME="Test", GIT_COMMITTER_EMAIL="test@example.com")
    return subprocess.run(["git", "-C", str(cwd), *args], capture_output=True, text=True, check=True, env=env).stdout.strip()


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

    # Triaged open PR whose head moved (including after rejection/reopen) -> updated.
    p_moved = dict(p_open, head="h2")
    assert inbox.classify_pr(p_moved, t_eval, trunk) == ("🔁 updated", None)
    t_rej = {"verdict": "rejected", "head": "h1"}
    assert inbox.classify_pr(p_moved, t_rej, trunk) == ("🔁 updated", None)

    # Open verdict PR that was closed upstream -> surfaced so QUEUE.md stays fresh.
    assert inbox.classify_pr(dict(p_open, state="CLOSED"), t_eval, trunk) == ("🔁 closed upstream", None)

    # Open verdict PR that was merged upstream (not in trunk) -> surfaced.
    assert inbox.classify_pr(dict(p_open, state="MERGED", merge_commit="ccc333"), t_eval, trunk) == ("🔁 merged upstream", None)

    # Open verdict PR that landed in trunk -> surfaced as stale verdict.
    assert inbox.classify_pr(dict(p_open, state="MERGED", merge_commit="aaa111"), t_eval, trunk) == ("🔁 in trunk", None)

    # Decided (merged/rejected/covered) PR that closed upstream -> stays hidden.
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

    assert inbox.before_floor("2026-12-05T20:30:00-05:00", floor_dt) is True
    assert inbox.before_floor("2026-12-05T21:30:00-05:00", floor_dt) is False
    assert inbox.before_floor(floor, floor_dt) is False
    assert inbox.before_floor("2025-01-01T00:00:00Z", None) is False

    assert collect.effective_since(None, floor) == floor
    assert collect.effective_since("2026-12-06T12:00:00Z", floor) == floor
    assert collect.effective_since("2026-12-10T12:00:00Z", floor) == "2026-12-08T12:00:00Z"
    assert collect.effective_since("2026-12-10T12:00:00Z", floor, backfill=True) == floor
    assert collect.effective_since(None, None) is None


def test_replay_identity_shared_sha_and_missing_ref():
    with tempfile.TemporaryDirectory() as td:
        tmp = pathlib.Path(td)
        ce = tmp / "ce"
        ce.mkdir()
        _git(ce, "init", "-b", "main")
        _git(ce, "remote", "add", "origin", "https://github.com/example/trunk-ce.git")
        (ce / "docs" / "upstream").mkdir(parents=True)
        (ce / "docs" / "upstream" / "triage.jsonl").write_text("", encoding="utf-8")
        _git(ce, "add", ".")
        _git(ce, "commit", "-m", "init trunk")
        trunk_sha = _git(ce, "rev-parse", "HEAD")

        # Create a shared commit reachable from both forkA and forkB, plus a distinct commit on forkB.
        _git(ce, "checkout", "-b", "forkA")
        (ce / "runtime").mkdir()
        (ce / "runtime" / "a.c").write_text("int a;\n", encoding="utf-8")
        _git(ce, "add", ".")
        _git(ce, "commit", "-m", "shared fix across forks")
        shared_sha = _git(ce, "rev-parse", "HEAD")
        _git(ce, "update-ref", "refs/upstream/forkA", shared_sha)

        _git(ce, "checkout", "-b", "forkB")
        (ce / "runtime" / "b.c").write_text("int b;\n", encoding="utf-8")
        _git(ce, "add", ".")
        _git(ce, "commit", "-m", "forkB unique fix")
        uniq_sha = _git(ce, "rev-parse", "HEAD")
        _git(ce, "update-ref", "refs/upstream/forkB", uniq_sha)
        _git(ce, "checkout", "main")

        # Synthetic archive with a truncated PR file list (>100 files) and a draft PR.
        data = tmp / "data"
        (data / "forkA" / "pulls").mkdir(parents=True)
        (data / "forkA" / "pulls" / "2026.jsonl").write_text(
            json.dumps({
                "id": "forkA/ps3recomp#7", "number": 7, "url": "https://example/7",
                "state": "OPEN", "draft": True, "author": "alice", "title": "Big PR",
                "updated": "2026-12-20T00:00:00Z", "head": "h7", "merge_commit": None,
                "additions": 100, "deletions": 2, "changed_files": 120,
                "files_truncated": True, "files": [["docs/a.md", 1, 0]],
            }) + "\n",
            encoding="utf-8",
        )

        tiers = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))["tiers"]
        cfg_file = tmp / "config.json"
        cfg_obj = {
            "trunk": "example/trunk-ce",
            "sources": [
                {"owner": "forkA", "name": "ps3recomp", "branch": "main", "track": ["pulls", "commits"]},
                {"owner": "forkB", "name": "ps3recomp", "branch": "dev", "track": ["commits"]},
            ],
            "tiers": tiers,
        }
        cfg_file.write_text(json.dumps(cfg_obj, indent=2), encoding="utf-8")

        # 1. Trunk identity mismatch must fail before writing output.
        bad_cfg = tmp / "bad_config.json"
        bad_cfg.write_text(json.dumps(dict(cfg_obj, trunk="other/wrong-ce")), encoding="utf-8")
        out_bad = tmp / "out_bad.md"
        res_bad = subprocess.run(
            [sys.executable, str(ROOT / "scripts" / "replay.py"),
             "--ce", str(ce), "--ce-rev", trunk_sha, "--config", str(bad_cfg),
             "--data-dir", str(data), "--out", str(out_bad)],
            capture_output=True, text=True,
        )
        assert res_bad.returncode != 0 and not out_bad.exists(), res_bad.stderr

        # 2. Replay succeeds, groups shared SHA once with both sources visible, flags truncated PR,
        #    and is byte-for-byte idempotent on a second run.
        out_md = tmp / "replay.md"
        sum_md = tmp / "summary.md"
        man_js = tmp / "manifest.json"
        cmd = [
            sys.executable, str(ROOT / "scripts" / "replay.py"),
            "--ce", str(ce), "--ce-rev", trunk_sha, "--config", str(cfg_file),
            "--data-dir", str(data), "--out", str(out_md),
            "--summary", str(sum_md), "--manifest", str(man_js),
        ]
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        first_text = out_md.read_text(encoding="utf-8")
        assert first_text.count(f"[`{shared_sha[:8]}`]") == 1, first_text
        assert "(also in: forkB)" in first_text, first_text
        assert uniq_sha[:8] in first_text, first_text
        assert "(files truncated)" in first_text, first_text
        assert "shared SHA (listed under forkA)" in first_text, first_text
        assert "forkA/ps3recomp#7" in sum_md.read_text(encoding="utf-8")
        manifest = json.loads(man_js.read_text(encoding="utf-8"))
        assert manifest["trunk_sha"] == trunk_sha
        assert manifest["refs"]["forkA"] == shared_sha and manifest["refs"]["forkB"] == uniq_sha

        # Second replay writes identical bytes (no-change idempotence).
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        assert out_md.read_text(encoding="utf-8") == first_text

        # 3. Missing ref fails without overwriting the existing complete inbox.
        _git(ce, "update-ref", "-d", "refs/upstream/forkB")
        res_miss = subprocess.run(cmd, capture_output=True, text=True)
        assert res_miss.returncode != 0
        assert out_md.read_text(encoding="utf-8") == first_text


if __name__ == "__main__":
    test_tiers()
    test_classify_pr()
    test_upsert_partitioned()
    test_since_floor()
    test_replay_identity_shared_sha_and_missing_ref()
    print("PASS")
