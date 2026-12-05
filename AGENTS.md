# AGENTS.md

This repository tells me what upstream ps3recomp has published that my trunk, [`dysasm/ps3recomp-ce`](https://github.com/dysasm/ps3recomp-ce), has not taken or triaged. Automation collects; agents triage when asked; nothing is ported without my say.

## Layout

- `data/`: raw archive written only by `scripts/collect.py`. Never edit by hand.
- `INBOX.md`: written only by `scripts/inbox.py`. Never edit by hand; change the scripts or `config.json` instead.
- `triage/reviewed.json`: the only file triage edits by hand (with the trunk's `docs/UPSTREAM_PRS.md`).
- `triage/announced.json`: written by `scripts/inbox.py --new` for the daily issue comment.

## Triaging the inbox

When asked to triage:

1. Take the 🆕 and 🔁 items in `INBOX.md`. For each, read the whole diff (pull request) or the commit (and its neighbours: soyjxck's work comes as series of commits on `master`, often merged from topic branches; triage a series together).
2. Judge against the trunk, not upstream: the trunk rewrote large parts (SPURS, the draw engine, presenters, lwcond, the fragment decompiler). Note what already exists in the trunk, what conflicts, and what would need porting.
3. Give each item a value (what it fixes or speeds up, for which titles or platforms), a risk tier from the diff (the trunk's `.agents/skills/pr-review`; the inbox's tier is only a path-based hint) and an effort (merges cleanly, needs a port, needs a rewrite).
4. Record the decision for sp00nznet pull requests in the trunk's `docs/UPSTREAM_PRS.md` (Merged / Rejected / Already covered / To evaluate, one-line reason), and add the item to `triage/reviewed.json` (pull request id with its current head, commit id, or release id) in the same change.
5. Report a ranked list (value, tier, effort, recommendation). Porting starts only when I pick items.

## Porting

Porting happens in the trunk, one item or one series at a time, following the trunk's `AGENTS.md` and `.agents/skills/pr-review/SKILL.md`: the checks of the item's tier, RPCS3 measurement for anything a title reads, a mutation check of every new test, and an in-game check for tiers 3-4 before the port's submodule pointer moves.

## Style

One sentence or paragraph per line, no hard wraps. Public repository: no title names, title IDs, port-specific switches or personal paths.
