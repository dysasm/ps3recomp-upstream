#!/usr/bin/env python3
"""Collect pull requests, releases and default-branch commits of the upstream
ps3recomp repositories (config.json "sources") into data/<owner>/ as JSONL.

  data/<owner>/pulls/YYYY.jsonl     by creation year, sorted by number, upserted
  data/<owner>/commits/YYYY.jsonl   by commit year, sorted by (date, oid), upserted
  data/<owner>/releases.jsonl       sorted by creation date, upserted


The first run (no data yet) reads the whole history; later runs read what was
updated since the newest stored record, minus a two-day overlap. Records are never deleted.

Token: GITHUB_TOKEN or GH_TOKEN, else `gh auth token`.
Python 3.9+, standard library only.

usage: scripts/collect.py [--backfill] [--only OWNER]
"""
import argparse
import datetime as dt
import json
import os
import pathlib
import subprocess
import sys
import time
import urllib.error
import urllib.request

ROOT = pathlib.Path(__file__).resolve().parents[1]
API = "https://api.github.com/graphql"

PR_FIELDS = """
number title url state isDraft createdAt updatedAt mergedAt closedAt
author { login } headRefName headRefOid baseRefName mergeCommit { oid }
additions deletions changedFiles commits { totalCount }
labels(first: 20) { nodes { name } }
files(first: 100) { nodes { path additions deletions } }
body
"""


def token():
    t = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN")
    if t:
        return t
    return subprocess.run(["gh", "auth", "token"], capture_output=True, text=True, check=True).stdout.strip()


def gql(query, variables, tok, tries=5):
    data = json.dumps({"query": query, "variables": variables}).encode()
    for i in range(tries):
        req = urllib.request.Request(API, data=data, headers={
            "Authorization": "bearer " + tok, "Content-Type": "application/json",
            "User-Agent": "ps3recomp-upstream-collector"})
        try:
            with urllib.request.urlopen(req, timeout=60) as r:
                out = json.load(r)
        except (urllib.error.URLError, TimeoutError) as e:
            print(f"  retry {i + 1}: {e}", file=sys.stderr)
            time.sleep(5 * (i + 1))
            continue
        if out.get("errors"):
            msg = json.dumps(out["errors"])[:500]
            if i + 1 < tries and ("timeout" in msg.lower() or "something went wrong" in msg.lower()):
                time.sleep(5 * (i + 1))
                continue
            raise SystemExit("GraphQL error: " + msg)
        return out["data"]
    raise SystemExit(f"GraphQL: giving up after {tries} tries")


def iso_minus(ts, days):
    t = dt.datetime.fromisoformat(ts) - dt.timedelta(days=days)
    return t.astimezone(dt.UTC).strftime("%Y-%m-%dT%H:%M:%SZ")


def effective_since(watermark, floor, backfill=False):
    """Return the ISO UTC start timestamp, never earlier than `floor` when set."""
    if backfill or not watermark:
        return floor
    cand = iso_minus(watermark, 2)
    if floor and dt.datetime.fromisoformat(cand) < dt.datetime.fromisoformat(floor):
        return floor
    return cand


def load_jsonl(path):
    if not path.exists():
        return []
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def write_jsonl(path, rows):
    path.parent.mkdir(parents=True, exist_ok=True)
    text = "".join(json.dumps(r, ensure_ascii=False, separators=(",", ":")) + "\n" for r in rows)
    if not path.exists() or path.read_text(encoding="utf-8") != text:
        path.write_text(text, encoding="utf-8", newline="\n")
        return True
    return False


def upsert_partitioned(base, records, key, year_of, sort_key):
    """Merge records into base/YYYY.jsonl files; returns (new, updated)."""
    by_year = {}
    for r in records:
        by_year.setdefault(year_of(r), []).append(r)
    new = upd = 0
    for year, recs in by_year.items():
        path = base / f"{year}.jsonl"
        rows = {key(r): r for r in load_jsonl(path)}
        for r in recs:
            k = key(r)
            if k not in rows:
                new += 1
            elif rows[k] != r:
                upd += 1
            rows[k] = r
        write_jsonl(path, sorted(rows.values(), key=sort_key))
    return new, upd


def pr_record(owner, name, n):
    return {
        "id": f"{owner}/{name}#{n['number']}", "repo": f"{owner}/{name}", "number": n["number"],
        "title": n["title"], "url": n["url"], "state": n["state"], "draft": n["isDraft"],
        "author": (n.get("author") or {}).get("login"), "created": n["createdAt"], "updated": n["updatedAt"],
        "merged": n["mergedAt"], "closed": n["closedAt"], "base": n["baseRefName"],
        "head_ref": n["headRefName"], "head": n["headRefOid"],
        "merge_commit": (n.get("mergeCommit") or {}).get("oid"),
        "additions": n["additions"], "deletions": n["deletions"], "changed_files": n["changedFiles"],
        "commits": n["commits"]["totalCount"], "labels": [lbl["name"] for lbl in n["labels"]["nodes"]],
        "files": [[f["path"], f["additions"], f["deletions"]] for f in n["files"]["nodes"]],
        "files_truncated": n["changedFiles"] > len(n["files"]["nodes"]),
        "body": (n.get("body") or "").replace("\r\n", "\n"),
    }


def collect_pulls(owner, name, since, tok):
    q = ("query($o:String!,$n:String!,$after:String){repository(owner:$o,name:$n){pullRequests("
         "first:40,after:$after,orderBy:{field:UPDATED_AT,direction:DESC}){pageInfo{hasNextPage endCursor}"
         "nodes{" + PR_FIELDS + "}}}}")
    out, after = [], None
    while True:
        page = gql(q, {"o": owner, "n": name, "after": after}, tok)["repository"]["pullRequests"]
        stop = False
        for n in page["nodes"]:
            if since and n["updatedAt"] < since:
                stop = True
                break
            out.append(pr_record(owner, name, n))
        if stop or not page["pageInfo"]["hasNextPage"]:
            return out
        after = page["pageInfo"]["endCursor"]


