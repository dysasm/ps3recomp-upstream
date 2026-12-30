# Upstream inbox

What `sp00nznet/ps3recomp, soyjxck/ps3recomp, JonathanDC64/ps3recomp, tekulvw/ps3recomp, mario910/ps3recomp, Ariq139/ps3recomp` have that `dysasm/ps3recomp-ce` (at `59e4dda8`) has neither taken nor triaged. Generated daily by `scripts/inbox.py`; do not edit. Verdicts live in the trunk's `docs/upstream/triage.jsonl`, open work in its `docs/upstream/QUEUE.md`. Triage rules: [AGENTS.md](AGENTS.md).

🆕 new · 🔁 updated, closed, merged, or landed in trunk since its verdict. Tier: a hint from the files touched (0 docs/tests … 4 SPU/SPURS/threads; the trunk's `.agents/skills/pr-review` has the real tiers).

## sp00nznet/ps3recomp

### Pull requests: 12 to look at

Not listed: 620 in trunk, 148 closed upstream, untriaged, 96 triaged: merged, 35 triaged: covered, 8 triaged: rejected, 5 triaged: evaluate, 4 triaged: watching.

| | PR | Updated | Draft | Author | Title | Size | Tier |
|---|---|---|---|---|---|---|---|
| 🆕 new | [#980](https://github.com/sp00nznet/ps3recomp/pull/980) | 2026-12-29 |  | kannibalk1w1 | cellFs, sys_fs: replacement game files from a mods folder (PS3_MODS_ROOT) | +405/-0, 6 files | 3 values a title reads |
| 🆕 new | [#979](https://github.com/sp00nznet/ps3recomp/pull/979) | 2026-12-29 |  | kannibalk1w1 | cellPad (SDL): poll and rumble on an input thread | +331/-27, 9 files | 3 values a title reads |
| 🆕 new | [#978](https://github.com/sp00nznet/ps3recomp/pull/978) | 2026-12-29 |  | kannibalk1w1 | Vulkan and draw engine: less waiting and less CPU per draw (builds on #938) | +2587/-94, 25 files | 3 values a title reads |
| 🆕 new | [#977](https://github.com/sp00nznet/ps3recomp/pull/977) | 2026-12-29 |  | kannibalk1w1 | Draw engine: surface corners, per-channel clears, no adding onto last frame's picture | +2327/-62, 25 files | 3 values a title reads |
| 🔁 updated | [#938](https://github.com/sp00nznet/ps3recomp/pull/938) | 2026-12-29 |  | kannibalk1w1 | Vulkan: render scale 1-4x, GPU depth-as-colour, GPU surface copies, FXAA, and draw-engine… | +2013/-58, 24 files | 3 values a title reads |
| 🆕 new | [#976](https://github.com/sp00nznet/ps3recomp/pull/976) | 2026-12-29 |  | kannibalk1w1 | sceNpTrophy: host hook for unlocks, and the unlock time | +40/-0, 3 files | 3 values a title reads |
| 🆕 new | [#975](https://github.com/sp00nznet/ps3recomp/pull/975) | 2026-12-29 |  | kannibalk1w1 | ppu_lifter: vperm as a helper, two shuffles with SSSE3 | +76/-9, 2 files | 1 other platforms, tools or lifter |
| 🆕 new | [#974](https://github.com/sp00nznet/ps3recomp/pull/974) | 2026-12-27 |  | manueltarouca | Template frame clock: present each flip once | +65/-1, 2 files | 0 docs/tests/CI |
| 🔁 updated | [#884](https://github.com/sp00nznet/ps3recomp/pull/884) | 2026-12-13 |  | xuxinsss | SPURS: keep event bindings tied to the attached queue incarnation | +3419/-322, 48 files | 4 SPU/SPURS/threads |
| 🔁 updated | [#883](https://github.com/sp00nznet/ps3recomp/pull/883) | 2026-12-13 |  | xuxinsss | SPURS: route user events by their captured instance owner | +2972/-318, 40 files | 4 SPU/SPURS/threads |
| 🔁 updated | [#786](https://github.com/sp00nznet/ps3recomp/pull/786) | 2026-12-13 |  | xuxinsss | spurs: implement Task2 creation, join, and taskset teardown | +2024/-189, 22 files | 4 SPU/SPURS/threads |
| 🔁 updated | [#887](https://github.com/sp00nznet/ps3recomp/pull/887) | 2026-12-13 |  | xuxinsss | D3D12: refresh sampled current-depth snapshots before drawing | +635/-132, 12 files | 1 other platforms, tools or lifter |

### Releases: 0 to look at

Not listed: 11 in trunk.

### Commits on `master` not in the trunk: 0 to look at

Not listed: none; 0 merge commits.

## soyjxck/ps3recomp

### Pull requests: 0 to look at

Not listed: 15 closed upstream, untriaged, 1 triaged: covered, 1 in trunk.

### Releases: 0 to look at

Not listed: none.

### Commits on `master` not in the trunk: 1 to look at

Not listed: 111 triaged: merged, 84 triaged: rejected, 65 triaged: evaluate, 6 triaged: covered; 34 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`2335d5c8`](https://github.com/soyjxck/ps3recomp/commit/2335d5c84fc86557adbf16ac5af05b91788460d9) | 2026-12-19 | Reduce enemy interpolation artifacts and support FSR frame generation… | 60 | 2 renderer/runtime |

## JonathanDC64/ps3recomp (since 2026-11-21)

### Releases: 4 to look at

Not listed: none.

| | Tag | Date | Name |
|---|---|---|---|
| 🆕 new | [des-0.14.0-13](https://github.com/JonathanDC64/ps3recomp/releases/tag/des-0.14.0-13) | 2026-12-16 | ps3recomp des-0.14.0-13 |
| 🆕 new | [des-0.14.0-12](https://github.com/JonathanDC64/ps3recomp/releases/tag/des-0.14.0-12) | 2026-12-13 | ps3recomp des-0.14.0-12 |
| 🆕 new | [des-0.14.0-11](https://github.com/JonathanDC64/ps3recomp/releases/tag/des-0.14.0-11) | 2026-11-28 | ps3recomp des-0.14.0-11 |
| 🆕 new | [des-0.14.0-10](https://github.com/JonathanDC64/ps3recomp/releases/tag/des-0.14.0-10) | 2026-11-26 | ps3recomp des-0.14.0-10 |

### Commits on `master` not in the trunk: 0 to look at

Not listed: 337 triaged: rejected, 8 triaged: merged, 5 triaged: evaluate, 4 triaged: covered; 172 merge commits.

## tekulvw/ps3recomp (since 2026-11-21)

### Releases: 0 to look at

Not listed: none.

### Commits on `main` not in the trunk: 3 to look at

Not listed: 75 triaged: covered, 30 triaged: rejected, 18 triaged: merged, 1 triaged: evaluate; 103 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`c9f8c386`](https://github.com/tekulvw/ps3recomp/commit/c9f8c386f3db551d4c10d4209e74779d0106e265) | 2026-12-28 | fix(rsx): do not store an old depth target over compressed textures | 5 | 2 renderer/runtime |
| 🆕 new | [`0b68a8ac`](https://github.com/tekulvw/ps3recomp/commit/0b68a8ac137378e0e35921664862278adfe57397) | 2026-12-26 | fix(vulkan): show the picture undistorted in windows of another shape | 7 | 1 other platforms, tools or lifter |
| 🆕 new | [`26f2865a`](https://github.com/tekulvw/ps3recomp/commit/26f2865a1e4d912c0510b50446ad25173663e0e0) | 2026-12-26 | fix(vulkan): keep the display rate and settle resizes on Wayland | 5 | 2 renderer/runtime |

## mario910/ps3recomp (since 2026-11-21)

### Releases: 0 to look at

Not listed: none.

### Commits on `master` not in the trunk: 1 to look at

Not listed: 38 triaged: covered, 2 triaged: rejected, 2 triaged: merged; 2 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`cc4a121a`](https://github.com/mario910/ps3recomp/commit/cc4a121af309f7351427ddd7c6945d90b879b656) | 2026-12-05 | Keep SPURS job chains active across pending passes | 2 | 4 SPU/SPURS/threads |

## Ariq139/ps3recomp (since 2026-11-21)

### Releases: 0 to look at

Not listed: none.

### Commits on `master` not in the trunk: 1 to look at

Not listed: 430 triaged: rejected, 16 triaged: merged, 5 triaged: evaluate, 2 triaged: covered; 111 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`bf8ca33b`](https://github.com/Ariq139/ps3recomp/commit/bf8ca33b989a8da8e728a42acbde758dfaa82a32) | 2026-12-14 | Document Batch 16 staged native runtime integration and validation li… | 1 | 0 docs/tests/CI |
