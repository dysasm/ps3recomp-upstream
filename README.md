# ps3recomp-upstream

[![Collect](https://github.com/dysasm/ps3recomp-upstream/actions/workflows/collect.yml/badge.svg)](https://github.com/dysasm/ps3recomp-upstream/actions/workflows/collect.yml) [![Test](https://github.com/dysasm/ps3recomp-upstream/actions/workflows/test.yml/badge.svg)](https://github.com/dysasm/ps3recomp-upstream/actions/workflows/test.yml) [![Actions lockfile](https://github.com/dysasm/ps3recomp-upstream/actions/workflows/actions-lock.yml/badge.svg)](https://github.com/dysasm/ps3recomp-upstream/actions/workflows/actions-lock.yml)

Daily archive of what the upstream ps3recomp repositories publish, and an inbox of what my trunk [`dysasm/ps3recomp-ce`](https://github.com/dysasm/ps3recomp-ce) has not taken or triaged yet.

| Source | What is collected |
|---|---|
| [`sp00nznet/ps3recomp`](https://github.com/sp00nznet/ps3recomp) | pull requests, releases, commits on `master` |
| [`soyjxck/ps3recomp`](https://github.com/soyjxck/ps3recomp) | pull requests, releases, commits on `master` (most of soyjxck's work lands as commits on `master`, not as pull requests) |
| [`JonathanDC64/ps3recomp`](https://github.com/JonathanDC64/ps3recomp) | commits on `master` & releases since v0.20.0 (2026-11-21) (D3D12/DLSS/HDR, SPU SIMD) |
| [`tekulvw/ps3recomp`](https://github.com/tekulvw/ps3recomp) | commits on `main` & releases since v0.20.0 (2026-11-21) (HLE/VFS/GCM/RUDP) |
| [`mario910/ps3recomp`](https://github.com/mario910/ps3recomp) | commits on `master` & releases since v0.20.0 (2026-11-21) (SPURS/SPU/RSX fixes) |
| [`Ariq139/ps3recomp`](https://github.com/Ariq139/ps3recomp) | commits on `master` & releases since v0.20.0 (2026-11-21) (SPURS JQ, SPU/GCM perf) |

## Layout

- `data/<owner>/pulls/YYYY.jsonl`: every pull request, by creation year, upserted when it changes (state, head commit, changed files with line counts, labels, description).
- `data/<owner>/commits/YYYY.jsonl`: every commit seen on the default branch, by commit year.
- `data/<owner>/releases.jsonl`: every release (tag, date, notes, tagged commit).
- [`INBOX.md`](INBOX.md): generated daily. Per source, only what the trunk has neither taken nor triaged (plus pull requests updated, closed, merged, or landed since an open verdict), each with a risk-tier hint; everything else is a count.
- `config.json`: the sources, the trunk, and the path rules for the risk-tier hint.
- `tests/test_inbox.py`: unit tests for tier classification, pull-request state transitions, and JSONL upserts.

Plain `.jsonl` without LFS on purpose: appends and small rewrites delta-compress well in Git.

## How it runs

`.github/workflows/collect.yml` runs daily (and on demand): `scripts/collect.py` reads the GitHub GraphQL API (incremental from the newest stored record, `--backfill` for everything), then `scripts/inbox.py` clones the trunk, fetches each source's branch into it to see which commits and releases it already has, reads the trunk's verdicts in `docs/upstream/triage.jsonl`, and writes `INBOX.md` plus the workflow's step summary (no automatic issue comments or notification spam; read `INBOX.md` when ready to triage, or use GitHub's native Watch → Custom → Releases on upstream repos for release alerts).

Locally (Python 3.9+, no dependencies; the token comes from `gh auth token`):

```sh
python scripts/collect.py
python scripts/inbox.py --ce ../onechanbara-recomp/ps3recomp --ref sp00nznet=refs/remotes/sp00nz/master --ref soyjxck=refs/remotes/origin/master
```

## Status and tiers

| Status | Meaning |
|---|---|
| 🆕 new | neither in the trunk nor triaged |
| 🔁 updated | an open pull request whose head moved since its verdict |
| 🔁 closed upstream / 🔁 merged upstream / 🔁 in trunk | a pull request with an open verdict whose upstream state changed |

Triaged items live in the trunk: open work in `docs/upstream/QUEUE.md`, every verdict in `docs/upstream/triage.jsonl`, reasons by month in `docs/upstream/log/`.

The tier is a hint from the files a change touches, using the risk tiers of the trunk's review skill (`.agents/skills/pr-review`): 0 docs/tests/CI, 1 other platforms, tools or lifter, 2 renderer/runtime, 3 values a title reads, 4 SPU/SPURS/threads. Triage decides the real tier from the diff.

Triage and porting rules are in [AGENTS.md](AGENTS.md).
