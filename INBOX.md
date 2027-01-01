# Upstream inbox

What `sp00nznet/ps3recomp, soyjxck/ps3recomp, JonathanDC64/ps3recomp, tekulvw/ps3recomp, mario910/ps3recomp, Ariq139/ps3recomp` have that `dysasm/ps3recomp-ce` (at `59e4dda8`) has neither taken nor triaged. Generated daily by `scripts/inbox.py`; do not edit. Verdicts live in the trunk's `docs/upstream/triage.jsonl`, open work in its `docs/upstream/QUEUE.md`. Triage rules: [AGENTS.md](AGENTS.md).

🆕 new · 🔁 updated, closed, merged, or landed in trunk since its verdict. Tier: a hint from the files touched (0 docs/tests … 4 SPU/SPURS/threads; the trunk's `.agents/skills/pr-review` has the real tiers).

## sp00nznet/ps3recomp

### Pull requests: 15 to look at

Not listed: 620 in trunk, 148 closed upstream, untriaged, 96 triaged: merged, 35 triaged: covered, 8 triaged: rejected, 5 triaged: evaluate, 4 triaged: watching.

| | PR | Updated | Draft | Author | Title | Size | Tier |
|---|---|---|---|---|---|---|---|
| 🆕 new | [#983](https://github.com/sp00nznet/ps3recomp/pull/983) | 2027-01-01 |  | sp00nznet | v0.22.0: unify 67 open PRs | +18469/-1889, 218 files | 4 SPU/SPURS/threads (files truncated) |
| 🆕 new | [#982](https://github.com/sp00nznet/ps3recomp/pull/982) | 2026-12-31 |  | kannibalk1w1 | cellPad: rumble strength setting (PS3RECOMP_PAD_RUMBLE) | +38/-2, 2 files | 3 values a title reads |
| 🆕 new | [#981](https://github.com/sp00nznet/ps3recomp/pull/981) | 2026-12-31 |  | kannibalk1w1 | Vulkan and draw engine: no GPU wait at a frame's end, shared soft-particle depth (builds … | +2839/-134, 28 files | 3 values a title reads |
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

### Releases: 1 to look at

Not listed: 11 in trunk.

| | Tag | Date | Name |
|---|---|---|---|
| 🆕 new | [v0.21.0](https://github.com/sp00nznet/ps3recomp/releases/tag/v0.21.0) | 2027-01-01 | v0.21.0 — "Forty-Four" |

### Commits on `master` not in the trunk: 31 to look at

Not listed: none; 45 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`af9fe0f9`](https://github.com/sp00nznet/ps3recomp/commit/af9fe0f94f0880bd6a5f168d011d075d8016258a) | 2027-01-01 | README: v0.21.0 notes, drop a claim about the held PRs | 1 | 0 docs/tests/CI |
| 🆕 new | [`feb407b7`](https://github.com/sp00nznet/ps3recomp/commit/feb407b77099b3f5ca1a3b07b3127e0f1109b55d) | 2027-01-01 | release.yml: install glslang before the tool tests | 1 | 0 docs/tests/CI |
| 🆕 new | [`73a7686d`](https://github.com/sp00nznet/ps3recomp/commit/73a7686da684051338252f0bbff151c2bd18402b) | 2027-01-01 | tests: gate the job-chain claim-order check on events, not sleeps | 1 | 0 docs/tests/CI |
| 🆕 new | [`759475f3`](https://github.com/sp00nznet/ps3recomp/commit/759475f3863f7286c546f19740f8896d588b1226) | 2027-01-01 | tests: give the PRX stack-argument fixture the two symbols the call t… | 1 | 0 docs/tests/CI |
| 🆕 new | [`12cba1ab`](https://github.com/sp00nznet/ps3recomp/commit/12cba1abde54b07a7415eb254620b341b3b23d46) | 2026-12-07 | CMake: project version 0.21.0 | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`6391b08e`](https://github.com/sp00nznet/ps3recomp/commit/6391b08ee16e68aacb6538632b8e8ac2999280a4) | 2026-12-07 | v0.21.0 docs: drop #833, #857, #858 (pulled after the gate A/B) | 2 | 0 docs/tests/CI |
| 🆕 new | [`5ab27e0c`](https://github.com/sp00nznet/ps3recomp/commit/5ab27e0c62d4ab950cb87be513cf306ab885a972) | 2026-12-07 | CONTRIBUTORS: #823 is fully fixed by #844 + #852 | 1 | 0 docs/tests/CI |
| 🆕 new | [`cd0601e7`](https://github.com/sp00nznet/ps3recomp/commit/cd0601e77e5c5124f41abd6781ff1999f3ce13fb) | 2026-12-07 | v0.21.0: changelog, contributor credits, community ports (#849) | 2 | 0 docs/tests/CI |
| 🆕 new | [`624ef00e`](https://github.com/sp00nznet/ps3recomp/commit/624ef00e3151e8744c111a40fa3df1bf9976748c) | 2026-12-07 | CI: run #716's spu_shufb test (SSE4.1 on Linux, NEON on macOS) | 2 | 0 docs/tests/CI |
| 🆕 new | [`ffd8b820`](https://github.com/sp00nznet/ps3recomp/commit/ffd8b82057171c8402e034fd284b7896ab4308b0) | 2026-11-29 | video/metal: add persistent MTLBinaryArchive pipeline cache and PS3RE… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`0efb556e`](https://github.com/sp00nznet/ps3recomp/commit/0efb556e983d0a8ad66c227b43e42108f6b67c4f) | 2026-11-28 | D3D12: expand non-indexed guest points with selected sprite coordinates | 9 | 2 renderer/runtime |
| 🆕 new | [`324f3a50`](https://github.com/sp00nznet/ps3recomp/commit/324f3a5016e0a3d3127afc479e6ea3352fba0c5b) | 2026-11-28 | Vulkan: honor guest point size and selected sprite coordinates | 11 | 2 renderer/runtime |
| 🆕 new | [`a184a226`](https://github.com/sp00nznet/ps3recomp/commit/a184a226be42baf937bf3a288e14b859e1ecf8d9) | 2026-11-28 | Keep PPU priority fixture guard pages inside owned guest memory | 2 | 0 docs/tests/CI |
| 🆕 new | [`3d12040f`](https://github.com/sp00nznet/ps3recomp/commit/3d12040f947295d5398ac589c72482c19c3ebb24) | 2026-11-28 | Test PPU priority-start exit decisions independently of host latency | 3 | 0 docs/tests/CI |
| 🆕 new | [`655e3c96`](https://github.com/sp00nznet/ps3recomp/commit/655e3c96049df8e3ab31613ec3326dcdfb5b88f8) | 2026-11-28 | Publish PM benchmark hop completion before waking the next worker | 4 | 0 docs/tests/CI |
| 🆕 new | [`ed36548e`](https://github.com/sp00nznet/ps3recomp/commit/ed36548eb7da012232e139a01136b72d23f01716) | 2026-11-26 | lv2 sync: look up the per-call diagnostic switches once | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`bb0b7532`](https://github.com/sp00nznet/ps3recomp/commit/bb0b7532ba414304e226c415a64d5f98266f047c) | 2026-11-25 | cellSaveData: ListSave2/ListLoad2 callbacks, AutoSave2, EnableOverlay | 4 | 3 values a title reads |
| 🆕 new | [`f212bdb9`](https://github.com/sp00nznet/ps3recomp/commit/f212bdb909e4973c871bd6680418f6bb3dff291f) | 2026-11-25 | cellMsgDialog: progress-bar calls check the open dialog and its bars | 3 | 3 values a title reads |
| 🆕 new | [`04c1ac1b`](https://github.com/sp00nznet/ps3recomp/commit/04c1ac1b9abe08222a4f6504907d271de8a7b62f) | 2026-11-25 | cellKb/cellMouse: SDK device maximum, untouched buffers, 6-byte mouse… | 6 | 3 values a title reads |
| 🆕 new | [`9072e1f0`](https://github.com/sp00nznet/ps3recomp/commit/9072e1f02d04c16e5c98efc509c97fd066451b6a) | 2026-11-25 | Differential firmware call trace: PS3_CALLTRACE and tools/hle_diff.py | 16 | 3 values a title reads |
| 🆕 new | [`650728f7`](https://github.com/sp00nznet/ps3recomp/commit/650728f7dc7646aa4e7d9040491429e3fc86f87f) | 2026-11-25 | cellL10n: the converters work on big-endian guest memory | 4 | 3 values a title reads |
| 🆕 new | [`cb5b3503`](https://github.com/sp00nznet/ps3recomp/commit/cb5b35033e6b42e13a3b89c1ea19a35d0e96135a) | 2026-11-25 | cellRtc AddYears/AddMonths, export/import callbacks, cellSheap: guest… | 8 | 3 values a title reads |
| 🆕 new | [`03b42b92`](https://github.com/sp00nznet/ps3recomp/commit/03b42b92cada872a0b25621e5e4f3a7c9498ed43) | 2026-11-25 | cellSync2, cellDaisy, cellUserInfo: guest layouts, byte order, callbacks | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`6ef26906`](https://github.com/sp00nznet/ps3recomp/commit/6ef26906c37536fc5b54b8ed4e5981f6285dff93) | 2026-11-25 | cellGifDec/cellJpgDec: read the source and params at the guest offsets | 6 | 3 values a title reads |
| 🆕 new | [`24a5bbee`](https://github.com/sp00nznet/ps3recomp/commit/24a5bbee3761d241399b6ecd5b35b683b1882b25) | 2026-11-25 | Module error codes: the bases the console's own modules use | 50 | 4 SPU/SPURS/threads |
| 🆕 new | [`6a532602`](https://github.com/sp00nznet/ps3recomp/commit/6a5326026c2ed0b8e60efcc0f1c20a4c517af77d) | 2026-11-22 | test_spurs_jobchain_parallel: define g_rsx_main_release_hook (#729) | 1 | 0 docs/tests/CI |
| 🆕 new | [`934f4790`](https://github.com/sp00nznet/ps3recomp/commit/934f4790d53d77617d9bbe16e272edce8a950f44) | 2026-11-22 | cellSpurs: run a job chain's jobs in parallel up to maxContention (SP… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`53f1dfbd`](https://github.com/sp00nznet/ps3recomp/commit/53f1dfbd7ffcbb8fb626b17ed1d913db3b16fe42) | 2026-11-22 | rsx draw engine: a converted-vertex cache; a repeated draw is not fet… | 11 | 2 renderer/runtime |
| 🆕 new | [`6408e7c0`](https://github.com/sp00nznet/ps3recomp/commit/6408e7c08cfc8b0cdc02ee1ae624114fec132753) | 2026-11-22 | lwcond_real: keep the tombstone apart from guest address 0xFFFFFFFF o… | 1 | 2 renderer/runtime |
| 🆕 new | [`ffd45485`](https://github.com/sp00nznet/ps3recomp/commit/ffd454852e65cf04ee5eb5da4cc4b5397b8ef9cf) | 2026-11-22 | sysprx: real sys_lwcond and sys_lwmutex_destroy behind PS3_LWCOND_REAL=1 | 6 | 2 renderer/runtime |
| 🆕 new | [`343c8bd9`](https://github.com/sp00nznet/ps3recomp/commit/343c8bd9212fc6d40374fcd84dea0b03bd02d09a) | 2026-11-22 | ppu_lifter: PPU float results that match the console (#823) | 3 | 1 other platforms, tools or lifter |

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
