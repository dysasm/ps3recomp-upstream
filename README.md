# ps3recomp-upstream

Daily archive of what the upstream ps3recomp repositories publish, and an inbox of what my trunk [`dysasm/ps3recomp-ce`](https://github.com/dysasm/ps3recomp-ce) has not taken or triaged yet.

| Source | What is collected |
|---|---|
| [`sp00nznet/ps3recomp`](https://github.com/sp00nznet/ps3recomp) | pull requests, releases, commits on `master` |
| [`soyjxck/ps3recomp`](https://github.com/soyjxck/ps3recomp) | pull requests, releases, commits on `master` (most of soyjxck's work lands as commits on `master`, not as pull requests) |

## Layout

- `data/<owner>/pulls/YYYY.jsonl`: every pull request, by creation year, upserted when it changes (state, head commit, changed files with line counts, labels, description).
- `data/<owner>/commits/YYYY.jsonl`: every commit seen on the default branch, by commit year.
- `data/<owner>/releases.jsonl`: every release (tag, date, notes, tagged commit).
- [`INBOX.md`](INBOX.md): generated daily. Per source: open or recently updated pull requests, releases, and the commits on the default branch that the trunk does not have, each with a status and a risk-tier hint.
- `triage/reviewed.json`: what has been triaged (pull request heads, commit ids, release ids). A pull request whose head moved since then shows as updated.
- `triage/announced.json`: what the daily comment on the "Upstream triage" issue has already listed.
- `config.json`: the sources, the trunk, and the path rules for the risk-tier hint.

Plain `.jsonl` without LFS on purpose: appends and small rewrites delta-compress well in Git.

## How it runs

`.github/workflows/collect.yml` runs daily (and on demand): `scripts/collect.py` reads the GitHub GraphQL API (incremental from the newest stored record, `--backfill` for everything), then `scripts/inbox.py` clones the trunk, fetches each source's branch into it to see which commits and releases it already has, reads the trunk's decisions in `docs/UPSTREAM_PRS.md`, and writes `INBOX.md`. New or updated items are posted as a comment on the open issue labelled `tracking` titled "Upstream triage".

Locally (Python 3.9+, no dependencies; the token comes from `gh auth token`):

```sh
python scripts/collect.py
python scripts/inbox.py --ce ../ps3recomp-ce --ref sp00nznet=refs/remotes/sp00nz/master --ref soyjxck=refs/remotes/origin/master
```

## Status and tiers

| Status | Meaning |
|---|---|
| 🆕 new | not triaged |
| 🔁 updated | new commits since it was triaged |
| 👀 to evaluate | triaged, not decided |
| ✅ in trunk | merged into the trunk, or already contained in it |
| ➖ skipped | rejected, already covered, or closed upstream |

The tier is a hint from the files a change touches, using the risk tiers of the trunk's review skill (`.agents/skills/pr-review`): 0 docs/tests/CI, 1 other platforms, tools or lifter, 2 renderer/runtime, 3 values a title reads, 4 SPU/SPURS/threads. Triage decides the real tier from the diff.

Triage and porting rules are in [AGENTS.md](AGENTS.md).
