# Upstream inbox

What `sp00nznet/ps3recomp, soyjxck/ps3recomp, JonathanDC64/ps3recomp, tekulvw/ps3recomp, mario910/ps3recomp, Ariq139/ps3recomp` have that `dysasm/ps3recomp-ce` (at `59e4dda8`) has neither taken nor triaged. Generated daily by `scripts/inbox.py`; do not edit. Verdicts live in the trunk's `docs/upstream/triage.jsonl`, open work in its `docs/upstream/QUEUE.md`. Triage rules: [AGENTS.md](AGENTS.md).

🆕 new · 🔁 updated, closed, merged, or landed in trunk since its verdict. Tier: a hint from the files touched (0 docs/tests … 4 SPU/SPURS/threads; the trunk's `.agents/skills/pr-review` has the real tiers).

## sp00nznet/ps3recomp

### Pull requests: 15 to look at

Not listed: 620 in trunk, 164 closed upstream, untriaged, 96 triaged: merged, 35 triaged: covered, 9 triaged: rejected, 4 triaged: evaluate, 3 triaged: watching.

| | PR | Updated | Draft | Author | Title | Size | Tier |
|---|---|---|---|---|---|---|---|
| 🆕 new | [#998](https://github.com/sp00nznet/ps3recomp/pull/998) | 2027-01-02 |  | sp00nznet | v0.23.0: fifteen PRs, and Twisted Metal plays on Windows | +7022/-999, 72 files | 4 SPU/SPURS/threads |
| 🆕 new | [#990](https://github.com/sp00nznet/ps3recomp/pull/990) | 2027-01-01 |  | kannibalk1w1 | RSX draw engine: a depth-only pass does not claim a real surface | +60/-8, 2 files | 2 renderer/runtime |
| 🔁 updated | [#938](https://github.com/sp00nznet/ps3recomp/pull/938) | 2027-01-01 |  | kannibalk1w1 | Vulkan: render scale 1-4x, GPU depth-as-colour, GPU surface copies, FXAA, and draw-engine… | +2013/-58, 24 files | 3 values a title reads |
| 🆕 new | [#988](https://github.com/sp00nznet/ps3recomp/pull/988) | 2027-01-01 |  | kannibalk1w1 | Vulkan: optional FXAA on the display image | +820/-2, 6 files | 2 renderer/runtime |
| 🆕 new | [#987](https://github.com/sp00nznet/ps3recomp/pull/987) | 2027-01-01 |  | kannibalk1w1 | Draw engine: honour the surface clip origin | +102/-10, 2 files | 2 renderer/runtime |
| 🆕 new | [#986](https://github.com/sp00nznet/ps3recomp/pull/986) | 2027-01-01 |  | kannibalk1w1 | Vulkan: less work per draw (constants by row, shared descriptor sets) | +352/-74, 6 files | 2 renderer/runtime |
| 🆕 new | [#985](https://github.com/sp00nznet/ps3recomp/pull/985) | 2027-01-01 |  | kannibalk1w1 | Vulkan: converted-vertex cache (the four optional backend entries) | +283/-10, 4 files | 1 other platforms, tools or lifter |
| 🔁 merged upstream | [#786](https://github.com/sp00nznet/ps3recomp/pull/786) | 2027-01-01 |  | xuxinsss | spurs: implement Task2 creation, join, and taskset teardown | +2024/-189, 22 files | 4 SPU/SPURS/threads |
| 🔁 merged upstream | [#848](https://github.com/sp00nznet/ps3recomp/pull/848) | 2027-01-01 | draft | pclapida | spurs: pass a task's taskset and id to its dispatch, not through globals | +41/-9, 3 files | 4 SPU/SPURS/threads |
| 🔁 merged upstream | [#941](https://github.com/sp00nznet/ps3recomp/pull/941) | 2027-01-01 |  | arithon-f | video/metal: pump AppKit events on main thread instead of dispatch_sync | +14/-8, 2 files | 1 other platforms, tools or lifter |
| 🆕 new | [#981](https://github.com/sp00nznet/ps3recomp/pull/981) | 2026-12-31 |  | kannibalk1w1 | Vulkan and draw engine: no GPU wait at a frame's end, shared soft-particle depth (builds … | +2839/-134, 28 files | 3 values a title reads |
| 🆕 new | [#978](https://github.com/sp00nznet/ps3recomp/pull/978) | 2026-12-29 |  | kannibalk1w1 | Vulkan and draw engine: less waiting and less CPU per draw (builds on #938) | +2587/-94, 25 files | 3 values a title reads |
| 🆕 new | [#977](https://github.com/sp00nznet/ps3recomp/pull/977) | 2026-12-29 |  | kannibalk1w1 | Draw engine: surface corners, per-channel clears, no adding onto last frame's picture | +2327/-62, 25 files | 3 values a title reads |
| 🔁 updated | [#884](https://github.com/sp00nznet/ps3recomp/pull/884) | 2026-12-13 |  | xuxinsss | SPURS: keep event bindings tied to the attached queue incarnation | +3419/-322, 48 files | 4 SPU/SPURS/threads |
| 🔁 updated | [#883](https://github.com/sp00nznet/ps3recomp/pull/883) | 2026-12-13 |  | xuxinsss | SPURS: route user events by their captured instance owner | +2972/-318, 40 files | 4 SPU/SPURS/threads |

### Releases: 2 to look at

Not listed: 11 in trunk.

| | Tag | Date | Name |
|---|---|---|---|
| 🆕 new | [v0.22.0](https://github.com/sp00nznet/ps3recomp/releases/tag/v0.22.0) | 2027-01-01 | v0.22.0 — "Sixty-Seven" |
| 🆕 new | [v0.21.0](https://github.com/sp00nznet/ps3recomp/releases/tag/v0.21.0) | 2027-01-01 | v0.21.0 — "Forty-Four" |

### Commits on `master` not in the trunk: 163 to look at

Not listed: none; 128 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`d62860b7`](https://github.com/sp00nznet/ps3recomp/commit/d62860b79f47d9245d990d866db9fe7006da0adf) | 2027-01-01 | spu_lifter: --local-regs keeps a loop's registers in C locals | 6 | 1 other platforms, tools or lifter |
| 🆕 new | [`ece5a573`](https://github.com/sp00nznet/ps3recomp/commit/ece5a57325c30004454bfd8976bf5975ed3f5551) | 2027-01-01 | SPU on x86: shorter compares and conversions, and a build that inline… | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`11025042`](https://github.com/sp00nznet/ps3recomp/commit/11025042fc8f1ecd7a0a55ed623091d5b31e8218) | 2027-01-01 | D3D12 live renderer: the draw engine's faster vertex fetch and textur… | 1 | 2 renderer/runtime |
| 🆕 new | [`fb283d9c`](https://github.com/sp00nznet/ps3recomp/commit/fb283d9c25b4c33b7a18fa6ed6c326d276f043c6) | 2027-01-01 | SPU lift: read jump tables to their end, not 32 entries | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`baed2e92`](https://github.com/sp00nznet/ps3recomp/commit/baed2e92b8e9d1994d67bd38ca181eb8368315ae) | 2027-01-01 | SPU: an acknowledged stall event no longer interrupts twice | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`f5b04ce7`](https://github.com/sp00nznet/ps3recomp/commit/f5b04ce791ef1cdb806a7c55f8fceb224c78c5bd) | 2027-01-01 | SPU lift: functions behind a short vtable, and --return-entries with … | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`b18d812a`](https://github.com/sp00nznet/ps3recomp/commit/b18d812ad6a594a25265c9099614c9d1974968a2) | 2027-01-01 | SPU_FLOAT_RZ on x86: one host instruction an op, SSE4.1 too, right on… | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`8ecbe86b`](https://github.com/sp00nznet/ps3recomp/commit/8ecbe86b2c288c5726fff17e0d30d887dcae1bda) | 2027-01-01 | spu_helpers: SSE4.1 forms of the quadword bit shifts | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`9e0b3ef4`](https://github.com/sp00nznet/ps3recomp/commit/9e0b3ef4656419d02616db7a9565159a5e7ba4b4) | 2027-01-01 | SPU: leaner native fm/fma forms; SPU_COH_STATS for the notify walk | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`4a134ccf`](https://github.com/sp00nznet/ps3recomp/commit/4a134ccf1373ccb7c42a4afe1ae7afb109114b6b) | 2027-01-01 | SPU: single precision on x86 in MXCSR's round-toward-zero mode; shufb… | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`ea205b25`](https://github.com/sp00nznet/ps3recomp/commit/ea205b253229c4eb374f4d2d146ae4b7bbfaad5a) | 2027-01-01 | build_spu_workloads: --merge-chunks with --images no longer crashes | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`e33b50e0`](https://github.com/sp00nznet/ps3recomp/commit/e33b50e084adb9be87b3c9a42da79f708e3dcaf3) | 2027-01-01 | extract_spu_images: raw SPURS jobs too, as ELFs the rest of the pipel… | 4 | 1 other platforms, tools or lifter |
| 🆕 new | [`9c40e90b`](https://github.com/sp00nznet/ps3recomp/commit/9c40e90b5e8212ac83a3e763bc7673fc451054c6) | 2027-01-01 | ppu_lifter: say so when --code-end drops calls to functions past it | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`97549c30`](https://github.com/sp00nznet/ps3recomp/commit/97549c302cf71fa856dcb224358440fcf07bcccd) | 2027-01-01 | cellGcm: GCM_SEMA_ACQUIRE_MS bounds each wait, not the whole run of them | 3 | 3 values a title reads |
| 🆕 new | [`f0f0827e`](https://github.com/sp00nznet/ps3recomp/commit/f0f0827ef986c6f9a59f8d82ab6f98a67a06d130) | 2027-01-01 | Save data: a callback's "no data" comes back as ERROR_CBRESULT | 5 | 3 values a title reads |
| 🆕 new | [`6676c5c5`](https://github.com/sp00nznet/ps3recomp/commit/6676c5c54a96693c0da8d57a9d8f99fbbdf00074) | 2027-01-01 | Display modes end at 720p; a 1080p display buffer no longer loses the… | 5 | 2 renderer/runtime |
| 🆕 new | [`d9436d90`](https://github.com/sp00nznet/ps3recomp/commit/d9436d907ddc679cdf0132749af7a015dd8911de) | 2027-01-01 | README: where Tornado Outbreak is now | 1 | 0 docs/tests/CI |
| 🆕 new | [`6945cca4`](https://github.com/sp00nznet/ps3recomp/commit/6945cca4af7aaf68072f1ce47a084bf9115cbc8c) | 2027-01-01 | Vulkan: consecutive batched draws into the same targets share a rende… | 4 | 1 other platforms, tools or lifter |
| 🆕 new | [`cc3f1421`](https://github.com/sp00nznet/ps3recomp/commit/cc3f1421f63fec87c66ad0ab8eee9088c09bb087) | 2027-01-01 | SPURS job chains: fetch the command behind a job before the job runs | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`57f10ed0`](https://github.com/sp00nznet/ps3recomp/commit/57f10ed0c62c51df2c061958a1824ef44de8cee6) | 2027-01-01 | Changelog: job chain events, shrunken display copies, all-zero constants | 1 | 0 docs/tests/CI |
| 🆕 new | [`0bbd9f5e`](https://github.com/sp00nznet/ps3recomp/commit/0bbd9f5e436741593e8da42f1313642cb302851c) | 2027-01-01 | RSX: an all-zero vertex constant is a value, not "never written" | 5 | 2 renderer/runtime |
| 🆕 new | [`2a5b4571`](https://github.com/sp00nznet/ps3recomp/commit/2a5b45711bb5f929de911aa2af5572c6d69300a9) | 2027-01-01 | Draw engine: a flip to a shrunken copy shows the surface it was made … | 2 | 2 renderer/runtime |
| 🆕 new | [`6135b35f`](https://github.com/sp00nznet/ps3recomp/commit/6135b35f07ab5245c5ec37f926d10504cc1aae2e) | 2027-01-01 | SPURS job chains: no completion event of our own when the job sends one | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`7974475d`](https://github.com/sp00nznet/ps3recomp/commit/7974475d2c5c72ad4974847523ea2b271e7f56cd) | 2027-01-01 | Regenerate the diagnostics index | 1 | 0 docs/tests/CI |
| 🆕 new | [`190be7cf`](https://github.com/sp00nznet/ps3recomp/commit/190be7cf0f855fd6c795405ba950bdf9ec915e85) | 2027-01-01 | Changelog: SPURS wake-up, calls from instruction patches, #950 | 1 | 0 docs/tests/CI |
| 🆕 new | [`83179a4a`](https://github.com/sp00nznet/ps3recomp/commit/83179a4a7abb173b775adb4f9ff10f030b2d2210) | 2027-01-01 | ppu_lifter: --insn-patches can call a port's function | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`ea18fa3b`](https://github.com/sp00nznet/ps3recomp/commit/ea18fa3b1a7cba950f12e7e69b8320626284c181) | 2027-01-01 | SPURS: a request cannot slip past the coordinator as it falls asleep | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`53ffe68d`](https://github.com/sp00nznet/ps3recomp/commit/53ffe68d573ef54f8d8e4ecc7fa7f1542974a25b) | 2027-01-01 | GCM FIFO: wait for a hole in a command list | 3 | 3 values a title reads |
| 🆕 new | [`c53c1841`](https://github.com/sp00nznet/ps3recomp/commit/c53c18418d27d0cd7df27c1ea9cc9a02f3dadaa8) | 2027-01-01 | PAD_FILE: four more numbers set the sticks | 3 | 3 values a title reads |
| 🆕 new | [`cbb3a087`](https://github.com/sp00nznet/ps3recomp/commit/cbb3a087f8df0974321d2a672dcf2a1e96b89511) | 2027-01-01 | v0.22.0: changelog, version, #862 credited | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`b24b405f`](https://github.com/sp00nznet/ps3recomp/commit/b24b405f0e42175514537355de6418fbd1a6b8f5) | 2027-01-01 | Vulkan: show the lines the video mode has | 6 | 2 renderer/runtime |
| 🆕 new | [`ee188211`](https://github.com/sp00nznet/ps3recomp/commit/ee18821112b3db876b3f7443111abac06b3b7ba6) | 2027-01-01 | SPU_PRINTF_TEXT=1: print what an SPU program passes to spu_printf | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`47b9edb6`](https://github.com/sp00nznet/ps3recomp/commit/47b9edb6c70917572fd72e8ffa3c6e5b21396883) | 2027-01-01 | Vulkan: a sampler for every state, and the guest's border colours | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`5b1db71b`](https://github.com/sp00nznet/ps3recomp/commit/5b1db71b8c8e1e7da005018e296e4c6bc5d27f2c) | 2027-01-01 | RSX pass capture: the draw log names programs, streams, indices, samp… | 1 | 2 renderer/runtime |
| 🆕 new | [`840fb8bd`](https://github.com/sp00nznet/ps3recomp/commit/840fb8bdfce0dfbfbb5873e5e241bc7d5ef336c7) | 2027-01-01 | GCM: an IO offset keeps only the bits the RSX's IO window has | 2 | 3 values a title reads |
| 🆕 new | [`114caa91`](https://github.com/sp00nznet/ps3recomp/commit/114caa91b124b7b2ce05fb69f29e9b9684e56507) | 2027-01-01 | CONTRIBUTORS: djrobson5's #815, pclapida's #848, xuxinsss's #786 | 1 | 0 docs/tests/CI |
| 🆕 new | [`4c18f58c`](https://github.com/sp00nznet/ps3recomp/commit/4c18f58c7c04845331cb2d8a5e61ecfb7e340bf0) | 2027-01-01 | GCM: subchannel 1 is the memory copy engine (NV0039), and it copies | 10 | 3 values a title reads |
| 🆕 new | [`fa738ac8`](https://github.com/sp00nznet/ps3recomp/commit/fa738ac884731e46b2b6b4bceed9f981c1ffe321) | 2027-01-01 | Textures: every mip level of a linear texture has the same pitch | 5 | 2 renderer/runtime |
| 🆕 new | [`18fa46c3`](https://github.com/sp00nznet/ps3recomp/commit/18fa46c3da374df7fb7c878214698027bb252495) | 2027-01-01 | Draw engine: polygon offset's constant part goes into the depth trans… | 5 | 2 renderer/runtime |
| 🆕 new | [`763e556c`](https://github.com/sp00nznet/ps3recomp/commit/763e556cc484ea182a2d2d51a67b2b94ab515bf4) | 2027-01-01 | Draw engine: the pass capture logs each texture's mip count and pitch | 1 | 2 renderer/runtime |
| 🆕 new | [`a74aa725`](https://github.com/sp00nznet/ps3recomp/commit/a74aa725f42a8c6195fa80d4e6e358a655015219) | 2027-01-01 | CONTRIBUTORS: Dysasm's #858, and the issue it also fixes | 1 | 0 docs/tests/CI |
| 🆕 new | [`eaa832e3`](https://github.com/sp00nznet/ps3recomp/commit/eaa832e39d42783c657acad2fcb9453bf71b426e) | 2027-01-01 | spu_dma: name Starhawk's sleeping tasks for what they are | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`cf24df8f`](https://github.com/sp00nznet/ps3recomp/commit/cf24df8f80255a8ef75fe5703c38a383432c5ba6) | 2027-01-01 | Draw engine: a main-memory target reaches guest memory before its label | 3 | 3 values a title reads |
| 🆕 new | [`8fca6715`](https://github.com/sp00nznet/ps3recomp/commit/8fca671590144ad3737493bd0aced92d9977069b) | 2027-01-01 | CONTRIBUTORS: credit kannibalk1w1 for the three commits taken from #978 | 1 | 0 docs/tests/CI |
| 🆕 new | [`b78773ec`](https://github.com/sp00nznet/ps3recomp/commit/b78773ece5c6dc724399cc4313142d39ed7c336e) | 2027-01-01 | Draw engine: test the kept program analysis, and run the SSE4.1 verte… | 3 | 2 renderer/runtime |
| 🆕 new | [`8240562a`](https://github.com/sp00nznet/ps3recomp/commit/8240562a5bcc6725fc96815f6b998673337ca884) | 2027-01-01 | rsx: SSE4.1 vertex fetch for floats and bytes, cheaper texture check | 2 | 2 renderer/runtime |
| 🆕 new | [`2b4e5ac9`](https://github.com/sp00nznet/ps3recomp/commit/2b4e5ac9d1e7a404fb6b8e734dd2a1dbed02a64d) | 2027-01-01 | rsx fp decompiler: keep a program's analysis between draws | 2 | 2 renderer/runtime |
| 🆕 new | [`aff095da`](https://github.com/sp00nznet/ps3recomp/commit/aff095dab219ba414ba58d280d77393a75b83c3b) | 2027-01-01 | rsx: cheaper texture hash, vertex remap and frame dump | 3 | 2 renderer/runtime |
| 🆕 new | [`44d14f84`](https://github.com/sp00nznet/ps3recomp/commit/44d14f846a6842996f926b01db98155df8af9faf) | 2027-01-01 | SPU DMA watchdog: an SPU that sleeps between transfers is not stuck | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`45a87065`](https://github.com/sp00nznet/ps3recomp/commit/45a8706584390c5154da2149935332556ffd32c8) | 2027-01-01 | ppu_lifter: vector, byte-reversed and dcbz stores respect SPU reserva… | 3 | 2 renderer/runtime |
| 🆕 new | [`45de990a`](https://github.com/sp00nznet/ps3recomp/commit/45de990a87c8f23577231c45682f091e96453ef3) | 2027-01-01 | gen_diagnostics_index: write LF on Windows too | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`1357475b`](https://github.com/sp00nznet/ps3recomp/commit/1357475bbb4cd472935ab3f9f702e1cba5e373c3) | 2027-01-01 | cellKb, cellMsgDialog: cap log lines that Starhawk prints every frame | 2 | 3 values a title reads |
| 🆕 new | [`6dbec97b`](https://github.com/sp00nznet/ps3recomp/commit/6dbec97bdb1f791fa1bd6d6c77664066547d69b2) | 2027-01-01 | boot_main: present through Vulkan when the runtime was built with it | 1 | 0 docs/tests/CI |
| 🆕 new | [`22470367`](https://github.com/sp00nznet/ps3recomp/commit/2247036743f823c538579ab94d823f084f8635b6) | 2027-01-01 | CONTRIBUTORS: v0.22.0 | 1 | 0 docs/tests/CI |
| 🆕 new | [`9b5c74be`](https://github.com/sp00nznet/ps3recomp/commit/9b5c74be6bda0b3d92145c94a2e89f5704e2e48d) | 2027-01-01 | sys_ppu_thread: own the guest setjmp list it resets | 3 | 3 values a title reads |
| 🆕 new | [`25ce23df`](https://github.com/sp00nznet/ps3recomp/commit/25ce23dfd137105bd0e1ac087e3edc348c3693d4) | 2027-01-01 | ppu_lifter: a guest throw puts the runtime's bookkeeping back | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`8cc0d19a`](https://github.com/sp00nznet/ps3recomp/commit/8cc0d19a1a3d11abd17b5ac672f081f7f4c47c4a) | 2027-01-01 | tests: test_ppu_setjmp, the lift's guest setjmp and longjmp | 1 | 0 docs/tests/CI |
| 🆕 new | [`337cdd0d`](https://github.com/sp00nznet/ps3recomp/commit/337cdd0d18dc19b464096fcd3b265365f6aa5ba9) | 2027-01-01 | ppu: a guest longjmp lands in the frame of its setjmp | 5 | 3 values a title reads |
| 🆕 new | [`cd444ee3`](https://github.com/sp00nznet/ps3recomp/commit/cd444ee3c249afea71bf57af4334431bce029095) | 2027-01-01 | d3d12_precompile_cg: one vertex shader per program | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`8cb0d5dd`](https://github.com/sp00nznet/ps3recomp/commit/8cb0d5dd70ffaa8df49a5a4e3e221e01d1f0b3a8) | 2027-01-01 | SPURS: LFQueue pushes reach the SPU, and shared objects wake the righ… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`6fad30a0`](https://github.com/sp00nznet/ps3recomp/commit/6fad30a0d9cdd3d5529a17f4bf67055e4eb34e67) | 2027-01-01 | D3D12: test #960's view hints, move its field to the end of the record | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`cd3335fa`](https://github.com/sp00nznet/ps3recomp/commit/cd3335fa7de6b4890810839850d6f33e39dc1598) | 2027-01-01 | test_hle_float_abi: stub the two symbols ppu_hle.cpp gained | 1 | 0 docs/tests/CI |
| 🆕 new | [`26297ede`](https://github.com/sp00nznet/ps3recomp/commit/26297eded2708bbac209754816f1bd09da128ede) | 2027-01-01 | Fix up #786 after merging: no change for builds without Task2 | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`90b1f83c`](https://github.com/sp00nznet/ps3recomp/commit/90b1f83c820ecfd8c174c26b5eb25adfb069ca25) | 2027-01-01 | sceNpMatching2: check two lengths in ROOM_JOINED before reading them | 2 | 3 values a title reads |
| 🆕 new | [`d4423f5e`](https://github.com/sp00nznet/ps3recomp/commit/d4423f5ea7e8b318d78d5fe52903a11493f3c2b0) | 2027-01-01 | D3D12: fall back to level zero when a mip chain cannot be read | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`ee64e9f1`](https://github.com/sp00nznet/ps3recomp/commit/ee64e9f12d7685629c91864a609fbf9cee8282f7) | 2027-01-01 | psnr client: add its LICENSE, and name both projects in ONLINE.md | 3 | 3 values a title reads |
| 🆕 new | [`5f6b195d`](https://github.com/sp00nznet/ps3recomp/commit/5f6b195d94235cbadf81a0113cee5f128aa07118) | 2027-01-01 | GCM: make the fixed subchannel layout a run-time switch | 3 | 3 values a title reads |
| 🆕 new | [`56366b24`](https://github.com/sp00nznet/ps3recomp/commit/56366b241b1b37e0cb6e9056de0724a8b6df5cac) | 2027-01-01 | D3D12: keep #954's copies from replacing a target in use | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`34fd12f3`](https://github.com/sp00nznet/ps3recomp/commit/34fd12f384d52c29669a80b337eb94d06739b127) | 2027-01-01 | Fix up #905, #934, #942, #945 and #971 after merging | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`2e6f2434`](https://github.com/sp00nznet/ps3recomp/commit/2e6f243432b7bf3199035c41f5e1f13bce0c1dec) | 2027-01-01 | cellPad input thread: opt-in, and let a rumble run out | 2 | 3 values a title reads |
| 🆕 new | [`5d51c8a6`](https://github.com/sp00nznet/ps3recomp/commit/5d51c8a60b39a25b0d8187e014c3e0f6fa2c1db8) | 2027-01-01 | cellFs: rename and truncate where cellFsOpen wrote the file | 2 | 2 renderer/runtime |
| 🆕 new | [`526faa54`](https://github.com/sp00nznet/ps3recomp/commit/526faa549c2dc74578e7be186c9f375242d0825c) | 2027-01-01 | D3D12: test #933's helper with a program over 4096 bytes | 3 | 0 docs/tests/CI |
| 🆕 new | [`6ff85ed0`](https://github.com/sp00nznet/ps3recomp/commit/6ff85ed0d2d552918861368802f28f00410fae4b) | 2027-01-01 | D3D12: put #887's sampled-unit fields at the end of their structs | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`55e22827`](https://github.com/sp00nznet/ps3recomp/commit/55e22827481b056c75e671b1c6e52660a2d9c6ba) | 2027-01-01 | README: list @riverzhou's Initial D: Extreme Stage port (#935) | 1 | 0 docs/tests/CI |
| 🆕 new | [`249c34d2`](https://github.com/sp00nznet/ps3recomp/commit/249c34d2494b2e0eb9a105ae2481ff7aab976b81) | 2027-01-01 | Metal frame-rate test: wait for the title instead of for 1.2 s | 1 | 0 docs/tests/CI |
| 🆕 new | [`db97450b`](https://github.com/sp00nznet/ps3recomp/commit/db97450ba31373a33989f9262c568f10953cc82a) | 2027-01-01 | Run the audio ring test in CI | 1 | 0 docs/tests/CI |
| 🆕 new | [`6db00ce4`](https://github.com/sp00nznet/ps3recomp/commit/6db00ce4e0c231440f924d38ae13e942ad365c47) | 2027-01-01 | Free memory and page access rights: answer from the real state | 2 | 3 values a title reads |
| 🆕 new | [`fa92dfe0`](https://github.com/sp00nznet/ps3recomp/commit/fa92dfe031ddda15c54f70291d74e968aa8e5fdf) | 2027-01-01 | cellSpursRequestIdleSpu: refuse on an instance with 32 workloads | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`23901fec`](https://github.com/sp00nznet/ps3recomp/commit/23901fecf3233d898a9f020429c9e0668234564a) | 2027-01-01 | D3D12: start the sampler heap over before it fills | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`7b39cda0`](https://github.com/sp00nznet/ps3recomp/commit/7b39cda07d2c441b8bfad3d598c949faf687c92d) | 2027-01-01 | cellHttp: send a request body from guest memory | 2 | 3 values a title reads |
| 🆕 new | [`d80cfd47`](https://github.com/sp00nznet/ps3recomp/commit/d80cfd47638af6f5d45f9a56f6fa0d86f3dc9bfe) | 2027-01-01 | D3D12: run test_d3d12_bc_heap on Windows CI | 1 | 0 docs/tests/CI |
| 🆕 new | [`aa43d124`](https://github.com/sp00nznet/ps3recomp/commit/aa43d1249c88a7022774d5c6d45f058508356e71) | 2027-01-01 | D3D12: run test_d3d12_pipeline_cache on Windows CI | 1 | 0 docs/tests/CI |
| 🆕 new | [`2d4c28b2`](https://github.com/sp00nznet/ps3recomp/commit/2d4c28b2ef7c8082cf0e00ef2fff481ebec0b7b2) | 2027-01-01 | Name the trophy host functions ps3_trophy_* | 3 | 3 values a title reads |
| 🆕 new | [`0c924ad8`](https://github.com/sp00nznet/ps3recomp/commit/0c924ad8b51ee4374d77335d9f4f6674a6cc8ae4) | 2027-01-01 | D3D12: run test_dxbc_producer on Windows CI, document #956's switch | 2 | 0 docs/tests/CI |
| 🆕 new | [`5c5e8998`](https://github.com/sp00nznet/ps3recomp/commit/5c5e8998d44750b35583595b1d1a8abd1aeb8d28) | 2027-01-01 | Run the trophy info test in CI | 1 | 0 docs/tests/CI |
| 🆕 new | [`de4d83ad`](https://github.com/sp00nznet/ps3recomp/commit/de4d83ad9d15e690b4db78f078cfdb4413d5296d) | 2027-01-01 | d3d12_precompile_cg: write the fragment text the backend compiles | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`ab59e24f`](https://github.com/sp00nznet/ps3recomp/commit/ab59e24f36ab18c3b4d305b5f9d714da195bdbd8) | 2027-01-01 | D3D12: follow-ups to #918, #922 and #927 | 3 | 2 renderer/runtime |
| 🆕 new | [`6f540d5a`](https://github.com/sp00nznet/ps3recomp/commit/6f540d5a931f983cb1512008692363e92a0ea868) | 2027-01-01 | rsx: write the 16-bit crossbar decode from what the format does | 1 | 2 renderer/runtime |
| 🆕 new | [`3ecb34c6`](https://github.com/sp00nznet/ps3recomp/commit/3ecb34c63df6a72b33398c00224b7288bcfefbfe) | 2027-01-01 | Follow-ups to #941 and #974 | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`af9fe0f9`](https://github.com/sp00nznet/ps3recomp/commit/af9fe0f94f0880bd6a5f168d011d075d8016258a) | 2027-01-01 | README: v0.21.0 notes, drop a claim about the held PRs | 1 | 0 docs/tests/CI |
| 🆕 new | [`48a44f70`](https://github.com/sp00nznet/ps3recomp/commit/48a44f70dde108d2177c5036519301b8e5542505) | 2027-01-01 | ppu_lifter: end a mid-function tail where its control flow ends | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`feb407b7`](https://github.com/sp00nznet/ps3recomp/commit/feb407b77099b3f5ca1a3b07b3127e0f1109b55d) | 2027-01-01 | release.yml: install glslang before the tool tests | 1 | 0 docs/tests/CI |
| 🆕 new | [`73a7686d`](https://github.com/sp00nznet/ps3recomp/commit/73a7686da684051338252f0bbff151c2bd18402b) | 2027-01-01 | tests: gate the job-chain claim-order check on events, not sleeps | 1 | 0 docs/tests/CI |
| 🆕 new | [`759475f3`](https://github.com/sp00nznet/ps3recomp/commit/759475f3863f7286c546f19740f8896d588b1226) | 2027-01-01 | tests: give the PRX stack-argument fixture the two symbols the call t… | 1 | 0 docs/tests/CI |
| 🆕 new | [`78ff3b89`](https://github.com/sp00nznet/ps3recomp/commit/78ff3b89671403ab63ad1708d1524070432191d3) | 2026-12-31 | cellPad: rumble strength setting (PS3RECOMP_PAD_RUMBLE) | 2 | 3 values a title reads |
| 🆕 new | [`a09d3f3c`](https://github.com/sp00nznet/ps3recomp/commit/a09d3f3c81f10dce383a9afee7f9475499dc7059) | 2026-12-29 | cellPad (SDL): poll and rumble on an input thread | 9 | 3 values a title reads |
| 🆕 new | [`e8d56616`](https://github.com/sp00nznet/ps3recomp/commit/e8d56616d91040304380255c184b3851ca5c16e8) | 2026-12-29 | cellFs, sys_fs: replacement game files from a mods folder (PS3_MODS_ROOT) | 6 | 3 values a title reads |
| 🆕 new | [`fdd53104`](https://github.com/sp00nznet/ps3recomp/commit/fdd53104a51a4e1185a03fe388ad7ef87ece3742) | 2026-12-29 | sceNpTrophy: tell the host program about an unlock, and when it was | 3 | 3 values a title reads |
| 🆕 new | [`2634d4da`](https://github.com/sp00nznet/ps3recomp/commit/2634d4da0006d096a64a72cd5c8c6a903d7a85b6) | 2026-12-29 | ppu_lifter: vperm as a helper, two shuffles with SSSE3 | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`70134b3d`](https://github.com/sp00nznet/ps3recomp/commit/70134b3d412a2ce730b73e1e726753a0ace62e8a) | 2026-12-27 | Template frame clock: present each flip once | 2 | 0 docs/tests/CI |
| 🆕 new | [`175a2560`](https://github.com/sp00nznet/ps3recomp/commit/175a256091fa03dda7162de5f6e3b25d16f7cb8f) | 2026-12-24 | spu: reject DMA ranges crossing guard pages | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`0daf1905`](https://github.com/sp00nznet/ps3recomp/commit/0daf19051d9f0fc795d97c15934c7a824b009645) | 2026-12-24 | rsx: decode alpha reference by surface format code | 2 | 2 renderer/runtime |
| 🆕 new | [`d4ac9c78`](https://github.com/sp00nznet/ps3recomp/commit/d4ac9c78c36fa6a9e24d9a59b1448aa7dc49b5f4) | 2026-12-20 | SPURS: test empty and oversized image rejection before job entry | 1 | 0 docs/tests/CI |
| 🆕 new | [`c4d2ec63`](https://github.com/sp00nznet/ps3recomp/commit/c4d2ec631d83fbd81c0448939eef37cc82847bfa) | 2026-12-20 | SPURS: skip clearing only the validated image prefix before direct staging | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`625a57ec`](https://github.com/sp00nznet/ps3recomp/commit/625a57ec517de725978f0ccf20014dfcd1821009) | 2026-12-20 | GCM: Require an explicit fixed subchannel layout to protect alternate 3D bindings | 1 | 3 values a title reads |
| 🆕 new | [`a7c3435d`](https://github.com/sp00nznet/ps3recomp/commit/a7c3435ddb56ae85a655e5b8e6b6a5b5ea52eafc) | 2026-12-20 | GCM: Keep 2D FIFO offsets out of NV4097 draw state | 1 | 3 values a title reads |
| 🆕 new | [`0680a94d`](https://github.com/sp00nznet/ps3recomp/commit/0680a94dc2436d9cea3d6e5248cf70f3dbac869b) | 2026-12-20 | ppu: opt into vector VMX add, subtract and fused multiply-add on FMA targets | 2 | 2 renderer/runtime |
| 🆕 new | [`9edd355b`](https://github.com/sp00nznet/ps3recomp/commit/9edd355b414b69114e7e5c2a96f7bb21dffeb9e1) | 2026-12-19 | video/metal: pump AppKit events on main thread instead of dispatch_sync | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`2ff776af`](https://github.com/sp00nznet/ps3recomp/commit/2ff776af24fec6f6214ef71872ef9d79a99cdabf) | 2026-12-19 | sceNpTrophy: byte-swap guest struct fields in GetGameInfo and GetTrophyInfo | 2 | 3 values a title reads |
| 🆕 new | [`5ac5774f`](https://github.com/sp00nznet/ps3recomp/commit/5ac5774fc8d46e6653631d980b7513f49a4de8b1) | 2026-12-18 | cellPad/Vulkan: serialise SDL pad calls with the window's event pump | 2 | 3 values a title reads |
| 🆕 new | [`eb9098dc`](https://github.com/sp00nznet/ps3recomp/commit/eb9098dc107d98f674eb2071f41141152d33c901) | 2026-12-13 | d3d12: apply the per-draw alpha test in legacy fragment shaders | 4 | 2 renderer/runtime |
| 🆕 new | [`2d9e5f7f`](https://github.com/sp00nznet/ps3recomp/commit/2d9e5f7f89f28350b64046b8b0c9f6c5cddd38e0) | 2026-12-13 | spurs: stage jobs directly in the context local store | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`12df781a`](https://github.com/sp00nznet/ps3recomp/commit/12df781aedbba43c66ff76e09347b862f37ff4f2) | 2026-12-13 | ci: rerun checks for the D3D12 sampler LOD fix | 0 |  no files |
| 🆕 new | [`71a450cf`](https://github.com/sp00nznet/ps3recomp/commit/71a450cf3975a6fe9a03b16696c3df8e09bd47f9) | 2026-12-13 | Make the transactional SPURS Task2 lifecycle opt-in | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`71c096c4`](https://github.com/sp00nznet/ps3recomp/commit/71c096c4adae466cc4f7b6cc076296470eeeb6f5) | 2026-12-13 | Limit the AutoLoad2 first-boot override to genuinely new slots | 4 | 3 values a title reads |
| 🆕 new | [`767b38d6`](https://github.com/sp00nznet/ps3recomp/commit/767b38d649116c73cbdd3f850f28148c99cbcb2b) | 2026-12-13 | Make current-depth feedback opt-in and honor the PSO program extent | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`bf4e8ea2`](https://github.com/sp00nznet/ps3recomp/commit/bf4e8ea24eb01e3c5b50ecebd2fafbaec07322f8) | 2026-12-13 | Keep both LOD bounds in the D3D12 sampler cache key | 4 | 2 renderer/runtime |
| 🆕 new | [`de5725b3`](https://github.com/sp00nznet/ps3recomp/commit/de5725b384182f8e280256d2297ce259333b6494) | 2026-12-07 | cellHttp: request header setters, cookie init, and a request buffer that cannot overflow | 4 | 3 values a title reads |
| 🆕 new | [`12cba1ab`](https://github.com/sp00nznet/ps3recomp/commit/12cba1abde54b07a7415eb254620b341b3b23d46) | 2026-12-07 | CMake: project version 0.21.0 | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`6391b08e`](https://github.com/sp00nznet/ps3recomp/commit/6391b08ee16e68aacb6538632b8e8ac2999280a4) | 2026-12-07 | v0.21.0 docs: drop #833, #857, #858 (pulled after the gate A/B) | 2 | 0 docs/tests/CI |
| 🆕 new | [`5ab27e0c`](https://github.com/sp00nznet/ps3recomp/commit/5ab27e0c62d4ab950cb87be513cf306ab885a972) | 2026-12-07 | CONTRIBUTORS: #823 is fully fixed by #844 + #852 | 1 | 0 docs/tests/CI |
| 🆕 new | [`cd0601e7`](https://github.com/sp00nznet/ps3recomp/commit/cd0601e77e5c5124f41abd6781ff1999f3ce13fb) | 2026-12-07 | v0.21.0: changelog, contributor credits, community ports (#849) | 2 | 0 docs/tests/CI |
| 🆕 new | [`624ef00e`](https://github.com/sp00nznet/ps3recomp/commit/624ef00e3151e8744c111a40fa3df1bf9976748c) | 2026-12-07 | CI: run #716's spu_shufb test (SSE4.1 on Linux, NEON on macOS) | 2 | 0 docs/tests/CI |
| 🆕 new | [`861c1709`](https://github.com/sp00nznet/ps3recomp/commit/861c1709445799bf9fb1f76b8fc90925700cfa57) | 2026-11-30 | cellSpurs: implement _cellSpursLFQueuePushBody with lock-line coherency and register NID | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`ffd8b820`](https://github.com/sp00nznet/ps3recomp/commit/ffd8b82057171c8402e034fd284b7896ab4308b0) | 2026-11-29 | video/metal: add persistent MTLBinaryArchive pipeline cache and PS3RE… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`3cc64b7d`](https://github.com/sp00nznet/ps3recomp/commit/3cc64b7d2e13451566e9c8a64998da0fddf29264) | 2026-11-29 | Document PR848 and Task2 integration ordering | 1 | 0 docs/tests/CI |
| 🆕 new | [`6fdb8e5a`](https://github.com/sp00nznet/ps3recomp/commit/6fdb8e5a270989d2012629fe5b2affe2f3f5f67c) | 2026-11-29 | Recognize registered Taskset2 in legacy Task1 initialization check | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`7c7ab005`](https://github.com/sp00nznet/ps3recomp/commit/7c7ab005245c1e17948a00cb0ec82fd0134e2a72) | 2026-11-29 | Share Task2 creation transaction and honor registered variable image data | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`5d8ce582`](https://github.com/sp00nznet/ps3recomp/commit/5d8ce5822e0b39983b01a3a002353dd212938fa0) | 2026-11-29 | Update isolated Taskset2 size fixture for lifetime registration API | 1 | 0 docs/tests/CI |
| 🆕 new | [`42da9b0b`](https://github.com/sp00nznet/ps3recomp/commit/42da9b0b2371e7e8f54161f7816dbd148e681335) | 2026-11-29 | Supply guest boundary symbol in standalone workload fingerprint fixture | 1 | 0 docs/tests/CI |
| 🆕 new | [`4222df34`](https://github.com/sp00nznet/ps3recomp/commit/4222df3447fcc9d19a4c5957ab1ddedf08064592) | 2026-11-29 | Complete Task2 creation, consuming Join and Taskset2 resource lifecycle | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`2044de5f`](https://github.com/sp00nznet/ps3recomp/commit/2044de5fb19580a3ff37fd31c19511c283aa59a5) | 2026-11-29 | Keep taskset ELF regression on explicit dispatch identity across hosts | 2 | 0 docs/tests/CI |
| 🆕 new | [`20ca5e22`](https://github.com/sp00nznet/ps3recomp/commit/20ca5e22ba3063fba47dc2d3db9459ddda16fe6c) | 2026-11-29 | Keep PPU priority fixture guard pages inside owned guest memory | 2 | 0 docs/tests/CI |
| 🆕 new | [`8a109a81`](https://github.com/sp00nznet/ps3recomp/commit/8a109a813883a100343539afc9aa96dbabe74aad) | 2026-11-29 | Test PPU priority-start exit decisions independently of host latency | 3 | 0 docs/tests/CI |
| 🆕 new | [`f1c46320`](https://github.com/sp00nznet/ps3recomp/commit/f1c46320ad6bbd7ffe17382c01fa335e64aeea86) | 2026-11-29 | Publish PM benchmark hop completion before waking the next worker | 4 | 0 docs/tests/CI |
| 🆕 new | [`0fcf061e`](https://github.com/sp00nznet/ps3recomp/commit/0fcf061eeb884221fa43ca868d0aff60fa617948) | 2026-11-29 | Test Task2 behavior and replace global identity and polling Join | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`2c12aaf1`](https://github.com/sp00nznet/ps3recomp/commit/2c12aaf160a817f1fb4825e5660e18d02cd8971f) | 2026-11-29 | spurs: add initial Task2 HLE entry points | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`c347ee8b`](https://github.com/sp00nznet/ps3recomp/commit/c347ee8b2148706e0158e3f14bb4dfd5b666d8d7) | 2026-11-28 | D3D12: refresh sampled current-depth snapshots before drawing | 5 | 1 other platforms, tools or lifter |
| 🆕 new | [`0efb556e`](https://github.com/sp00nznet/ps3recomp/commit/0efb556e983d0a8ad66c227b43e42108f6b67c4f) | 2026-11-28 | D3D12: expand non-indexed guest points with selected sprite coordinates | 9 | 2 renderer/runtime |
| 🆕 new | [`324f3a50`](https://github.com/sp00nznet/ps3recomp/commit/324f3a5016e0a3d3127afc479e6ea3352fba0c5b) | 2026-11-28 | Vulkan: honor guest point size and selected sprite coordinates | 11 | 2 renderer/runtime |
| 🆕 new | [`a184a226`](https://github.com/sp00nznet/ps3recomp/commit/a184a226be42baf937bf3a288e14b859e1ecf8d9) | 2026-11-28 | Keep PPU priority fixture guard pages inside owned guest memory | 2 | 0 docs/tests/CI |
| 🆕 new | [`655e3c96`](https://github.com/sp00nznet/ps3recomp/commit/655e3c96049df8e3ab31613ec3326dcdfb5b88f8) | 2026-11-28 | Publish PM benchmark hop completion before waking the next worker | 4 | 0 docs/tests/CI |
| 🆕 new | [`3d12040f`](https://github.com/sp00nznet/ps3recomp/commit/3d12040f947295d5398ac589c72482c19c3ebb24) | 2026-11-28 | Test PPU priority-start exit decisions independently of host latency | 3 | 0 docs/tests/CI |
| 🆕 new | [`ed36548e`](https://github.com/sp00nznet/ps3recomp/commit/ed36548eb7da012232e139a01136b72d23f01716) | 2026-11-26 | lv2 sync: look up the per-call diagnostic switches once | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`bb0b7532`](https://github.com/sp00nznet/ps3recomp/commit/bb0b7532ba414304e226c415a64d5f98266f047c) | 2026-11-25 | cellSaveData: ListSave2/ListLoad2 callbacks, AutoSave2, EnableOverlay | 4 | 3 values a title reads |
| 🆕 new | [`f212bdb9`](https://github.com/sp00nznet/ps3recomp/commit/f212bdb909e4973c871bd6680418f6bb3dff291f) | 2026-11-25 | cellMsgDialog: progress-bar calls check the open dialog and its bars | 3 | 3 values a title reads |
| 🆕 new | [`04c1ac1b`](https://github.com/sp00nznet/ps3recomp/commit/04c1ac1b9abe08222a4f6504907d271de8a7b62f) | 2026-11-25 | cellKb/cellMouse: SDK device maximum, untouched buffers, 6-byte mouse… | 6 | 3 values a title reads |
| 🆕 new | [`9072e1f0`](https://github.com/sp00nznet/ps3recomp/commit/9072e1f02d04c16e5c98efc509c97fd066451b6a) | 2026-11-25 | Differential firmware call trace: PS3_CALLTRACE and tools/hle_diff.py | 16 | 3 values a title reads |
| 🆕 new | [`8413c1ac`](https://github.com/sp00nznet/ps3recomp/commit/8413c1ac4bdd06aaa5078380b027acc706faae77) | 2026-11-25 | cellPamf: reader getters on guest memory, big-endian stream info | 3 | 3 values a title reads |
| 🆕 new | [`650728f7`](https://github.com/sp00nznet/ps3recomp/commit/650728f7dc7646aa4e7d9040491429e3fc86f87f) | 2026-11-25 | cellL10n: the converters work on big-endian guest memory | 4 | 3 values a title reads |
| 🆕 new | [`cb5b3503`](https://github.com/sp00nznet/ps3recomp/commit/cb5b35033e6b42e13a3b89c1ea19a35d0e96135a) | 2026-11-25 | cellRtc AddYears/AddMonths, export/import callbacks, cellSheap: guest… | 8 | 3 values a title reads |
| 🆕 new | [`03b42b92`](https://github.com/sp00nznet/ps3recomp/commit/03b42b92cada872a0b25621e5e4f3a7c9498ed43) | 2026-11-25 | cellSync2, cellDaisy, cellUserInfo: guest layouts, byte order, callbacks | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`b6df6a75`](https://github.com/sp00nznet/ps3recomp/commit/b6df6a75aca79edb38ba4836f8c571e27f6088cf) | 2026-11-25 | cellVideoOut/cellAudioOut: device info in the console's layout | 6 | 3 values a title reads |
| 🆕 new | [`6ef26906`](https://github.com/sp00nznet/ps3recomp/commit/6ef26906c37536fc5b54b8ed4e5981f6285dff93) | 2026-11-25 | cellGifDec/cellJpgDec: read the source and params at the guest offsets | 6 | 3 values a title reads |
| 🆕 new | [`24a5bbee`](https://github.com/sp00nznet/ps3recomp/commit/24a5bbee3761d241399b6ecd5b35b683b1882b25) | 2026-11-25 | Module error codes: the bases the console's own modules use | 50 | 4 SPU/SPURS/threads |
| 🆕 new | [`6a532602`](https://github.com/sp00nznet/ps3recomp/commit/6a5326026c2ed0b8e60efcc0f1c20a4c517af77d) | 2026-11-22 | test_spurs_jobchain_parallel: define g_rsx_main_release_hook (#729) | 1 | 0 docs/tests/CI |
| 🆕 new | [`98f536f3`](https://github.com/sp00nznet/ps3recomp/commit/98f536f355ee2a430861cffd4659c8f503d3c281) | 2026-11-22 | spurs: pass a task's taskset and id to its dispatch, not through globals | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`934f4790`](https://github.com/sp00nznet/ps3recomp/commit/934f4790d53d77617d9bbe16e272edce8a950f44) | 2026-11-22 | cellSpurs: run a job chain's jobs in parallel up to maxContention (SP… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`53f1dfbd`](https://github.com/sp00nznet/ps3recomp/commit/53f1dfbd7ffcbb8fb626b17ed1d913db3b16fe42) | 2026-11-22 | rsx draw engine: a converted-vertex cache; a repeated draw is not fet… | 11 | 2 renderer/runtime |
| 🆕 new | [`6408e7c0`](https://github.com/sp00nznet/ps3recomp/commit/6408e7c08cfc8b0cdc02ee1ae624114fec132753) | 2026-11-22 | lwcond_real: keep the tombstone apart from guest address 0xFFFFFFFF o… | 1 | 2 renderer/runtime |
| 🆕 new | [`ffd45485`](https://github.com/sp00nznet/ps3recomp/commit/ffd454852e65cf04ee5eb5da4cc4b5397b8ef9cf) | 2026-11-22 | sysprx: real sys_lwcond and sys_lwmutex_destroy behind PS3_LWCOND_REAL=1 | 6 | 2 renderer/runtime |
| 🆕 new | [`343c8bd9`](https://github.com/sp00nznet/ps3recomp/commit/343c8bd9212fc6d40374fcd84dea0b03bd02d09a) | 2026-11-22 | ppu_lifter: PPU float results that match the console (#823) | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`83f31c5e`](https://github.com/sp00nznet/ps3recomp/commit/83f31c5e635ae6138c19f3ad90ad6f8c207740e5) | 2026-11-16 | rsx engine: keep 2D-engine methods out of the 3D register bank | 2 | 2 renderer/runtime |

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
