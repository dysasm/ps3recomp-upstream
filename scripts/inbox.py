#!/usr/bin/env python3
"""Build INBOX.md: what upstream has that the trunk (config.json "trunk") has
neither taken nor triaged, from data/ (scripts/collect.py) and a clone of the trunk.

The trunk clone must have each source's branch fetched (default ref
refs/upstream/<owner>; override with --ref owner=refname). The trunk's record of
verdicts is its docs/upstream/triage.jsonl (one line per triaged pull request,
commit, commit series or release; see the trunk's docs/upstream/README.md).

Listed, one row each:
  🆕 new               not in the trunk and not triaged
  🔁 updated           an open pull request whose head moved since its verdict
  🔁 closed upstream   a PR with an open verdict that closed upstream
  🔁 merged upstream   a PR with an open verdict that merged upstream (not in trunk)
  🔁 in trunk          a PR with an open verdict whose merge commit is already in trunk
Counted only: in the trunk already, triaged (by verdict), closed upstream untriaged.
Tier: a hint from the files a change touches (config.json "tiers", first match wins).

--summary writes a short Markdown summary of the current inbox (e.g. for
$GITHUB_STEP_SUMMARY) without posting issue comments or notifications.

usage: scripts/inbox.py --ce <trunk clone> [--ref owner=ref ...] [--summary summary.md]
Python 3.9+, standard library only.
"""
import argparse
import collections
import datetime as dt
import fnmatch
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]
OPEN_VERDICTS = frozenset({"candidate", "evaluate", "watching"})


def load_jsonl_dir(d):
    rows = []
    for p in sorted(d.glob("*.jsonl")):
        rows += [json.loads(line) for line in p.read_text(encoding="utf-8").splitlines() if line.strip()]
    return rows


def git(ce, *args):
    return subprocess.run(["git", "-C", str(ce), *args], capture_output=True, text=True, check=True).stdout


def load_trunk_commits(ce):
    """Return the set of every commit OID reachable from HEAD in one git call."""
    return set(git(ce, "rev-list", "HEAD").split())


def before_floor(iso_ts, floor_dt):
    """True when iso_ts is strictly earlier than floor_dt (timezone-aware comparison)."""
    if floor_dt is None or not iso_ts:
        return False
    return dt.datetime.fromisoformat(iso_ts) < floor_dt


def load_missing_commits(ce, ref, since=None):
    """Return [(oid, iso_date, title, [files...]), ...] for non-merge commits in ref ^HEAD."""
    # Use NUL-delimited records so commit titles and paths never collide with separators.
    cmd = ["log", "--no-merges", "--name-only", "-z", "--format=%x1e%H%x00%cI%x00%s%x00"]
    if since:
        cmd.append(f"--since={since}")
    cmd += [ref, "^HEAD"]
    raw = git(ce, *cmd)
    out = []
    for rec in raw.split("\x1e"):
        if not rec:
            continue
        parts = rec.split("\x00")
        if len(parts) < 3:
            continue
        oid, iso_date, title = parts[0].strip(), parts[1].strip(), parts[2].strip()
        files = [f.strip() for f in parts[3:] if f.strip()]
        out.append((oid, iso_date, title, files))
    return out


def classify_pr(p, triage_entry, trunk_commits):
    """Return (status, counter_bucket). Exactly one of the two is non-None."""
    in_trunk = bool(p.get("merge_commit")) and p["merge_commit"] in trunk_commits
    if triage_entry:
        verdict = triage_entry["verdict"]
        if p["state"] == "OPEN" and triage_entry.get("head") and triage_entry["head"] != p["head"]:
            return "🔁 updated", None
        if p["state"] != "OPEN" and verdict in OPEN_VERDICTS:
            if p["state"] == "MERGED" and in_trunk:
                return "🔁 in trunk", None
            if p["state"] == "MERGED":
                return "🔁 merged upstream", None
            return "🔁 closed upstream", None
        return None, "triaged: " + verdict
    if p["state"] == "MERGED" and in_trunk:
        return None, "in trunk"
    if p["state"] != "OPEN":
        return None, "closed upstream, untriaged"
    return "🆕 new", None


