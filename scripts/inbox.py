#!/usr/bin/env python3
"""Build INBOX.md: what upstream has that the trunk (config.json "trunk") has
neither taken nor triaged, from data/ (scripts/collect.py) and a clone of the trunk.

The trunk clone must have each source's branch fetched (default ref
refs/upstream/<owner>; override with --ref owner=refname). The trunk's record of
verdicts is its docs/upstream/triage.jsonl (one line per triaged pull request,
commit, commit series or release; see the trunk's docs/upstream/README.md).

Listed, one row each:
  🆕 new       not in the trunk and not triaged
  🔁 updated   a pull request whose head moved since its verdict
Counted only: in the trunk already, triaged (by verdict), closed upstream untriaged.
Tier: a hint from the files a change touches (config.json "tiers", first match wins).

--new writes the listed items not announced before (triage/announced.json) for
the daily issue comment.

usage: scripts/inbox.py --ce <trunk clone> [--ref owner=ref ...] [--new new.md]
Python 3.9+, standard library only.
"""
import argparse
import collections
import fnmatch
import json
import pathlib
import subprocess

ROOT = pathlib.Path(__file__).resolve().parents[1]


def load_jsonl_dir(d):
    rows = []
    for p in sorted(d.glob("*.jsonl")):
        rows += [json.loads(l) for l in p.read_text(encoding="utf-8").splitlines() if l.strip()]
    return rows


def git(ce, *args):
    return subprocess.run(["git", "-C", str(ce), *args], capture_output=True, text=True).stdout


def in_trunk(ce, oid):
    return bool(oid) and subprocess.run(["git", "-C", str(ce), "merge-base", "--is-ancestor", oid, "HEAD"],
                                        capture_output=True).returncode == 0