def collect_releases(owner, name, tok):
    q = ("query($o:String!,$n:String!,$after:String){repository(owner:$o,name:$n){releases(first:50,after:$after,"
         "orderBy:{field:CREATED_AT,direction:DESC}){pageInfo{hasNextPage endCursor}nodes{tagName name url "
         "createdAt publishedAt isPrerelease isDraft description author{login} tagCommit{oid}}}}}")
    out, after = [], None
    while True:
        page = gql(q, {"o": owner, "n": name, "after": after}, tok)["repository"]["releases"]
        for n in page["nodes"]:
            out.append({
                "id": f"{owner}/{name}@{n['tagName']}", "repo": f"{owner}/{name}", "tag": n["tagName"],
                "name": n["name"], "url": n["url"], "created": n["createdAt"], "published": n["publishedAt"],
                "prerelease": n["isPrerelease"], "draft": n["isDraft"],
                "author": (n.get("author") or {}).get("login"),
                "commit": (n.get("tagCommit") or {}).get("oid"),
                "body": (n.get("description") or "").replace("\r\n", "\n")})
        if not page["pageInfo"]["hasNextPage"]:
            return out
        after = page["pageInfo"]["endCursor"]


def collect_commits(owner, name, branch, since, tok):
    q = ("query($o:String!,$n:String!,$ref:String!,$after:String,$since:GitTimestamp){repository(owner:$o,name:$n){"
         "ref(qualifiedName:$ref){target{...on Commit{history(first:100,after:$after,since:$since){pageInfo{"
         "hasNextPage endCursor}nodes{oid url committedDate authoredDate messageHeadline messageBody "
         "parents(first:3){nodes{oid}} author{name user{login}} additions deletions}}}}}}}")
    out, after = [], None
    while True:
        r = gql(q, {"o": owner, "n": name, "ref": "refs/heads/" + branch, "after": after, "since": since}, tok)
        hist = r["repository"]["ref"]["target"]["history"]
        for n in hist["nodes"]:
            a = n.get("author") or {}
            out.append({
                "id": n["oid"], "repo": f"{owner}/{name}", "branch": branch, "url": n["url"],
                "date": n["committedDate"], "authored": n["authoredDate"],
                "author": (a.get("user") or {}).get("login") or a.get("name"),
                "title": n["messageHeadline"], "body": (n.get("messageBody") or "").replace("\r\n", "\n"),
                "parents": [p["oid"] for p in n["parents"]["nodes"]],
                "additions": n["additions"], "deletions": n["deletions"]})
        if not hist["pageInfo"]["hasNextPage"]:
            return out
        after = hist["pageInfo"]["endCursor"]


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--backfill", action="store_true", help="ignore watermarks, read the whole history")
    ap.add_argument("--only", help="one owner from config.json")
    args = ap.parse_args()
    cfg = json.loads((ROOT / "config.json").read_text(encoding="utf-8"))
    tok = token()
    for src in cfg["sources"]:
        owner, name, branch = src["owner"], src["name"], src["branch"]
        if args.only and owner != args.only:
            continue
        track = set(src.get("track") or ("pulls", "releases", "commits"))
        floor = src.get("since")
        base = ROOT / "data" / owner
        # Watermarks: the newest record already stored minus a two-day overlap, clamped to `since`.
        ups = [r["updated"] for p in (base / "pulls").glob("*.jsonl") for r in load_jsonl(p)] if "pulls" in track else []
        dates = [r["date"] for p in (base / "commits").glob("*.jsonl") for r in load_jsonl(p)] if "commits" in track else []
        since_pr = effective_since(max(ups) if ups else None, floor, args.backfill)
        since_c = effective_since(max(dates) if dates else None, floor, args.backfill)

        parts = []
        if "pulls" in track:
            pulls = collect_pulls(owner, name, since_pr, tok)
            n_p = upsert_partitioned(base / "pulls", pulls, lambda r: r["number"], lambda r: r["created"][:4],
                                     lambda r: r["number"])
            parts.append(f"pulls {len(pulls)} read, {n_p[0]} new, {n_p[1]} updated")
        if "releases" in track:
            rels = collect_releases(owner, name, tok)
            if floor:
                floor_dt = dt.datetime.fromisoformat(floor)
                rels = [r for r in rels if dt.datetime.fromisoformat(r["published"] or r["created"]) >= floor_dt]
            rel_rows = {r["id"]: r for r in load_jsonl(base / "releases.jsonl")}
            n_r_new = sum(1 for r in rels if r["id"] not in rel_rows)
            n_r_upd = sum(1 for r in rels if r["id"] in rel_rows and rel_rows[r["id"]] != r)
            rel_rows.update({r["id"]: r for r in rels})
            if rel_rows:
                write_jsonl(base / "releases.jsonl", sorted(rel_rows.values(), key=lambda r: (r["created"], r["tag"])))
            parts.append(f"releases {len(rels)} read, {n_r_new} new, {n_r_upd} updated")
        if "commits" in track:
            commits = collect_commits(owner, name, branch, since_c, tok)
            n_c = upsert_partitioned(base / "commits", commits, lambda r: r["id"], lambda r: r["date"][:4],
                                     lambda r: (r["date"], r["id"]))
            parts.append(f"commits {len(commits)} read, {n_c[0]} new, {n_c[1]} updated")

        print(f"{owner}/{name}: " + "; ".join(parts))


if __name__ == "__main__":
    main()