def tier_of(paths, tiers):
    best, label = None, "no files"
    for p in paths:
        t, lbl = 2, "runtime (unmatched)"
        for rule in tiers:   # first matching rule wins (config.json lists specific rules first)
            if any(fnmatch.fnmatch(p, g) for g in rule["globs"]):
                t, lbl = rule["tier"], rule["label"]
                break
        if best is None or t > best:
            best, label = t, lbl
    return best, label


def cell(s, n=90):
    s = (s or "").replace("|", "\\|").replace("\n", " ").strip()
    return s if len(s) <= n else s[:n - 1] + "…"


def counts_line(c):
    return ", ".join(f"{v} {k}" for k, v in sorted(c.items(), key=lambda kv: -kv[1])) or "none"


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--ce", required=True, help="clone of the trunk, with the sources' branches fetched")
    ap.add_argument("--ref", action="append", default=[], help="owner=refname in the clone (default refs/upstream/<owner>)")
    ap.add_argument("--summary", help="write a short Markdown summary of listed items here (e.g. for $GITHUB_STEP_SUMMARY)")
    ap.add_argument("--out", default=str(ROOT / "INBOX.md"))
    args = ap.parse_args()
    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    refs = dict(r.split("=", 1) for r in args.ref)
    triage = {}
    triaged_commits = {}
    for line in git(args.ce, "show", "HEAD:docs/upstream/triage.jsonl").splitlines():
        if line.strip():
            r = json.loads(line)
            triage[r["id"]] = r
            for c in r.get("commits") or []:
                triaged_commits[c] = r
    trunk_head = git(args.ce, "rev-parse", "--short", "HEAD").strip()
    trunk_commits = load_trunk_commits(args.ce)

    summary_lines = [f"### Upstream inbox (`{cfg['trunk']}` at `{trunk_head}`)", ""]
    total_listed = 0
    lines = ["# Upstream inbox", "",
             f"What `{', '.join(s['owner'] + '/' + s['name'] for s in cfg['sources'])}` have that `{cfg['trunk']}` (at `{trunk_head}`) has neither taken nor triaged. Generated daily by `scripts/inbox.py`; do not edit. Verdicts live in the trunk's `docs/upstream/triage.jsonl`, open work in its `docs/upstream/QUEUE.md`. Triage rules: [AGENTS.md](AGENTS.md).", "",
             "🆕 new · 🔁 updated, closed, merged, or landed in trunk since its verdict. Tier: a hint from the files touched (0 docs/tests … 4 SPU/SPURS/threads; the trunk's `.agents/skills/pr-review` has the real tiers).", ""]

    for src in cfg["sources"]:
        owner, name = src["owner"], src["name"]
        repo = f"{owner}/{name}"
        track = set(src.get("track") or ("pulls", "releases", "commits"))
        floor = src.get("since")
        floor_dt = dt.datetime.fromisoformat(floor) if floor else None
        base = ROOT / "data" / owner
        pulls = load_jsonl_dir(base / "pulls") if "pulls" in track else []
        commits = {c["id"]: c for c in load_jsonl_dir(base / "commits")} if "commits" in track else {}
        rel_path = base / "releases.jsonl"
        rels = [json.loads(line) for line in rel_path.read_text(encoding="utf-8").splitlines() if line.strip()] if ("releases" in track and rel_path.exists()) else []
        heading = f"## {repo}" + (f" (since {floor[:10]})" if floor else "")
        lines += [heading, ""]
        src_bullets = []

        # Pull requests.
        if "pulls" in track:
            rows, other = [], collections.Counter()
            for p in sorted(pulls, key=lambda r: r["updated"], reverse=True):
                if before_floor(p["updated"], floor_dt):
                    other[f"before {floor[:10]}"] += 1
                    continue
                st, bucket = classify_pr(p, triage.get(p["id"]), trunk_commits)
                if st is None:
                    other[bucket] += 1
                    continue
                tier, tl = tier_of([f[0] for f in p["files"]], cfg["tiers"])
                rows.append(f"| {st} | [#{p['number']}]({p['url']}) | {p['updated'][:10]} | {'draft' if p['draft'] else ''} | "
                            f"{cell(p['author'], 20)} | {cell(p['title'])} | +{p['additions']}/-{p['deletions']}, {p['changed_files']} files | "
                            f"{'' if tier is None else tier} {tl}{' (files truncated)' if p['files_truncated'] else ''} |")
                src_bullets.append(f"- {st} PR [{repo}#{p['number']}]({p['url']}): {cell(p['title'], 120)} (tier {tier})")
            lines += [f"### Pull requests: {len(rows)} to look at", "", f"Not listed: {counts_line(other)}.", ""]
            if rows:
                lines += ["| | PR | Updated | Draft | Author | Title | Size | Tier |", "|---|---|---|---|---|---|---|---|", *rows, ""]

        # Releases.
        if "releases" in track:
            rows, other = [], collections.Counter()
            for r in sorted(rels, key=lambda r: r["created"], reverse=True):
                if before_floor(r["published"] or r["created"], floor_dt):
                    other[f"before {floor[:10]}"] += 1
                    continue
                if r["id"] in triage:
                    other["triaged: " + triage[r["id"]]["verdict"]] += 1
                elif r.get("commit") in trunk_commits:
                    other["in trunk"] += 1
                else:
                    rows.append(f"| 🆕 new | [{cell(r['tag'], 30)}]({r['url']}) | {(r['published'] or r['created'])[:10]} | {cell(r['name'], 60)} |")
                    src_bullets.append(f"- 🆕 release [{repo} {r['tag']}]({r['url']}): {cell(r['name'], 100)}")
            lines += [f"### Releases: {len(rows)} to look at", "", f"Not listed: {counts_line(other)}.", ""]
            if rows:
                lines += ["| | Tag | Date | Name |", "|---|---|---|---|", *rows, ""]

        # Commits on the default branch that the trunk does not have.
        if "commits" in track:
            ref = refs.get(owner, f"refs/upstream/{owner}")
            missing = load_missing_commits(args.ce, ref, since=floor)
            merges_cmd = ["rev-list", "--merges", "--count"] + ([f"--since={floor}"] if floor else []) + [ref, "^HEAD"]
            merges = git(args.ce, *merges_cmd).strip() or "0"
            rows, other = [], collections.Counter()
            for oid, git_date, git_title, files in missing:
                c = commits.get(oid)
                iso_date = c["date"] if c else git_date
                if before_floor(iso_date, floor_dt):
                    other[f"before {floor[:10]}"] += 1
                    continue
                if oid in triaged_commits:
                    other["triaged: " + triaged_commits[oid]["verdict"]] += 1
                    continue
                tier, tl = tier_of(files, cfg["tiers"])
                date = iso_date[:10]
                title = c["title"] if c else git_title
                url = c["url"] if c else f"https://github.com/{repo}/commit/{oid}"
                rows.append(f"| 🆕 new | [`{oid[:8]}`]({url}) | {date} | {cell(title)} | {len(files)} | {'' if tier is None else tier} {tl} |")
                src_bullets.append(f"- 🆕 commit [{repo}@{oid[:8]}]({url}): {cell(title, 120)} (tier {tier})")
            lines += [f"### Commits on `{src['branch']}` not in the trunk: {len(rows)} to look at", "",
                      f"Not listed: {counts_line(other)}; {merges} merge commits.", ""]
            if rows:
                lines += ["| | Commit | Date | Title | Files | Tier |", "|---|---|---|---|---|---|", *rows, ""]

        total_listed += len(src_bullets)
        if src_bullets:
            summary_lines += [f"#### {repo} ({len(src_bullets)})", "", *src_bullets, ""]

    out = pathlib.Path(args.out)
    text = "\n".join(lines).rstrip() + "\n"
    if not out.exists() or out.read_text(encoding="utf-8") != text:
        out.write_text(text, encoding="utf-8", newline="\n")

    if args.summary:
        if total_listed == 0:
            summary_lines.append("Nothing untriaged.")
        pathlib.Path(args.summary).write_text("\n".join(summary_lines).rstrip() + "\n", encoding="utf-8", newline="\n")
    print(f"inbox: {total_listed} item(s) listed")


if __name__ == "__main__":
    main()