def tier_of(paths, tiers):
    best, label = None, "no files"
    for p in paths:
        t, l = 2, "runtime (unmatched)"
        for rule in tiers:   # first matching rule wins (config.json lists specific rules first)
            if any(fnmatch.fnmatch(p, g) for g in rule["globs"]):
                t, l = rule["tier"], rule["label"]
                break
        if best is None or t > best:
            best, label = t, l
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
    ap.add_argument("--new", help="write the not-yet-announced items here and record them in triage/announced.json")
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

    listed = []   # (key, line for the issue comment)
    lines = ["# Upstream inbox", "",
             f"What `{', '.join(s['owner'] + '/' + s['name'] for s in cfg['sources'])}` have that `{cfg['trunk']}` (at `{trunk_head}`) has neither taken nor triaged. Generated daily by `scripts/inbox.py`; do not edit. Verdicts live in the trunk's `docs/upstream/triage.jsonl`, open work in its `docs/upstream/QUEUE.md`. Triage rules: [AGENTS.md](AGENTS.md).", "",
             "🆕 new · 🔁 updated since its verdict. Tier: a hint from the files touched (0 docs/tests … 4 SPU/SPURS/threads; the trunk's `.agents/skills/pr-review` has the real tiers).", ""]

    for src in cfg["sources"]:
        owner, name = src["owner"], src["name"]
        repo = f"{owner}/{name}"
        base = ROOT / "data" / owner
        pulls = load_jsonl_dir(base / "pulls")
        commits = {c["id"]: c for c in load_jsonl_dir(base / "commits")}
        rel_path = base / "releases.jsonl"
        rels = [json.loads(l) for l in rel_path.read_text(encoding="utf-8").splitlines() if l.strip()] if rel_path.exists() else []
        lines += [f"## {repo}", ""]

        # Pull requests.
        rows, other = [], collections.Counter()
        for p in sorted(pulls, key=lambda r: r["updated"], reverse=True):
            t = triage.get(p["id"])
            if t and t.get("head") and t["head"] != p["head"] and p["state"] == "OPEN":
                st = "🔁 updated"
            elif t:
                other["triaged: " + t["verdict"]] += 1
                continue
            elif p["state"] == "MERGED" and in_trunk(args.ce, p.get("merge_commit")):
                other["in trunk"] += 1
                continue
            elif p["state"] != "OPEN":
                other["closed upstream, untriaged"] += 1
                continue
            else:
                st = "🆕 new"
            tier, tl = tier_of([f[0] for f in p["files"]], cfg["tiers"])
            rows.append(f"| {st} | [#{p['number']}]({p['url']}) | {p['updated'][:10]} | {'draft' if p['draft'] else ''} | "
                        f"{cell(p['author'], 20)} | {cell(p['title'])} | +{p['additions']}/−{p['deletions']}, {p['changed_files']} files | "
                        f"{'' if tier is None else tier} {tl}{' (files truncated)' if p['files_truncated'] else ''} |")
            listed.append((f"{p['id']}@{p['head']}", f"- {st} PR [{repo}#{p['number']}]({p['url']}): {cell(p['title'], 120)} (tier {tier})"))
        lines += [f"### Pull requests: {len(rows)} to look at", "", f"Not listed: {counts_line(other)}.", ""]
        if rows:
            lines += ["| | PR | Updated | Draft | Author | Title | Size | Tier |", "|---|---|---|---|---|---|---|---|"] + rows + [""]

        # Releases.
        rows, other = [], collections.Counter()
        for r in sorted(rels, key=lambda r: r["created"], reverse=True):
            if r["id"] in triage:
                other["triaged: " + triage[r["id"]]["verdict"]] += 1
            elif in_trunk(args.ce, r.get("commit")):
                other["in trunk"] += 1
            else:
                rows.append(f"| 🆕 new | [{cell(r['tag'], 30)}]({r['url']}) | {(r['published'] or r['created'])[:10]} | {cell(r['name'], 60)} |")
                listed.append((r["id"], f"- 🆕 release [{repo} {r['tag']}]({r['url']}): {cell(r['name'], 100)}"))
        lines += [f"### Releases: {len(rows)} to look at", "", f"Not listed: {counts_line(other)}.", ""]
        if rows:
            lines += ["| | Tag | Date | Name |", "|---|---|---|---|"] + rows + [""]

        # Commits on the default branch that the trunk does not have.
        ref = refs.get(owner, f"refs/upstream/{owner}")
        missing = git(args.ce, "rev-list", "--no-merges", ref, "^HEAD").split()
        merges = git(args.ce, "rev-list", "--merges", "--count", ref, "^HEAD").strip() or "0"
        rows, other = [], collections.Counter()
        for oid in missing:
            if oid in triaged_commits:
                other["triaged: " + triaged_commits[oid]["verdict"]] += 1
                continue
            c = commits.get(oid)
            files = [f for f in git(args.ce, "show", "--name-only", "--format=", oid).splitlines() if f]
            tier, tl = tier_of(files, cfg["tiers"])
            date = (c["date"] if c else git(args.ce, "show", "-s", "--format=%cI", oid).strip())[:10]
            title = c["title"] if c else git(args.ce, "show", "-s", "--format=%s", oid).strip()
            url = c["url"] if c else f"https://github.com/{repo}/commit/{oid}"
            rows.append(f"| 🆕 new | [`{oid[:8]}`]({url}) | {date} | {cell(title)} | {len(files)} | {'' if tier is None else tier} {tl} |")
            listed.append((oid, f"- 🆕 commit [{repo}@{oid[:8]}]({url}): {cell(title, 120)} (tier {tier})"))
        lines += [f"### Commits on `{src['branch']}` not in the trunk: {len(rows)} to look at", "",
                  f"Not listed: {counts_line(other)}; {merges} merge commits.", ""]
        if rows:
            lines += ["| | Commit | Date | Title | Files | Tier |", "|---|---|---|---|---|---|"] + rows + [""]

    out = pathlib.Path(args.out)
    text = "\n".join(lines).rstrip() + "\n"
    if not out.exists() or out.read_text(encoding="utf-8") != text:
        out.write_text(text, encoding="utf-8", newline="\n")

    if args.new:
        ann_path = ROOT / "triage" / "announced.json"
        announced = set(json.loads(ann_path.read_text(encoding="utf-8"))) if ann_path.exists() else set()
        fresh = [(k, l) for k, l in listed if k not in announced]
        pathlib.Path(args.new).write_text("".join(l + "\n" for _, l in fresh), encoding="utf-8")
        if fresh:
            announced |= {k for k, _ in fresh}
            ann_path.parent.mkdir(parents=True, exist_ok=True)
            ann_path.write_text(json.dumps(sorted(announced), indent=1) + "\n", encoding="utf-8", newline="\n")
        print(f"{len(fresh)} new item(s) to announce")
    print(f"inbox: {len(listed)} item(s) listed")


if __name__ == "__main__":
    main()
