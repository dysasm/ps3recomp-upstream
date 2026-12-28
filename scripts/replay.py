#!/usr/bin/env python3
"""Read-only replay of inbox generation against a pinned CE SHA and archive snapshot.

Never mutates data/, INBOX.md, or the CE checkout. Writes the generated inbox
and optional JSON manifest to the requested output path so two implementations
or two runs can be compared byte-for-byte on identical frozen inputs.
"""
import argparse
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import inbox  # noqa: E402


def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("--ce", required=True, help="clone of the trunk with fetched upstream refs")
    ap.add_argument("--ce-rev", required=True, help="pinned CE commit SHA to replay against")
    ap.add_argument("--config", default=str(ROOT / "config.json"))
    ap.add_argument("--data-dir", default=str(ROOT / "data"))
    ap.add_argument("--ref", action="append", default=[], help="owner=refname override")
    ap.add_argument("--out", required=True, help="fixed output path for replayed inbox markdown")
    ap.add_argument("--summary", help="optional summary markdown output path")
    ap.add_argument("--manifest", help="optional JSON manifest recording exact replay inputs")
    ap.add_argument("--allow-any-trunk", action="store_true")
    args = ap.parse_args()

    out_path = pathlib.Path(args.out).resolve()
    if out_path == (ROOT / "INBOX.md").resolve():
        raise SystemExit("replay: refusing to overwrite tracked INBOX.md; pass a separate --out path")

    refs = dict(r.split("=", 1) for r in args.ref)
    text, summary_text, meta = inbox.build_inbox(
        args.ce,
        config_path=args.config,
        data_dir=args.data_dir,
        refs=refs,
        ce_rev=args.ce_rev,
        verify_trunk=not args.allow_any_trunk,
    )
    out_path.parent.mkdir(parents=True, exist_ok=True)
    if not out_path.exists() or out_path.read_text(encoding="utf-8") != text:
        out_path.write_text(text, encoding="utf-8", newline="\n")
    if args.summary:
        pathlib.Path(args.summary).write_text(summary_text, encoding="utf-8", newline="\n")
    if args.manifest:
        pathlib.Path(args.manifest).write_text(json.dumps(meta, indent=2, sort_keys=True) + "\n", encoding="utf-8", newline="\n")
    print(f"replay: {meta['total_listed']} item(s) at trunk {meta['trunk_sha'][:12]} -> {out_path}")


if __name__ == "__main__":
    main()
