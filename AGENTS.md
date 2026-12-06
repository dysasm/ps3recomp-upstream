# AGENTS.md

This repository tells me what upstream ps3recomp has published that my trunk, [`dysasm/ps3recomp-ce`](https://github.com/dysasm/ps3recomp-ce), has not taken or triaged. Automation collects; agents triage when asked; nothing is ported without my say.

## Layout

- `data/`: raw archive written only by `scripts/collect.py`. Never edit by hand.
- `INBOX.md`: written only by `scripts/inbox.py`. Never edit by hand; change the scripts or `config.json` instead.
- Verdicts are not kept here: they live in the trunk's `docs/upstream/triage.jsonl`.
- No automatic issue comments: the daily workflow writes `INBOX.md` and its GitHub Actions step summary only.

## Triaging the inbox

When asked to triage:

1. Take the 🆕 and 🔁 items in `INBOX.md`. For each, read the whole diff (pull request) or the commit (and its neighbours: soyjxck's work comes as series of commits on `master`, often merged from topic branches; triage a series together).
2. Judge against the trunk, not upstream: the trunk rewrote large parts (SPURS, the draw engine, presenters, lwcond, the fragment decompiler). Note what already exists in the trunk, what conflicts, and what would need porting. When multiple tracked forks implement or fix the same feature or subsystem, compare them side by side, pick the cleaner and better-verified implementation, and record the others as `covered` (with the reason).
3. Give each item a value (what it fixes or speeds up, for which titles or platforms), a risk tier from the diff (the trunk's `.agents/skills/pr-review`; the inbox's tier is only a path-based hint) and an effort (merges cleanly, needs a port, needs a rewrite).
4. Record each verdict as one line in the trunk's `docs/upstream/triage.jsonl` (a pull request with the head it was judged at; a soyjxck series as one `series` line listing its commit ids; `candidate` with a rank, `evaluate`, `watching`, `merged`, `covered` or `rejected`), then run `python tools/upstream_queue.py` there so `QUEUE.md` and `log/` follow. The next daily run drops triaged items from `INBOX.md`.
5. Report a ranked list (value, tier, effort, recommendation). Porting starts only when I pick items.

## Porting

Porting happens in the trunk, one item or one series at a time, following the trunk's `AGENTS.md` and `.agents/skills/pr-review/SKILL.md`: the checks of the item's tier, RPCS3 measurement for anything a title reads, a mutation check of every new test, and an in-game check for tiers 3-4 before the port's submodule pointer moves.

## Source hygiene

Every tracked fork in `config.json` must earn its keep. If a tracked fork consistently produces low-value, unverified, or repeatedly rejected commits/PRs that add no real value even after correction, drop it from `config.json` (and remove it from the trunk's `README.md` dropdown) rather than spending triage time on noise.

## Style

One sentence or paragraph per line, no hard wraps. Public repository: no title names, title IDs, port-specific switches or personal paths.
