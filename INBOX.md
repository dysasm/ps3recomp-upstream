# Upstream inbox

What `sp00nznet/ps3recomp, soyjxck/ps3recomp, JonathanDC64/ps3recomp, tekulvw/ps3recomp, mario910/ps3recomp, Ariq139/ps3recomp` have that `dysasm/ps3recomp-ce` (at `7cd6f8af`) has neither taken nor triaged. Generated daily by `scripts/inbox.py`; do not edit. Verdicts live in the trunk's `docs/upstream/triage.jsonl`, open work in its `docs/upstream/QUEUE.md`. Triage rules: [AGENTS.md](AGENTS.md).

🆕 new · 🔁 updated, closed, merged, or landed in trunk since its verdict. Tier: a hint from the files touched (0 docs/tests … 4 SPU/SPURS/threads; the trunk's `.agents/skills/pr-review` has the real tiers).

## sp00nznet/ps3recomp

### Pull requests: 38 to look at

Not listed: 620 in trunk, 142 closed upstream, untriaged, 33 triaged: merged, 23 triaged: evaluate, 22 triaged: covered, 4 triaged: watching, 3 triaged: rejected.

| | PR | Updated | Draft | Author | Title | Size | Tier |
|---|---|---|---|---|---|---|---|
| 🆕 new | [#934](https://github.com/sp00nznet/ps3recomp/pull/934) | 2026-12-13 |  | riverzhou | diag: add three opt-in observation switches for SPU<->PPU data flow | +67/-2, 2 files | 4 SPU/SPURS/threads |
| 🆕 new | [#933](https://github.com/sp00nznet/ps3recomp/pull/933) | 2026-12-13 |  | xuxinsss | D3D12: reuse fragment HLSL across pipeline state variants | +167/-2, 4 files | 2 renderer/runtime |
| 🆕 new | [#932](https://github.com/sp00nznet/ps3recomp/pull/932) | 2026-12-13 |  | xuxinsss | D3D12: extract and persist guest pipeline blobs off the render thread | +471/-4, 4 files | 2 renderer/runtime |
| 🆕 new | [#931](https://github.com/sp00nznet/ps3recomp/pull/931) | 2026-12-13 |  | xuxinsss | D3D12: pool small block-compressed textures in bounded heaps | +308/-1, 4 files | 2 renderer/runtime |
| 🆕 new | [#930](https://github.com/sp00nznet/ps3recomp/pull/930) | 2026-12-13 |  | xuxinsss | D3D12: share exact-source DXBC across offline builds and runtime misses | +789/-2, 6 files | 2 renderer/runtime |
| 🆕 new | [#929](https://github.com/sp00nznet/ps3recomp/pull/929) | 2026-12-13 |  | xuxinsss | D3D12: reuse validated per-draw pipelines for indexed vertex pulling | +1118/-36, 10 files | 2 renderer/runtime |
| 🆕 new | [#914](https://github.com/sp00nznet/ps3recomp/pull/914) | 2026-12-13 |  | xuxinsss | spurs: skip command reads when no mailbox reply is pending | +121/-3, 3 files | 4 SPU/SPURS/threads |
| 🆕 new | [#926](https://github.com/sp00nznet/ps3recomp/pull/926) | 2026-12-13 |  | xuxinsss | rsx: feed inline vertex words to the legacy D3D12 vertex path | +166/-35, 5 files | 2 renderer/runtime |
| 🆕 new | [#928](https://github.com/sp00nznet/ps3recomp/pull/928) | 2026-12-13 |  | xuxinsss | d3d12: apply the per-draw alpha test in legacy fragment shaders | +62/-10, 4 files | 2 renderer/runtime |
| 🆕 new | [#927](https://github.com/sp00nznet/ps3recomp/pull/927) | 2026-12-13 |  | xuxinsss | d3d12: allow non-float vertex layouts to be prepared once per draw | +142/-4, 4 files | 2 renderer/runtime |
| 🆕 new | [#925](https://github.com/sp00nznet/ps3recomp/pull/925) | 2026-12-13 |  | xuxinsss | d3d12: add an opt-in frame-local cache for draw SRVs | +292/-0, 4 files | 2 renderer/runtime |
| 🆕 new | [#924](https://github.com/sp00nznet/ps3recomp/pull/924) | 2026-12-13 |  | xuxinsss | d3d12: skip redundant default null SRVs in draw windows | +69/-0, 2 files | 1 other platforms, tools or lifter |
| 🆕 new | [#923](https://github.com/sp00nznet/ps3recomp/pull/923) | 2026-12-13 |  | xuxinsss | d3d12: compare the previous vertex program before hashing it again | +79/-1, 2 files | 1 other platforms, tools or lifter |
| 🆕 new | [#922](https://github.com/sp00nznet/ps3recomp/pull/922) | 2026-12-13 |  | xuxinsss | d3d12: continue indexed strips and fans across contiguous batches | +115/-14, 4 files | 2 renderer/runtime |
| 🆕 new | [#921](https://github.com/sp00nznet/ps3recomp/pull/921) | 2026-12-13 |  | xuxinsss | template: offer a high-resolution Windows frame clock | +124/-2, 2 files | 0 docs/tests/CI |
| 🆕 new | [#920](https://github.com/sp00nznet/ps3recomp/pull/920) | 2026-12-13 |  | xuxinsss | spu: use compact masks for FMA truncation on AVX-512VL | +52/-0, 2 files | 4 SPU/SPURS/threads |
| 🆕 new | [#919](https://github.com/sp00nznet/ps3recomp/pull/919) | 2026-12-13 |  | xuxinsss | d3d12: use a checked slot hint for repeated texture binds | +58/-0, 2 files | 1 other platforms, tools or lifter |
| 🆕 new | [#918](https://github.com/sp00nznet/ps3recomp/pull/918) | 2026-12-13 |  | xuxinsss | d3d12: validate all uploaded texture rows before reusing a slot | +169/-27, 4 files | 2 renderer/runtime |
| 🆕 new | [#917](https://github.com/sp00nznet/ps3recomp/pull/917) | 2026-12-13 |  | xuxinsss | spurs: stage jobs directly in the context local store | +37/-6, 2 files | 4 SPU/SPURS/threads |
| 🆕 new | [#916](https://github.com/sp00nznet/ps3recomp/pull/916) | 2026-12-13 |  | xuxinsss | gcm: publish the FIFO tail when recycling with GET at the start | +83/-17, 3 files | 3 values a title reads |
| 🆕 new | [#915](https://github.com/sp00nznet/ps3recomp/pull/915) | 2026-12-13 |  | xuxinsss | d3d12: allow a larger legacy draw buffer for record-heavy frames | +43/-7, 4 files | 1 other platforms, tools or lifter |
| 🔁 updated | [#878](https://github.com/sp00nznet/ps3recomp/pull/878) | 2026-12-13 |  | xuxinsss | D3D12: honor guest sampler LOD bounds | +141/-45, 4 files | 2 renderer/runtime |
| 🔁 updated | [#884](https://github.com/sp00nznet/ps3recomp/pull/884) | 2026-12-13 |  | xuxinsss | SPURS: keep event bindings tied to the attached queue incarnation | +3419/-322, 48 files | 4 SPU/SPURS/threads |
| 🔁 updated | [#883](https://github.com/sp00nznet/ps3recomp/pull/883) | 2026-12-13 |  | xuxinsss | SPURS: route user events by their captured instance owner | +2972/-318, 40 files | 4 SPU/SPURS/threads |
| 🔁 updated | [#786](https://github.com/sp00nznet/ps3recomp/pull/786) | 2026-12-13 |  | xuxinsss | spurs: implement Task2 creation, join, and taskset teardown | +2024/-189, 22 files | 4 SPU/SPURS/threads |
| 🔁 updated | [#887](https://github.com/sp00nznet/ps3recomp/pull/887) | 2026-12-13 |  | xuxinsss | D3D12: refresh sampled current-depth snapshots before drawing | +635/-132, 12 files | 1 other platforms, tools or lifter |
| 🔁 updated | [#881](https://github.com/sp00nznet/ps3recomp/pull/881) | 2026-12-13 |  | xuxinsss | cellSaveData: preserve missing AutoLoad2 errors and retain legacy AutoLoad compatibility | +218/-27, 4 files | 3 values a title reads |
| 🆕 new | [#913](https://github.com/sp00nznet/ps3recomp/pull/913) | 2026-12-10 |  | undecuple | np_psnr: report a relayed send the host refused | +156/-10, 8 files | 3 values a title reads |
| 🆕 new | [#912](https://github.com/sp00nznet/ps3recomp/pull/912) | 2026-12-09 |  | undecuple | np_psnr: fail a relayed send too large for one UDP datagram | +116/-10, 8 files | 3 values a title reads |
| 🆕 new | [#911](https://github.com/sp00nznet/ps3recomp/pull/911) | 2026-12-09 |  | MaChInEgUn3 | timer: PS3_CLOCK_STEP_CAP, a cap on the guest clocks' advance per guest frame | +683/-22, 16 files | 4 SPU/SPURS/threads |
| 🆕 new | [#909](https://github.com/sp00nznet/ps3recomp/pull/909) | 2026-12-08 |  | undecuple | psnr: update the vendored client to re-psn v0.14.0 | +1663/-104, 3 files | 3 values a title reads |
| 🆕 new | [#908](https://github.com/sp00nznet/ps3recomp/pull/908) | 2026-12-08 |  | undecuple | docs: point ONLINE.md at re-psn and describe its relay | +22/-7, 1 files | 0 docs/tests/CI |
| 🆕 new | [#907](https://github.com/sp00nznet/ps3recomp/pull/907) | 2026-12-08 |  | undecuple | np_psnr: accept relayed datagrams only from the server | +33/-2, 3 files | 3 values a title reads |
| 🆕 new | [#906](https://github.com/sp00nznet/ps3recomp/pull/906) | 2026-12-08 |  | undecuple | np_psnr: keep punching new peers once eight have been seen | +177/-9, 5 files | 3 values a title reads |
| 🆕 new | [#905](https://github.com/sp00nznet/ps3recomp/pull/905) | 2026-12-08 |  | MaChInEgUn3 | spu_coherency: SPU_LOCKLINE_STATS names the holder of long waits | +76/-2, 1 files | 4 SPU/SPURS/threads |
| 🆕 new | [#904](https://github.com/sp00nznet/ps3recomp/pull/904) | 2026-12-08 |  | undecuple | rsx_vertex_compact, live draw: INLINE_ARRAY vertices ignore the frequency divider and bas… | +74/-5, 3 files | 2 renderer/runtime |
| 🆕 new | [#903](https://github.com/sp00nznet/ps3recomp/pull/903) | 2026-12-08 |  | undecuple | cellHttp: request header setters, cookie init, and a request buffer that cannot overflow | +323/-7, 4 files | 3 values a title reads |
| 🆕 new | [#902](https://github.com/sp00nznet/ps3recomp/pull/902) | 2026-12-07 |  | sp00nznet | v0.21.0: unify 44 open PRs | +15291/-1364, 208 files | 4 SPU/SPURS/threads (files truncated) |

### Releases: 0 to look at

Not listed: 11 in trunk.

### Commits on `master` not in the trunk: 0 to look at

Not listed: none; 0 merge commits.

## soyjxck/ps3recomp

### Pull requests: 1 to look at

Not listed: 9 closed upstream, untriaged, 1 in trunk.

| | PR | Updated | Draft | Author | Title | Size | Tier |
|---|---|---|---|---|---|---|---|
| 🆕 new | [#11](https://github.com/soyjxck/ps3recomp/pull/11) | 2026-12-13 |  | aboba1414 | Vulkan on Android: handle app lifecycle via SDL_AddEventWatch and expose ADPF/Turbo hooks | +69/-8, 2 files | 2 renderer/runtime |

### Releases: 0 to look at

Not listed: none.

### Commits on `master` not in the trunk: 129 to look at

Not listed: 53 triaged: merged, 31 triaged: evaluate, 16 triaged: rejected, 6 triaged: covered; 26 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`090a876b`](https://github.com/soyjxck/ps3recomp/commit/090a876b3d1fa9e9d85bde6da9d7617ddf5d2997) | 2026-12-13 | Metal: a waiting port's warm-up is over once the archive is written, … | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`f2946143`](https://github.com/soyjxck/ps3recomp/commit/f294614393d05f6731bd34f90099587177e66db7) | 2026-12-13 | The warm-up a port waits for: rsx_warmup_set_blocking, saved before i… | 8 | 2 renderer/runtime |
| 🆕 new | [`27625c55`](https://github.com/soyjxck/ps3recomp/commit/27625c55882056876614ad989d043dd7607b2179) | 2026-12-13 | Vulkan engine: fixes on top of the Android merge (pull request #10) | 5 | 2 renderer/runtime |
| 🆕 new | [`2aaa8429`](https://github.com/soyjxck/ps3recomp/commit/2aaa842943745bfa1f5e1b721d38036839d1c469) | 2026-12-13 | Vulkan on Android: SPIR-V performance passes, FSR 1.0 and SGSR2, dyna… | 24 | 2 renderer/runtime |
| 🆕 new | [`bd057d8c`](https://github.com/soyjxck/ps3recomp/commit/bd057d8cef1de263b6000a942fe7864cc5b46773) | 2026-12-12 | CMake (FSR 3.1): the Vulkan headers' folder left out of its sources' … | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`7c0edc93`](https://github.com/soyjxck/ps3recomp/commit/7c0edc930ffc91d800cb4eb29a917577f9cc379e) | 2026-12-12 | Vulkan engine (RSX_DEPTH_CLEAR_PASS): a whole depth clear outside the… | 1 | 2 renderer/runtime |
| 🆕 new | [`a82afaf6`](https://github.com/soyjxck/ps3recomp/commit/a82afaf613793955f04051f1f0b9516caa1da7d5) | 2026-12-12 | Switch: mesa-switch's NVK as the driver (nfsmw-nx's and UnleashedReco… | 2 | 2 renderer/runtime |
| 🆕 new | [`976f7639`](https://github.com/soyjxck/ps3recomp/commit/976f7639f433e8edf4a7f4711c58b64a0fd8d117) | 2026-12-12 | Vulkan engine: depth targets without TRANSFER_DST, cleared in passes … | 3 | 2 renderer/runtime |
| 🆕 new | [`ce2e0bea`](https://github.com/soyjxck/ps3recomp/commit/ce2e0beaa47477681477e7243fe657e78f8b32a8) | 2026-12-12 | A port's own cursor while the pointer is free and shown (rsx_host_mou… | 3 | 2 renderer/runtime |
| 🆕 new | [`e193e014`](https://github.com/soyjxck/ps3recomp/commit/e193e014affc2c7415ead481e601ee726fb72607) | 2026-12-12 | D3D12: a lost GPU said in words, with DRED's record of where it was | 1 | 2 renderer/runtime |
| 🆕 new | [`86c15a55`](https://github.com/soyjxck/ps3recomp/commit/86c15a557791247cacbbcfe6266fd54e87230505) | 2026-12-12 | Vulkan encoder: an idle one looks 200 times before it sleeps on the c… | 1 | 2 renderer/runtime |
| 🆕 new | [`b7588fc3`](https://github.com/soyjxck/ps3recomp/commit/b7588fc3542cc7266e1cbb1f1c20cbfafd8f43b1) | 2026-12-12 | Switch thread report: the main thread counted; the Vulkan encoder thr… | 2 | 2 renderer/runtime |
| 🆕 new | [`c09430a4`](https://github.com/soyjxck/ps3recomp/commit/c09430a4ad752403fd6016c83cc85a06f982edd3) | 2026-12-12 | Switch: the console's 460.8 MHz handheld GPU mode, and the mode in th… | 1 | 2 renderer/runtime |
| 🆕 new | [`347d256b`](https://github.com/soyjxck/ps3recomp/commit/347d256bfea61606ded96aadbf65772e86b407f7) | 2026-12-12 | cellAudio (Windows): the audio device opened again after it goes away | 1 | 3 values a title reads |
| 🆕 new | [`b4f65850`](https://github.com/soyjxck/ps3recomp/commit/b4f65850c861dd8057d1f77f8c692051676467b6) | 2026-12-12 | cellPad: PAD_NO_HOST=pads leaves out the controllers alone, the port'… | 1 | 3 values a title reads |
| 🆕 new | [`03b96374`](https://github.com/soyjxck/ps3recomp/commit/03b96374339dc7fb11bfe2727400c4a1aaa04fa9) | 2026-12-12 | The pointer for a port's menus: the cursor shown or hidden while it i… | 6 | 2 renderer/runtime |
| 🆕 new | [`08ef4ed5`](https://github.com/soyjxck/ps3recomp/commit/08ef4ed510bac4b00b233b4481f5c53e42cf13f3) | 2026-12-12 | Vulkan pipeline cache: saved over the old file on the Switch too; its… | 1 | 2 renderer/runtime |
| 🆕 new | [`0fb84efe`](https://github.com/soyjxck/ps3recomp/commit/0fb84efe6e8a1e71b88c50f918c74e2721a6145c) | 2026-12-12 | Logs for players' reports: the run in a [session] line, pipelines in … | 4 | 2 renderer/runtime |
| 🆕 new | [`2d754c15`](https://github.com/soyjxck/ps3recomp/commit/2d754c154b5e71857f8eef0111201ab2f33b02e4) | 2026-12-12 | Vulkan: temporal upscaling (RSX_UPSCALE=taa\|fsr3), the D3D12 engine's… | 10 | 2 renderer/runtime |
| 🆕 new | [`b3db07e6`](https://github.com/soyjxck/ps3recomp/commit/b3db07e6242e7c1328fdbd214822e12c59bb46a2) | 2026-12-12 | third_party/fidelityfx_vk: AMD FidelityFX SDK 1.1.4's FSR 3.1 upscale… | 94 | 2 runtime (unmatched) |
| 🆕 new | [`b60a2204`](https://github.com/soyjxck/ps3recomp/commit/b60a2204fd96b3e19d3d8079b8899bbcf655a9a9) | 2026-12-12 | Draw engine: a pipeline a title's shipped caches lack is logged, its … | 2 | 2 renderer/runtime |
| 🆕 new | [`92f2c336`](https://github.com/soyjxck/ps3recomp/commit/92f2c3364418eb2b4760bb7f5187bda3b30c0601) | 2026-12-12 | Vulkan: shaders keep NaN and infinity (SignedZeroInfNanPreserve) wher… | 2 | 2 renderer/runtime |
| 🆕 new | [`4354861a`](https://github.com/soyjxck/ps3recomp/commit/4354861ad6b186493b2a60741bfaacecc791a5bd) | 2026-12-11 | SPU GETLLAR idle wait: the 1 ms tier on macOS too | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`b443441a`](https://github.com/soyjxck/ps3recomp/commit/b443441a0e41b08a1bda054b1a02de530ad4c944) | 2026-12-11 | Metal: paced presents (afterMinimumDuration), and when frames really … | 3 | 2 renderer/runtime |
| 🆕 new | [`9003cde7`](https://github.com/soyjxck/ps3recomp/commit/9003cde7294cf3d2cf08c9a4e8c296c693f33825) | 2026-12-11 | ppu_fma_fast.h: PPU_FMA_FAST_BUILTIN sends __builtin_fma through it too | 1 | 2 renderer/runtime |
| 🆕 new | [`202b45d6`](https://github.com/soyjxck/ps3recomp/commit/202b45d6375691d48212ff76771287a5fe69840a) | 2026-12-11 | runtime/ppu/ppu_fma_fast.h: an exact fma() for lifted code without FMA | 3 | 2 renderer/runtime |
| 🆕 new | [`7eff86f2`](https://github.com/soyjxck/ps3recomp/commit/7eff86f2dcb0a8ecd6466088f8c2816d62073dd2) | 2026-12-11 | docs/PS4.md: what software FMA costs, a game-sized image, the state o… | 1 | 0 docs/tests/CI |
| 🆕 new | [`c82bfac9`](https://github.com/soyjxck/ps3recomp/commit/c82bfac919ba645a2deae4113a503dff27fa5a0a) | 2026-12-11 | PlayStation 4: the instruction check names SSE4a, which the console has | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`63671562`](https://github.com/soyjxck/ps3recomp/commit/63671562c33e5413c62b60640572025dfa7b46d1) | 2026-12-11 | PlayStation 4: what the PlayStation 5 taught, an instruction check, f… | 9 | 2 renderer/runtime |
| 🆕 new | [`3ae466af`](https://github.com/soyjxck/ps3recomp/commit/3ae466af20f08e91a1a861b53a91f0d2724c22a8) | 2026-12-11 | docs/PS4.md: packages with a game in them, the two folders, a PlaySta… | 1 | 0 docs/tests/CI |
| 🆕 new | [`7be22712`](https://github.com/soyjxck/ps3recomp/commit/7be2271204f9a956cc0ed8d78fbc4fe23cb5948f) | 2026-12-11 | PlayStation 4: PkgTool writes a long path table as it writes every file | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`0212e1c7`](https://github.com/soyjxck/ps3recomp/commit/0212e1c76364d64b30749ab45fabc827563d4c38) | 2026-12-11 | PlayStation 4: PkgTool gains pkg_compare, a package against its sourc… | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`59290068`](https://github.com/soyjxck/ps3recomp/commit/5929006810ede0d324ba8ce3b665af5cf987a816) | 2026-12-11 | PlayStation 4: package.sh can leave the title as a folder too | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`051c5fad`](https://github.com/soyjxck/ps3recomp/commit/051c5fad63fd07ae194f71650c478f7a8b3ca20a) | 2026-12-11 | PlayStation 4: the content folder is /app0, the data folder /data/<ti… | 1 | 2 renderer/runtime |
| 🆕 new | [`ab563606`](https://github.com/soyjxck/ps3recomp/commit/ab5636063e510bcaac5769fe65afef8f0846ac37) | 2026-12-11 | PlayStation 4: PkgTool built from LibOrbisPkg's source, for packages … | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`d16c9a3b`](https://github.com/soyjxck/ps3recomp/commit/d16c9a3b05fe0e3b1b3080767996c8ea030759ab) | 2026-12-11 | PlayStation 4: the thread wrapper declares pthread_attr_getstackaddr … | 1 | 2 renderer/runtime |
| 🆕 new | [`8f1f1b42`](https://github.com/soyjxck/ps3recomp/commit/8f1f1b4239e5a4d095624d392368c3443454d06a) | 2026-12-11 | PlayStation 4: a granule the kernel will not close stays open | 2 | 2 renderer/runtime |
| 🆕 new | [`d36e2f6e`](https://github.com/soyjxck/ps3recomp/commit/d36e2f6e516e41bce8119008cba34cd94ba4059b) | 2026-12-11 | rsx_replay as a console runs it, on Linux (hosttest); the guard's start | 4 | 2 renderer/runtime |
| 🆕 new | [`69e619b2`](https://github.com/soyjxck/ps3recomp/commit/69e619b2131309806d43ab9d6eda4c20a57adb0f) | 2026-12-11 | PlayStation 4: the fault frame's layout is asserted at compile time | 2 | 2 renderer/runtime |
| 🆕 new | [`c1cc918c`](https://github.com/soyjxck/ps3recomp/commit/c1cc918ca3eaab90e44c68d9044b03bad8f058c5) | 2026-12-11 | docs/PS4.md: the PlayStation 4 build | 1 | 0 docs/tests/CI |
| 🆕 new | [`fd12a696`](https://github.com/soyjxck/ps3recomp/commit/fd12a6960c6e06fc24bddfcd72a92081b7b3b619) | 2026-12-11 | PlayStation 4 titles: the self-test, the replay tool, packages | 7 | 2 runtime (unmatched) |
| 🆕 new | [`3741baf4`](https://github.com/soyjxck/ps3recomp/commit/3741baf4fac2105ad1af90bf9a4481b3aa217e8b) | 2026-12-11 | PlayStation 4: the console behind the host layer, and its toolchain | 18 | 3 values a title reads |
| 🆕 new | [`0a70971e`](https://github.com/soyjxck/ps3recomp/commit/0a70971eb19c7cbd60ece13ee43ce70434e4148a) | 2026-12-11 | Draw engine: the texture mutation hash in CRC32C on ARMv8 | 1 | 2 renderer/runtime |
| 🆕 new | [`d0faa7dd`](https://github.com/soyjxck/ps3recomp/commit/d0faa7dd4f17653259c6af49a526bccb96eb26de) | 2026-12-11 | Switch: the window lets go of a swap chain's buffers before they are … | 2 | 2 renderer/runtime |
| 🆕 new | [`7a30106a`](https://github.com/soyjxck/ps3recomp/commit/7a30106a3c1e2b1b29ea57eb8f25fdf9ef065837) | 2026-12-11 | Switch: a sampling profiler (PS3_SWITCH_PROFILE) | 3 | 2 renderer/runtime |
| 🆕 new | [`899d1038`](https://github.com/soyjxck/ps3recomp/commit/899d1038784e6c34f03d7468572f948eca04e976) | 2026-12-11 | Switch: the sound's SPU task at priority 0x24, as on Windows and macOS | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`c539cb8e`](https://github.com/soyjxck/ps3recomp/commit/c539cb8e1e0ea5942cf45adec2204f09b7372226) | 2026-12-11 | SPU regions on AArch64 with GCC 12 and later (the Switch) | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`b1dfc90e`](https://github.com/soyjxck/ps3recomp/commit/b1dfc90e66ad420106fad7ace01b9fcb354963df) | 2026-12-11 | Consoles: the log buffered from ps3_console_init, as a desktop's is f… | 5 | 2 renderer/runtime |
| 🆕 new | [`03996a3d`](https://github.com/soyjxck/ps3recomp/commit/03996a3dc89ade08b624d1ffc2d400d73361a9f5) | 2026-12-11 | PS5: the sound's threads raised, as on Windows, macOS and the Switch | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`f0d2d3dd`](https://github.com/soyjxck/ps3recomp/commit/f0d2d3dd52bc763c85254a86a5573aff4ade0505) | 2026-12-11 | lwmutex: the consoles wait on the lock word too; LWM_COUNT and PS3_ME… | 1 | 2 renderer/runtime |
| 🆕 new | [`2f1044c7`](https://github.com/soyjxck/ps3recomp/commit/2f1044c72c4be5ba3c970b7fbe98eb3a02d89db6) | 2026-12-11 | D3D12: the encoder thread on by default (RSX_ENCODE_THREAD=0 turns it… | 2 | 2 renderer/runtime |
| 🆕 new | [`00f1fc24`](https://github.com/soyjxck/ps3recomp/commit/00f1fc244ba3b6305d788f567baec59454941b60) | 2026-12-11 | Vulkan engine on Windows: the pipeline list's warm-up and the driver … | 2 | 2 renderer/runtime |
| 🆕 new | [`0d1bc5c4`](https://github.com/soyjxck/ps3recomp/commit/0d1bc5c4839f98c39b4f00b48c3e2b6a5d56e574) | 2026-12-11 | Build: PS3RECOMP_X86_LEVEL, the runtime's own code at a port's x86-64… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`ed0065cd`](https://github.com/soyjxck/ps3recomp/commit/ed0065cdfa0c5a4e33b6f030d62d65bc2af44db6) | 2026-12-11 | Build: floating-point contraction off under clang-cl too | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`9e77caf5`](https://github.com/soyjxck/ps3recomp/commit/9e77caf597549a3152ec3d8e425786095ea6e826) | 2026-12-11 | rsx engines: the query fence without the wait on D3D12 and Vulkan (RS… | 3 | 2 renderer/runtime |
| 🆕 new | [`cc4b9a3e`](https://github.com/soyjxck/ps3recomp/commit/cc4b9a3eec5b1133bed907275cbd8d77d47b1cc9) | 2026-12-11 | vm_watch: the adaptive quarantine on Android only, by default | 1 | 2 renderer/runtime |
| 🆕 new | [`c3faee6f`](https://github.com/soyjxck/ps3recomp/commit/c3faee6fe6c930601ae2ab929d042606ac6c0880) | 2026-12-11 | Vulkan engine: a lost surface on Windows or a console gets its chain … | 1 | 2 renderer/runtime |
| 🆕 new | [`813e97ff`](https://github.com/soyjxck/ps3recomp/commit/813e97ffaea9c7530d2f48766b8ecc6f1e3c7545) | 2026-12-11 | vm_watch: unarm evicted textures and add adaptive hot-page quarantine | 4 | 2 renderer/runtime |
| 🆕 new | [`c2392e37`](https://github.com/soyjxck/ps3recomp/commit/c2392e3760d09644ebd7c7687bde812bbefdec46) | 2026-12-11 | Vulkan on Android: non-blocking surface recovery and shared pipeline … | 2 | 2 renderer/runtime |
| 🆕 new | [`6f55072c`](https://github.com/soyjxck/ps3recomp/commit/6f55072c156d43b06179955b3efa0c9d5a0f4c0d) | 2026-12-11 | Vulkan engine: a surface is made again only where SDL can make one | 1 | 2 renderer/runtime |
| 🆕 new | [`50c65104`](https://github.com/soyjxck/ps3recomp/commit/50c65104b6d606319477abea3a62a82bb86fc7b0) | 2026-12-11 | Vulkan on Android: the surface back after a resume, the PSO cache, cl… | 4 | 2 renderer/runtime |
| 🆕 new | [`fb4b20d2`](https://github.com/soyjxck/ps3recomp/commit/fb4b20d2f8b3fe72f0741c023c2f7926d1fc2608) | 2026-12-11 | Vulkan: a finger on the screen is not a mouse button | 1 | 2 renderer/runtime |
| 🆕 new | [`fd3f38f8`](https://github.com/soyjxck/ps3recomp/commit/fd3f38f8e55f30021df289e1c4bfc4880bb46dec) | 2026-12-11 | vm_watch: unarm a freed block's pages | 3 | 3 values a title reads |
| 🆕 new | [`7b7460b1`](https://github.com/soyjxck/ps3recomp/commit/7b7460b1ef11be1632b461e9d051342285031277) | 2026-12-11 | Streamline: RSX_SL_LOG=1 shows its information lines too | 1 | 2 renderer/runtime |
| 🆕 new | [`869d0350`](https://github.com/soyjxck/ps3recomp/commit/869d0350d5e55a87632ce4ec4785db50e31f3440) | 2026-12-11 | Streamline: frame-based tagging asked for, the picture's area tagged … | 1 | 2 renderer/runtime |
| 🆕 new | [`aab2eef4`](https://github.com/soyjxck/ps3recomp/commit/aab2eef4a058f7c3239fe796377eff985c96f8d3) | 2026-12-11 | D3D12: the built-in upscaler's sharpening takes RSX_UPSCALE_SHARPNESS… | 1 | 2 renderer/runtime |
| 🆕 new | [`5c2f378c`](https://github.com/soyjxck/ps3recomp/commit/5c2f378cb36f05c8efd9638919543185ed2a93de) | 2026-12-11 | D3D12: DLSS Frame Generation and Reflex through NVIDIA Streamline, DL… | 7 | 2 renderer/runtime |
| 🆕 new | [`e787ddec`](https://github.com/soyjxck/ps3recomp/commit/e787ddecd0c505ce6e0ce8f6453b039ff96025d2) | 2026-12-11 | Vulkan engine on Linux: where the free cursor is over the window | 2 | 2 renderer/runtime |
| 🆕 new | [`d4a57307`](https://github.com/soyjxck/ps3recomp/commit/d4a573079f51d55ae5a3477a0d5295c5b2fd997a) | 2026-12-10 | Vulkan engine on Android: an unturned swap chain where the surface is… | 2 | 2 renderer/runtime |
| 🆕 new | [`7c346c0a`](https://github.com/soyjxck/ps3recomp/commit/7c346c0a92ba33eaed138d50af35bc02c787aa61) | 2026-12-09 | SPU regions on AArch64: the compiled SPU functions in NEON | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`008d5fba`](https://github.com/soyjxck/ps3recomp/commit/008d5fba5cf21039bf4705a12127bdb86caae2dd) | 2026-12-09 | Metal: guest shaders get safe math with fast library functions on mac… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`3a2bd72c`](https://github.com/soyjxck/ps3recomp/commit/3a2bd72c35b7b5b5a5d487c38ac5746ecab7c586) | 2026-12-09 | SPU: the pending transfer is the context's on macOS too | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`42484cf7`](https://github.com/soyjxck/ps3recomp/commit/42484cf7572c22053d4ed7be475db26c2a128a03) | 2026-12-09 | sys_lwmutex on macOS: wait on the lock word too, queue after 1 ms | 2 | 2 renderer/runtime |
| 🆕 new | [`625add28`](https://github.com/soyjxck/ps3recomp/commit/625add28a7207841e151559f7f9ee17ba59c9e52) | 2026-12-09 | rsx_replay on Linux, through the Vulkan draw engine | 2 | 2 renderer/runtime |
| 🆕 new | [`8042959b`](https://github.com/soyjxck/ps3recomp/commit/8042959b2f116ae6e98bfc45d8d08f3532c37817) | 2026-12-09 | Vertex constants: the rows a program names, staged alone (Vulkan) | 1 | 2 renderer/runtime |
| 🆕 new | [`5c39baed`](https://github.com/soyjxck/ps3recomp/commit/5c39baed497a7f8f7c8e74844fb31c38772c5a70) | 2026-12-09 | Linux: the present pace and the idle encoder spin less | 2 | 2 renderer/runtime |
| 🆕 new | [`5021064b`](https://github.com/soyjxck/ps3recomp/commit/5021064b04cd8ee0fc66bd837a4e8db880879523) | 2026-12-09 | Vertex constants: the rows a program names, staged alone (Metal) | 3 | 2 renderer/runtime |
| 🆕 new | [`7570fb2a`](https://github.com/soyjxck/ps3recomp/commit/7570fb2a498607e51f663efcee1583184186ab33) | 2026-12-09 | Metal: a draw's texture and sampler slots without ARC traffic | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`d0589a0e`](https://github.com/soyjxck/ps3recomp/commit/d0589a0e16cd08dd00ae654c6f5dc9fb2ef3ddd3) | 2026-12-09 | Metal: a draw sets only the encoder state that changed | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`7ea15850`](https://github.com/soyjxck/ps3recomp/commit/7ea15850b637bc164e9280701522a2730ef2b2c0) | 2026-12-09 | vm_watch: no clock read for a texture whose pages are all watched; ma… | 1 | 2 renderer/runtime |
| 🆕 new | [`20d4c627`](https://github.com/soyjxck/ps3recomp/commit/20d4c62752ca0ee5a6b27935f8c8ad5274d95359) | 2026-12-09 | Metal: RSX_PASS_LABELS names each encoder for GPU traces; RSX_PASS_SP… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`38f7b96b`](https://github.com/soyjxck/ps3recomp/commit/38f7b96bcd3c14a97e5d4d91c0125d839932956d) | 2026-12-09 | Switch: threads on every core, a report of their time, their names, a… | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`dc872df2`](https://github.com/soyjxck/ps3recomp/commit/dc872df24f9bcba6ac6213d0555683a2ed5b2b1c) | 2026-12-09 | Switch: a line before each guest range committed up front, and the ti… | 1 | 2 renderer/runtime |
| 🆕 new | [`97dd15b1`](https://github.com/soyjxck/ps3recomp/commit/97dd15b16771d01e0e75890362a73ef1212875df) | 2026-12-09 | Switch: the exception entry moves to the interrupted stack (the kerne… | 1 | 2 renderer/runtime |
| 🆕 new | [`bb631222`](https://github.com/soyjxck/ps3recomp/commit/bb63122286203823fa6310b9b7c84662d620de9c) | 2026-12-09 | docs/SWITCH.md: the game's first fight with its music in Ryujinx | 1 | 0 docs/tests/CI |
| 🆕 new | [`8ad14a73`](https://github.com/soyjxck/ps3recomp/commit/8ad14a737c274e0e0321a80f8d4315dee6f5d630) | 2026-12-09 | docs/SWITCH.md: the test pad, and what ran on the console layer of De… | 1 | 0 docs/tests/CI |
| 🆕 new | [`4619a768`](https://github.com/soyjxck/ps3recomp/commit/4619a768b633cfca992d00865dac7427f1a3ddd2) | 2026-12-09 | Switch: chmod and fchmod succeed where there is no mode to set | 2 | 2 renderer/runtime |
| 🆕 new | [`c16f4cff`](https://github.com/soyjxck/ps3recomp/commit/c16f4cffaa1d84b0d0b922793816efff81482e0f) | 2026-12-09 | Switch: PS3_CONSOLE_PAD_FILE, presses for a run with no hand on the pad | 1 | 2 renderer/runtime |
| 🆕 new | [`d1805a50`](https://github.com/soyjxck/ps3recomp/commit/d1805a5088c8ff2d386c385ed7f9a9870adeae4c) | 2026-12-09 | Switch: pathconf answers the path and name limits | 2 | 2 renderer/runtime |
| 🆕 new | [`a351468f`](https://github.com/soyjxck/ps3recomp/commit/a351468fe00b658fa5de179693de306d10280aa8) | 2026-12-09 | Switch: sigsetjmp, siglongjmp and sigjmp_buf | 1 | 2 renderer/runtime |
| 🆕 new | [`939e81ea`](https://github.com/soyjxck/ps3recomp/commit/939e81ead8316e451323c62a3f08a78bafed01d9) | 2026-12-09 | Switch: the consoles' profiler is empty there | 1 | 2 renderer/runtime |
| 🆕 new | [`9c079860`](https://github.com/soyjxck/ps3recomp/commit/9c079860c0bb0e9b64f57d4bbea5388e20a97b4e) | 2026-12-09 | Switch: a break says where it came from; docs: thread-locals, SPU reg… | 3 | 2 renderer/runtime |
| 🆕 new | [`84069036`](https://github.com/soyjxck/ps3recomp/commit/84069036dfa9485868ac64a9d33cec8e32f02bbe) | 2026-12-09 | Switch: guest ranges committed up front on request (PS3_SWITCH_PRECOM… | 1 | 2 renderer/runtime |
| 🆕 new | [`b5d22822`](https://github.com/soyjxck/ps3recomp/commit/b5d2282254a6e4e44ce98126f2be304518f233c5) | 2026-12-09 | Switch: a file read commits its guest buffer where no fault does | 2 | 2 renderer/runtime |
| 🆕 new | [`011c7abe`](https://github.com/soyjxck/ps3recomp/commit/011c7abe633de8edc3a91b877a42625c33a102ee) | 2026-12-09 | Switch: the content folder is the title's folder on the SD card | 1 | 2 renderer/runtime |
| 🆕 new | [`1691be16`](https://github.com/soyjxck/ps3recomp/commit/1691be167a6a41ede3118e2b3d0f53c8af529b2e) | 2026-12-09 | Switch: the replay title is rsx_replay's console form | 3 | 2 renderer/runtime |
| 🆕 new | [`e0a076d0`](https://github.com/soyjxck/ps3recomp/commit/e0a076d01cf605b0fde24a9a27db40512ccbc238) | 2026-12-09 | Console hosts: a probe of the Vulkan driver; docs/SWITCH.md | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`3062d1c3`](https://github.com/soyjxck/ps3recomp/commit/3062d1c3dbea7cea009c810bd9507a5787c195af) | 2026-12-09 | Switch: the frame replay as a title, through the Vulkan draw engine | 7 | 2 renderer/runtime |
| 🆕 new | [`89f67ef0`](https://github.com/soyjxck/ps3recomp/commit/89f67ef04fdb4e4bdf937b8e46a199eee0bbab62) | 2026-12-09 | Switch: the display, the console self-test as a title, its dependencies | 8 | 2 renderer/runtime |
| 🆕 new | [`8f446dd6`](https://github.com/soyjxck/ps3recomp/commit/8f446dd69b50013a2f68cdcd20d0d7c678b2cdbc) | 2026-12-09 | Console hosts: Nintendo Switch homebrew (devkitA64, libnx) | 28 | 4 SPU/SPURS/threads |
| 🆕 new | [`d8c6b101`](https://github.com/soyjxck/ps3recomp/commit/d8c6b1012186409b120639c46e6da64e86254f09) | 2026-12-09 | SPU GETLLAR idle on Linux: 1 ms past 4096 looks, as Windows | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`336e47cf`](https://github.com/soyjxck/ps3recomp/commit/336e47cf030011a1224bb691d2103d08f56320b4) | 2026-12-08 | sys_lwmutex on Linux: wait on the lock word, queue after 1 ms | 2 | 2 renderer/runtime |
| 🆕 new | [`86c64291`](https://github.com/soyjxck/ps3recomp/commit/86c64291b9139d4239e1281997236b639de151f5) | 2026-12-08 | Present pacing on Linux: sleep to 0.3 ms before, not spin the last 1.… | 1 | 2 renderer/runtime |
| 🆕 new | [`abbcefd8`](https://github.com/soyjxck/ps3recomp/commit/abbcefd89b7e06b6e8a8da940a574d89dce67991) | 2026-12-08 | Direct3D 12 engine: a dropped draw's last-frame constants are its own… | 1 | 2 renderer/runtime |
| 🆕 new | [`11916aa0`](https://github.com/soyjxck/ps3recomp/commit/11916aa0cbb3f746f8aca1b87894d21e90c9a3fd) | 2026-12-08 | Vulkan engine: the warm-up reads the list also when a build opened it… | 1 | 2 renderer/runtime |
| 🆕 new | [`6dc8d6fc`](https://github.com/soyjxck/ps3recomp/commit/6dc8d6fcfc00c2b977489b5390004a9992fbe3c4) | 2026-12-08 | Metal: a dropped draw keeps its last-frame constants; object motion's… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`3ef954dc`](https://github.com/soyjxck/ps3recomp/commit/3ef954dccebf3f5072d49dd25f9889e9e9f83029) | 2026-12-08 | Metal: each surface's own motion for MetalFX, as the D3D12 engine's o… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`eb230d88`](https://github.com/soyjxck/ps3recomp/commit/eb230d88c86bdbbee7773fc41be11b0a69ea9621) | 2026-12-08 | Metal: the packed HDR plane and RSX_HDR_HUE, as the D3D12 and Vulkan … | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`69e56740`](https://github.com/soyjxck/ps3recomp/commit/69e567403f0d4470478a2e38cc82e88cb57fbd21) | 2026-12-08 | Metal: the free cursor over the window, for a port's own panel (rsx_m… | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`a2617ab9`](https://github.com/soyjxck/ps3recomp/commit/a2617ab91ea0bd6732c657b16257ea637ab2074f) | 2026-12-08 | Metal: MetalFX temporal upscaling (RSX_UPSCALE=metalfx), the D3D12 en… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`7479a936`](https://github.com/soyjxck/ps3recomp/commit/7479a9360c7a0daf5d1a8c510fdb029642141c49) | 2026-12-08 | Metal: RSX_UPSCALE=metalfx turns MetalFX's spatial upscaling on too | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`9a8a5995`](https://github.com/soyjxck/ps3recomp/commit/9a8a5995af0cd309c5d599c8adba6d5bed4659c8) | 2026-12-08 | Metal: the port's in-game layer over the window (rsx_overlay_set, RSX… | 2 | 2 renderer/runtime |
| 🆕 new | [`41ff824f`](https://github.com/soyjxck/ps3recomp/commit/41ff824f5241302795197623d44c2f9f32107f43) | 2026-12-07 | Vulkan engine: the warm-up threads' name and priority on desktop Linu… | 1 | 2 renderer/runtime |
| 🆕 new | [`57e529d3`](https://github.com/soyjxck/ps3recomp/commit/57e529d3149210cdb97759ae416657023072d336) | 2026-12-07 | Vulkan engine: the warm-up's progress for the shader bar, and the por… | 3 | 2 renderer/runtime |
| 🆕 new | [`2551c54a`](https://github.com/soyjxck/ps3recomp/commit/2551c54a449c30648b3b9d8de30c9ed938b2079f) | 2026-12-07 | Vulkan engine: a list of the pipelines built, warmed up while the tit… | 4 | 2 renderer/runtime |
| 🆕 new | [`38db3069`](https://github.com/soyjxck/ps3recomp/commit/38db3069412f946c7ab8ac116217503396a15027) | 2026-12-07 | Metal: the warm-up reports its progress and can be skipped (rsx_warmu… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`8da9aa28`](https://github.com/soyjxck/ps3recomp/commit/8da9aa2829be4bda000516c0ac7ec0ff72c3ae9d) | 2026-12-07 | RSX_QUERY_ASYNC on by default (where the backend has submit_fenced: M… | 2 | 2 renderer/runtime |
| 🆕 new | [`e4d5ede1`](https://github.com/soyjxck/ps3recomp/commit/e4d5ede1fa9243f15fb0340de2724676db217aef) | 2026-12-07 | RSX: the occlusion-query fence without the walker's wait (RSX_QUERY_A… | 5 | 3 values a title reads |
| 🆕 new | [`5ae44b64`](https://github.com/soyjxck/ps3recomp/commit/5ae44b64e3e614b999b8480701ad4d7715b6ebdb) | 2026-12-07 | Warm-up progress for a port's bar (rsx_warmup.h); the D3D12 pipeline … | 4 | 2 renderer/runtime |
| 🆕 new | [`8e18974e`](https://github.com/soyjxck/ps3recomp/commit/8e18974eb8aafaa29f9c3ec906cf6cd937391567) | 2026-12-07 | Draw engine: an opaque draw waits for its pipeline instead of being s… | 1 | 2 renderer/runtime |
| 🆕 new | [`a5e02fc0`](https://github.com/soyjxck/ps3recomp/commit/a5e02fc05930f525278f639ccf9b3df61b4f471f) | 2026-12-07 | D3D12 engine: a draw into a display buffer that tests depth or stenci… | 1 | 2 renderer/runtime |
| 🆕 new | [`83657b7a`](https://github.com/soyjxck/ps3recomp/commit/83657b7a6c59d16f9d719c5a887a9fb920f07b29) | 2026-12-07 | SPIR-V cache: keyed on the translator's source, not its compile time | 2 | 2 renderer/runtime |
| 🆕 new | [`99b74789`](https://github.com/soyjxck/ps3recomp/commit/99b74789bf9db55685a4749a18f17be99436a06c) | 2026-12-07 | Draw engine: pipelines built in the background on Linux too (ENG_ASYN… | 1 | 2 renderer/runtime |
| 🆕 new | [`43092f71`](https://github.com/soyjxck/ps3recomp/commit/43092f71689b98a4ba2705770c1e1cc4e4a7ab7d) | 2026-12-06 | D3D12 engine: a ReShade mode (RSX_RESHADE) | 2 | 2 renderer/runtime |
| 🆕 new | [`3eae12b0`](https://github.com/soyjxck/ps3recomp/commit/3eae12b0d350c4456162fc32e8980f0955d84006) | 2026-12-06 | cellMsgDialog: the dialogs told to a port that draws them (msgdialog_… | 3 | 3 values a title reads |
| 🆕 new | [`c9589725`](https://github.com/soyjxck/ps3recomp/commit/c958972540a46bee54ced229dff2ac0389e90a73) | 2026-12-06 | D3D12 engine: the scene's depth for the upscalers comes from draws of… | 3 | 2 renderer/runtime |
| 🆕 new | [`6bf01b93`](https://github.com/soyjxck/ps3recomp/commit/6bf01b93139794a6afafa969ff890676527ea19b) | 2026-12-06 | Frame generation: a scene under the title's loading screen is not han… | 2 | 2 renderer/runtime |
| 🆕 new | [`55de3514`](https://github.com/soyjxck/ps3recomp/commit/55de3514e7510a87a689b1e008b5cbb533f24dc5) | 2026-12-06 | Tests for the upscalers and frame generation: a held frame, frames in… | 4 | 2 renderer/runtime |
| 🆕 new | [`80cb3038`](https://github.com/soyjxck/ps3recomp/commit/80cb30381a9f028d8a3e49fa9970edc3959e39de) | 2026-12-06 | hosttest: a pad that a test presses through a file (PS3_CONSOLE_PAD_F… | 2 | 2 renderer/runtime |

## JonathanDC64/ps3recomp (since 2026-11-21)

### Releases: 2 to look at

Not listed: none.

| | Tag | Date | Name |
|---|---|---|---|
| 🆕 new | [des-0.14.0-11](https://github.com/JonathanDC64/ps3recomp/releases/tag/des-0.14.0-11) | 2026-11-28 | ps3recomp des-0.14.0-11 |
| 🆕 new | [des-0.14.0-10](https://github.com/JonathanDC64/ps3recomp/releases/tag/des-0.14.0-10) | 2026-11-26 | ps3recomp des-0.14.0-10 |

### Commits on `master` not in the trunk: 264 to look at

Not listed: 2 triaged: merged; 158 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`0f310a50`](https://github.com/JonathanDC64/ps3recomp/commit/0f310a502fbebde1564006d308c0a390eb391ab9) | 2026-12-13 | Object motion: a draw switched to other programs keeps its match | 2 | 2 renderer/runtime |
| 🆕 new | [`e11bbe44`](https://github.com/JonathanDC64/ps3recomp/commit/e11bbe446759cf99708cef848a264b2e9ee6efd2) | 2026-12-12 | rsxcore HDR10 for DLSS frame generation: no HDR10 metadata, as scRGB … | 1 | 2 renderer/runtime |
| 🆕 new | [`b36ae938`](https://github.com/JonathanDC64/ps3recomp/commit/b36ae93884ae80ad6e64ade5feff99a2ad6e6657) | 2026-12-12 | Problem report: the GPU's own time in its window | 10 | 2 renderer/runtime |
| 🆕 new | [`d032e1c6`](https://github.com/JonathanDC64/ps3recomp/commit/d032e1c602f2581930ea8ff7d77e002a98f9141d) | 2026-12-12 | Havok's job-queue poll sleeps until its lock moves by default (not on… | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`c581c473`](https://github.com/JonathanDC64/ps3recomp/commit/c581c4734f58e7d6ad37c155665b7b49f37b5a50) | 2026-12-12 | D3D12: three swap chain images, so V-sync no longer drops 60 fps to 40 | 3 | 2 renderer/runtime |
| 🆕 new | [`ef9f75a7`](https://github.com/JonathanDC64/ps3recomp/commit/ef9f75a7919f2c640c61f989fc3032f7987368ea) | 2026-12-12 | Havok's job-queue poll sleeps until its lock moves (knob) | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`6385e42c`](https://github.com/JonathanDC64/ps3recomp/commit/6385e42cf95c0b49ebc4d4c0fd563e9a1c6ea9b3) | 2026-12-12 | CI: unpack sccache with Python on Windows (the image has no unzip) | 1 | 0 docs/tests/CI |
| 🆕 new | [`62eef613`](https://github.com/JonathanDC64/ps3recomp/commit/62eef613804a547f44ba717d5526a565f645a97d) | 2026-12-11 | rsxcore: occlusion counts no longer drain the GPU | 3 | 2 renderer/runtime |
| 🆕 new | [`2b19f037`](https://github.com/JonathanDC64/ps3recomp/commit/2b19f03783cb730ced5e14dc3893767adaba5eec) | 2026-12-09 | Sharp hair: depth copies only where the texture is mostly solid | 2 | 2 renderer/runtime |
| 🆕 new | [`71fa35f4`](https://github.com/JonathanDC64/ps3recomp/commit/71fa35f4acb8e63c5247bed046b5fabecdd9135e) | 2026-12-09 | Vulkan frame generation: show the held frame from the GPU wait too | 5 | 2 renderer/runtime |
| 🆕 new | [`d2a67ab8`](https://github.com/JonathanDC64/ps3recomp/commit/d2a67ab869570951aa70437ec5f0d5dca15a8a83) | 2026-12-09 | AO: hold the temporal history to this frame's AO about the pixel | 1 | 2 renderer/runtime |
| 🆕 new | [`c694c707`](https://github.com/JonathanDC64/ps3recomp/commit/c694c70794857bcc6a2b72ef4777b8ae79435ba0) | 2026-12-09 | Soft passes: depth copies only for named readers, blended twins only … | 2 | 2 renderer/runtime |
| 🆕 new | [`4c3a5bee`](https://github.com/JonathanDC64/ps3recomp/commit/4c3a5bee618d5632a58ef9d0997d717ee4cf5c89) | 2026-12-09 | Contact shadows: read the shadow draws' constants from a CPU copy | 3 | 2 renderer/runtime |
| 🆕 new | [`38949590`](https://github.com/JonathanDC64/ps3recomp/commit/38949590b7ff0ef2f3f50449714334cb923f6309) | 2026-12-09 | Vulkan: cut a texture copy to both images, so a resize can't lose the… | 1 | 2 renderer/runtime |
| 🆕 new | [`37a65974`](https://github.com/JonathanDC64/ps3recomp/commit/37a65974c9446743edaf2f642ccc326c51e8cdfc) | 2026-12-09 | cellAtrac: a chunk size near 4 GB ends the header walk instead of loo… | 2 | 3 values a title reads |
| 🆕 new | [`1e3edf69`](https://github.com/JonathanDC64/ps3recomp/commit/1e3edf691ec01af05613b5a37facbb6bc4b1b3e7) | 2026-12-09 | Vulkan frame generation: every made frame shown, and Reflex sees the … | 4 | 2 renderer/runtime |
| 🆕 new | [`ea8636bb`](https://github.com/JonathanDC64/ps3recomp/commit/ea8636bba6744936e9bb8f6880737d44c3e73278) | 2026-12-08 | DLSS frame generation 3x and 4x on the Vulkan renderer | 4 | 2 renderer/runtime |
| 🆕 new | [`1befaa4b`](https://github.com/JonathanDC64/ps3recomp/commit/1befaa4b46ad8625cd4a2eb926fa078e917ae8af) | 2026-12-08 | Upscaler and frame generation on Vulkan everywhere: FSR on every plat… | 7 | 2 renderer/runtime |
| 🆕 new | [`a118e901`](https://github.com/JonathanDC64/ps3recomp/commit/a118e90196e55e0d8a633bf071453e9747c598cb) | 2026-12-08 | Frame generation on Vulkan: FSR 3.1 and DLSS, with our own pacer | 13 | 2 renderer/runtime |
| 🆕 new | [`9eb175c3`](https://github.com/JonathanDC64/ps3recomp/commit/9eb175c3bd527e9781777bcd92f182a2f7b34c2e) | 2026-12-08 | gpu layer: a second present queue, the swap chain's image count, and … | 6 | 2 renderer/runtime |
| 🆕 new | [`06b06343`](https://github.com/JonathanDC64/ps3recomp/commit/06b0634309d3c3d283d4d05208d269274a424aec) | 2026-12-08 | RSX_MV_BG: compile a motion-vector twin's shaders on the background b… | 5 | 2 renderer/runtime |
| 🆕 new | [`4f5c48af`](https://github.com/JonathanDC64/ps3recomp/commit/4f5c48af685a7f6c23500533b0357f8961c028bf) | 2026-12-06 | DLSS bridge (Vulkan): frame generation takes the picture's rectangle | 2 | 2 renderer/runtime |
| 🆕 new | [`3dc82eb8`](https://github.com/JonathanDC64/ps3recomp/commit/3dc82eb8aa61dda8867fdf1521f5dee83a5c6afb) | 2026-12-06 | DLSS bridge (Vulkan): frame generation takes the HUD-less picture | 2 | 2 renderer/runtime |
| 🆕 new | [`9aba5a75`](https://github.com/JonathanDC64/ps3recomp/commit/9aba5a75b815ce69e82affcf7bbaafa0f82dfafb) | 2026-12-06 | DLSS on the Vulkan renderer (Windows and Linux), through the bridge's… | 6 | 2 renderer/runtime |
| 🆕 new | [`d1feff2d`](https://github.com/JonathanDC64/ps3recomp/commit/d1feff2d7d75ff35b991807b5726d6c31e247d50) | 2026-12-06 | DLSS bridge: a Vulkan half (bridge_vk.c, des_dlss_vk.h), and a Linux … | 4 | 2 renderer/runtime |
| 🆕 new | [`0fa35048`](https://github.com/JonathanDC64/ps3recomp/commit/0fa350486a8dd65f09c2906d21cce67c55752f01) | 2026-12-06 | gpu_vk: an old validation layer's "unknown extension" note for comput… | 1 | 2 renderer/runtime |
| 🆕 new | [`cebba7df`](https://github.com/JonathanDC64/ps3recomp/commit/cebba7df6e6fd3614ce33be796848bec89214520) | 2026-12-06 | Upscaler row: its reason and footer from the renderer that runs | 8 | 2 renderer/runtime |
| 🆕 new | [`a97b7055`](https://github.com/JonathanDC64/ps3recomp/commit/a97b7055aaac67ed3658ac710461a5c223d9931e) | 2026-12-06 | rsxcore on Linux and the Mac: AMD's FidelityFX header compiles | 1 | 2 renderer/runtime |
| 🆕 new | [`ecc1c868`](https://github.com/JonathanDC64/ps3recomp/commit/ecc1c868d8f88b32f7ca0ff45e16465973c4e926) | 2026-12-06 | FSR 3.1 on Vulkan: AMD's upscaler through its Vulkan backend | 9 | 2 renderer/runtime |
| 🆕 new | [`fd106d74`](https://github.com/JonathanDC64/ps3recomp/commit/fd106d74cae36feb07050c6748b7fdd82dc6f2ab) | 2026-12-05 | rsxcore: Streamline's start on its thread reads no knob, and says why… | 1 | 2 renderer/runtime |
| 🆕 new | [`a01da720`](https://github.com/JonathanDC64/ps3recomp/commit/a01da7205238c1a6375dfbd7aa226bea77d83838) | 2026-12-05 | rsxcore: DLSS's start (and Streamline's) on a thread that begins when… | 5 | 2 renderer/runtime |
| 🆕 new | [`1dc344b6`](https://github.com/JonathanDC64/ps3recomp/commit/1dc344b6accfc383e6eb43a4eb45f543defda83b) | 2026-12-05 | rsxcore RSX_UPSCALE: no DLSS or FSR call in the batch after a window … | 7 | 2 renderer/runtime |
| 🆕 new | [`a7e70feb`](https://github.com/JonathanDC64/ps3recomp/commit/a7e70feb13ab32fd3d18fe062024b60086c7015a) | 2026-12-05 | test_rsx_fg_auto: the HUD-less picture's source rule and its value ag… | 1 | 0 docs/tests/CI |
| 🆕 new | [`74bd0739`](https://github.com/JonathanDC64/ps3recomp/commit/74bd0739e40cd17570da6efb88e2568e78fdec46) | 2026-12-05 | rsxcore RSX_FG with HDR: the HUD-less picture is made (FP16 split tar… | 4 | 2 renderer/runtime |
| 🆕 new | [`5802ba67`](https://github.com/JonathanDC64/ps3recomp/commit/5802ba67fea06d13eb789a60ffdf869a02a51a9b) | 2026-12-05 | rsxcore DLSS: an RGBA8 scene goes to DLSS as sRGB by default (RSX_DLS… | 1 | 2 renderer/runtime |
| 🆕 new | [`1d5ff572`](https://github.com/JonathanDC64/ps3recomp/commit/1d5ff5725e1a73ad4dbd82a999a3480deee67f68) | 2026-12-05 | rsxcore RSX_DLSS_LDR: knob for what colour an RGBA8 scene gives DLSS … | 3 | 2 renderer/runtime |
| 🆕 new | [`7fa82337`](https://github.com/JonathanDC64/ps3recomp/commit/7fa82337dc511fb8d2301f5b93ca9483885daa8d) | 2026-12-05 | rsxcore RSX_UI_RES: the display copy after a split no longer keeps th… | 2 | 2 renderer/runtime |
| 🆕 new | [`6d4cfa5c`](https://github.com/JonathanDC64/ps3recomp/commit/6d4cfa5c94bf2e0a462304cc9375ac3a4a805c68) | 2026-12-05 | rsxcore RSX_FG_LOG: DLSS frame generation says what its inputs are (t… | 1 | 2 renderer/runtime |
| 🆕 new | [`d00298d2`](https://github.com/JonathanDC64/ps3recomp/commit/d00298d22d79884122b2eb96a7a77325e7e6d38e) | 2026-12-05 | RSX_SHARPEN: the strength blends towards the clamped full push, so th… | 1 | 2 renderer/runtime |
| 🆕 new | [`46678cf6`](https://github.com/JonathanDC64/ps3recomp/commit/46678cf6858cad362c957c56704ae918669add32) | 2026-12-05 | UI split: a deferred scene needs frame-sized targets; log the target … | 1 | 2 renderer/runtime |
| 🆕 new | [`90241483`](https://github.com/JonathanDC64/ps3recomp/commit/90241483dbacee086dbf37e827e87e3ff0c6a2f8) | 2026-12-05 | RSX_SHARPEN: the output never passes the lowest or highest value of t… | 1 | 2 renderer/runtime |
| 🆕 new | [`3debafa0`](https://github.com/JonathanDC64/ps3recomp/commit/3debafa072ccf524b5ca59cb4a03434aae027383) | 2026-12-05 | rsxcore RSX_MV_REACH: on by default (0 turns it off); a gap under 1.1… | 4 | 2 renderer/runtime |
| 🆕 new | [`a1a1e974`](https://github.com/JonathanDC64/ps3recomp/commit/a1a1e974599469c7ebe1d0f05d1c63303623bcc0) | 2026-12-05 | rsxcore RSX_UI_RES: a menu frame with heads drawn into small targets … | 2 | 2 renderer/runtime |
| 🆕 new | [`57743a0d`](https://github.com/JonathanDC64/ps3recomp/commit/57743a0d4203f6aae3c3d1b1dc6f641d44f8311d) | 2026-12-05 | rsxcore rsxc_up_rules.h review fixes: DLSS's 33% floor is one rule (u… | 4 | 2 renderer/runtime |
| 🆕 new | [`7f3aa304`](https://github.com/JonathanDC64/ps3recomp/commit/7f3aa304593cc9be93df673a24d3b82ea941582d) | 2026-12-05 | rsxcore: rsxc_up_rule_fg_why, the frame generation rules for a menu's… | 3 | 2 renderer/runtime |
| 🆕 new | [`f4be9767`](https://github.com/JonathanDC64/ps3recomp/commit/f4be9767ab5807f5ea102b26689b47f16d9477a9) | 2026-12-05 | rsxcore: rsxc_up_rules.h, the upscaler and frame generation rules in … | 7 | 2 renderer/runtime |
| 🆕 new | [`389b97b8`](https://github.com/JonathanDC64/ps3recomp/commit/389b97b8febe67d815a04daa0d10346b4f89cdd3) | 2026-12-05 | rsxcore RSX_FG_REFLEX: the "Off in the settings" line is not said twi… | 1 | 2 renderer/runtime |
| 🆕 new | [`b8a4d938`](https://github.com/JonathanDC64/ps3recomp/commit/b8a4d938095bb23512982a3078be6e571e7ca45b) | 2026-12-05 | rsxcore RSX_FG_REFLEX=0: the menu's Off; DLSS frame generation keeps … | 1 | 2 renderer/runtime |
| 🆕 new | [`d24259bc`](https://github.com/JonathanDC64/ps3recomp/commit/d24259bc209427c234d5c3dc0f60a9d97bc37f11) | 2026-12-05 | pad_bg_start.h: wrap a comment line | 1 | 3 values a title reads |
| 🆕 new | [`bfc9f5c0`](https://github.com/JonathanDC64/ps3recomp/commit/bfc9f5c0af51b23d2ee7b97226ba2ab38be5b7b6) | 2026-12-05 | pad_bg_start: no wall-clock budgets in the test; start inline when no… | 3 | 3 values a title reads |
| 🆕 new | [`802440a6`](https://github.com/JonathanDC64/ps3recomp/commit/802440a650d7dc532448b30c2e1c5da3a1d77adc) | 2026-12-05 | cellPad: start SDL's gamepads on a thread of their own, never wait fo… | 4 | 3 values a title reads |
| 🆕 new | [`a92a9446`](https://github.com/JonathanDC64/ps3recomp/commit/a92a944624f84bce0f349fd926a87e32e57f7c5e) | 2026-12-05 | HDR with frame generation: review fixes | 2 | 2 renderer/runtime |
| 🆕 new | [`753553ef`](https://github.com/JonathanDC64/ps3recomp/commit/753553ef9db09df7f9c7eace433a5082fbb079d7) | 2026-12-05 | rsxcore HDR with frame generation: FSR 3.1 told the back buffer's enc… | 9 | 2 renderer/runtime |
| 🆕 new | [`096eac3f`](https://github.com/JonathanDC64/ps3recomp/commit/096eac3f5ff084466b7ee02ecfd3fa45c80211a3) | 2026-12-05 | rsxcore: up_drew's clock counts every presented batch, a 2D one too | 1 | 2 renderer/runtime |
| 🆕 new | [`afd572a7`](https://github.com/JonathanDC64/ps3recomp/commit/afd572a78094a49a0d9b3eae356623064ba96a1b) | 2026-12-05 | rsxcore: the batch's binds again after a prewarm's NGX create; one fl… | 2 | 2 renderer/runtime |
| 🆕 new | [`35537889`](https://github.com/JonathanDC64/ps3recomp/commit/355378893a4a12df9c546503f39acdaedb5b9aa5) | 2026-12-05 | rsxcore: DLSS's start and its feature made in a frame with no 3D scene | 2 | 2 renderer/runtime |
| 🆕 new | [`e3d416ac`](https://github.com/JonathanDC64/ps3recomp/commit/e3d416ac8083afde37f3ed1403c49f4f965b4308) | 2026-12-05 | rsxcore: rsxc_up_drawing, what the last scene was anti-aliased or ups… | 3 | 2 renderer/runtime |
| 🆕 new | [`b5e678e2`](https://github.com/JonathanDC64/ps3recomp/commit/b5e678e255de3dfec7dbdec8e37ac2ffb44e2ffb) | 2026-12-05 | rsxcore: RSX_DLSS_PRESET, the DLSS model asked for on every quality mode | 3 | 2 renderer/runtime |
| 🆕 new | [`9d689e3d`](https://github.com/JonathanDC64/ps3recomp/commit/9d689e3d279551f7c9e19648cd858cb8ca1eb53a) | 2026-12-05 | rsxcore RSX_MV_LOG: matches 5 m or more off split into single draws a… | 1 | 2 renderer/runtime |
| 🆕 new | [`7b9c3019`](https://github.com/JonathanDC64/ps3recomp/commit/7b9c301900e66dddda9cd1d5b57edad2ecaba190) | 2026-12-05 | rsxcore RSX_JITTER_FLIP: a second scene batch in one guest flip keeps… | 2 | 2 renderer/runtime |
| 🆕 new | [`87d10c2e`](https://github.com/JonathanDC64/ps3recomp/commit/87d10c2e376bf9d3ccd67e2bcce3e68c078777cf) | 2026-12-05 | rsxcore RSX_MV_REACH: the pairing guard's reach as a speed (5 m a 60t… | 4 | 2 renderer/runtime |
| 🆕 new | [`256555bc`](https://github.com/JonathanDC64/ps3recomp/commit/256555bc856c5c8ccf36d72b270f7394d934144c) | 2026-12-05 | rsx_replay: RSX_REPLAY_HZ=<n> holds each frame to 1/n s (a capped fra… | 1 | 0 docs/tests/CI |
| 🆕 new | [`4fbdb626`](https://github.com/JonathanDC64/ps3recomp/commit/4fbdb62615f77560ed2f41a0cfed9d5e54436f65) | 2026-12-05 | RSX_SHARPEN: a pixel with nothing to push, or a light past the squeez… | 1 | 2 renderer/runtime |
| 🆕 new | [`b8fcd7ee`](https://github.com/JonathanDC64/ps3recomp/commit/b8fcd7eef54e2b334c8e85947a3a9ddaf40db3a8) | 2026-12-05 | RSX_SHARPEN: stronger, and a reach that sees an upscaled picture's so… | 1 | 2 renderer/runtime |
| 🆕 new | [`d754bc28`](https://github.com/JonathanDC64/ps3recomp/commit/d754bc28f8439fb75a37ae42047b2416133e9b21) | 2026-12-05 | rsxcore RSX_FG: FSR 3.1 frame generation takes TAA, FSR and DLSS inpu… | 5 | 2 renderer/runtime |
| 🆕 new | [`2a4d4183`](https://github.com/JonathanDC64/ps3recomp/commit/2a4d4183a4acef51afb4046178e811d466964461) | 2026-12-05 | RSX_SHARPEN review fixes: engines sharpen when the pass will not, own… | 8 | 2 renderer/runtime |
| 🆕 new | [`ddd38a42`](https://github.com/JonathanDC64/ps3recomp/commit/ddd38a42a769e6d9822b15cab970b244d8e277ef) | 2026-12-05 | rsxcore: rsxc_up_why / rsxc_up_why_text, why FSR 3.1 or DLSS is not r… | 6 | 2 renderer/runtime |
| 🆕 new | [`259c57d9`](https://github.com/JonathanDC64/ps3recomp/commit/259c57d9ce9642f425339cba53898b49fe259132) | 2026-12-05 | rsxcore: RSX_SHARPEN, a sharpening pass after the upscaler or AA engine | 8 | 2 renderer/runtime |
| 🆕 new | [`b29603df`](https://github.com/JonathanDC64/ps3recomp/commit/b29603df936e676ba14dfc543bb34e7efdb71d48) | 2026-12-04 | rsxcore RSX_FG: the counter says "menu open" when the F1 menu opens w… | 2 | 2 renderer/runtime |
| 🆕 new | [`bed874ee`](https://github.com/JonathanDC64/ps3recomp/commit/bed874ee83d03ff34a840bfd6b2e1edacbbb63d6) | 2026-12-04 | rsxcore RSX_MV: the rate-scaled camera cut only for a move that conti… | 5 | 2 renderer/runtime |
| 🆕 new | [`1363033a`](https://github.com/JonathanDC64/ps3recomp/commit/1363033aa898e9036f9582673f42cab3b2bd9726) | 2026-12-04 | rsxcore RSX_MV: the camera cut is a rate, not a step (25 degrees / 2 … | 1 | 2 renderer/runtime |
| 🆕 new | [`c5f28e40`](https://github.com/JonathanDC64/ps3recomp/commit/c5f28e400e19fddeefb229b45ca15d9b107677ca) | 2026-12-04 | rsxcore RSX_MV: velocity for blended draws that blend by their own al… | 4 | 2 renderer/runtime |
| 🆕 new | [`9b43c608`](https://github.com/JonathanDC64/ps3recomp/commit/9b43c6089c08bc194e8a041925bb071a119160cc) | 2026-12-04 | rsxcore RSX_DLSS_AUTOEXP=0: DLSS without auto exposure (diagnostic kn… | 1 | 2 renderer/runtime |
| 🆕 new | [`f675975b`](https://github.com/JonathanDC64/ps3recomp/commit/f675975b48de97f9f51e43236da2993886fe7ba4) | 2026-12-04 | rsxcore RSX_MV_LOG: the camera's turn a batch, as a histogram (diagno… | 1 | 2 renderer/runtime |
| 🆕 new | [`59b60cd7`](https://github.com/JonathanDC64/ps3recomp/commit/59b60cd7ffd4493302d5b03f8e3fb4565c2e88bd) | 2026-12-04 | rsxcore RSX_MV_BLEND_LOG: count the blended draws that move by themse… | 1 | 2 renderer/runtime |
| 🆕 new | [`607c0a1b`](https://github.com/JonathanDC64/ps3recomp/commit/607c0a1bc5f40f0c9f1bc08bb7692d37899d8bcc) | 2026-12-04 | rsxcore RSX_FG: Auto with no frame rate cap needs no measuring; the F… | 3 | 2 renderer/runtime |
| 🆕 new | [`ab259ff8`](https://github.com/JonathanDC64/ps3recomp/commit/ab259ff8b3ce8fc2bdb9ea49a0de5fd26686d680) | 2026-12-04 | rsxcore RSX_FG: review fixes for the live switch and Auto's 45 fps rule | 4 | 2 renderer/runtime |
| 🆕 new | [`50955382`](https://github.com/JonathanDC64/ps3recomp/commit/50955382a5f4ce00c398f28294a1abaa1919ef5e) | 2026-12-04 | gpu_d3d12 swap: swap_replace builds the next swap chain from the plai… | 2 | 2 renderer/runtime |
| 🆕 new | [`1cafc3b7`](https://github.com/JonathanDC64/ps3recomp/commit/1cafc3b7b8a056c935a5384dbe28c2eb4b912b5e) | 2026-12-04 | rsxcore RSX_FG: live switching between Off, FSR 3.1 and DLSS, no restart | 3 | 2 renderer/runtime |
| 🆕 new | [`b3bd2b9c`](https://github.com/JonathanDC64/ps3recomp/commit/b3bd2b9c0ded1222b597c91115da0b3339c221b9) | 2026-12-04 | gpu_d3d12 swap: swap_replace uses the device's factory; a missing swa… | 2 | 2 renderer/runtime |
| 🆕 new | [`352226fe`](https://github.com/JonathanDC64/ps3recomp/commit/352226fe8ec07aa059932aafd3cab60409bf8f32) | 2026-12-04 | sl_bridge: optional des_sl_feature export (slSetFeatureLoaded) | 2 | 2 renderer/runtime |
| 🆕 new | [`680df3ec`](https://github.com/JonathanDC64/ps3recomp/commit/680df3ec6a6dfb30c1ed3177d0859a3263662404) | 2026-12-04 | rsxcore RSX_FG: Auto makes 3x or more only when the game draws 45 fps… | 3 | 2 renderer/runtime |
| 🆕 new | [`75e415ba`](https://github.com/JonathanDC64/ps3recomp/commit/75e415ba20f9d7dbdd9f18abec7983b8dd7438c7) | 2026-12-04 | rsxcore RSX_FG: diagnostics for the motion vectors and the extents DL… | 3 | 2 renderer/runtime |
| 🆕 new | [`f42e44d9`](https://github.com/JonathanDC64/ps3recomp/commit/f42e44d93efdf612b27ced2a583976c1e91d45eb) | 2026-12-04 | rsxcore RSX_FG: Auto with no cap makes frames only when the game cann… | 3 | 2 renderer/runtime |
| 🆕 new | [`3e960635`](https://github.com/JonathanDC64/ps3recomp/commit/3e960635411bb15e1134145ef5d1345d7b0765fd) | 2026-12-04 | rsxcore RSX_FG: no overlay repaint between the game's frames while fr… | 2 | 2 renderer/runtime |
| 🆕 new | [`adbdcd7d`](https://github.com/JonathanDC64/ps3recomp/commit/adbdcd7d93a51bedf27d286e5355c723d0f50b5f) | 2026-12-04 | rsxcore: rsx_fg_generated_count is rsxc_fg_generated_count | 1 | 2 renderer/runtime |
| 🆕 new | [`c8e5df2a`](https://github.com/JonathanDC64/ps3recomp/commit/c8e5df2a8ad483f0dc44b17bed26532198baf80a) | 2026-12-04 | rsxcore RSX_FG: the amount, Auto + fixed (RSX_FG_MULT), and getters f… | 7 | 2 renderer/runtime |
| 🆕 new | [`215eb82d`](https://github.com/JonathanDC64/ps3recomp/commit/215eb82d794b47c691c00ee4c039ea9cf991f8d0) | 2026-12-04 | rsxcore RSX_FG: comment wording in rsx_fg_shown_count | 1 | 2 renderer/runtime |
| 🆕 new | [`c9d27359`](https://github.com/JonathanDC64/ps3recomp/commit/c9d27359e54b98f754e317ff6123f5440f0980c0) | 2026-12-04 | rsxcore RSX_FG: rsx_fg_shown_count, the frames really presented (DXGI… | 1 | 2 renderer/runtime |
| 🆕 new | [`4533d2e1`](https://github.com/JonathanDC64/ps3recomp/commit/4533d2e1765114c13066f9516d64b304b3772f6d) | 2026-12-04 | rsxcore RSX_FG=2/3/4: the log line says why DLSS-G made no frames; RS… | 1 | 2 renderer/runtime |
| 🆕 new | [`d61e1c46`](https://github.com/JonathanDC64/ps3recomp/commit/d61e1c4625e78a60e53eb3b548eaf92ec061fa47) | 2026-12-04 | rsxcore RSX_FG=2/3/4: check NVIDIA's signature on sl.interposer.dll b… | 1 | 2 renderer/runtime |
| 🆕 new | [`c2288eff`](https://github.com/JonathanDC64/ps3recomp/commit/c2288effd608dedd0f7d3e598d482ddf5d05042a) | 2026-12-04 | rsxcore: RSX_FG=2/3/4, DLSS frame generation through Streamline (D3D12) | 17 | 2 renderer/runtime |
| 🆕 new | [`4580faeb`](https://github.com/JonathanDC64/ps3recomp/commit/4580faeb6a341cbceaed116e88828bd108790445) | 2026-12-04 | rsxcore RSX_FG: configure before prepare; safer start and shutdown | 3 | 2 renderer/runtime |
| 🆕 new | [`2554e9c5`](https://github.com/JonathanDC64/ps3recomp/commit/2554e9c505ee53c4ec184ab5742b87fffc5d043d) | 2026-12-04 | rsxcore: RSX_FG=1, FSR 3.1 frame generation (D3D12) | 11 | 2 renderer/runtime |
| 🆕 new | [`728589e5`](https://github.com/JonathanDC64/ps3recomp/commit/728589e5b45bec5396b910cc864625b6bf9ced2a) | 2026-12-04 | rsxcore/ffx: FidelityFX frame generation API headers (SDK 2.4.0, MIT) | 4 | 2 renderer/runtime |
| 🆕 new | [`0725d035`](https://github.com/JonathanDC64/ps3recomp/commit/0725d035d10f4423df21032d4d1a93e43bc8dc61) | 2026-12-04 | rsxcore: RSX_UPSCALE, the 3D picture below the window's size, brought… | 11 | 2 renderer/runtime |
| 🆕 new | [`ea302ad3`](https://github.com/JonathanDC64/ps3recomp/commit/ea302ad31477ca1f5ee52e8322697bc2ee12bb8c) | 2026-12-04 | UI split: a fixed size is capped like the window's; T' freed on an ea… | 1 | 2 renderer/runtime |
| 🆕 new | [`c3249798`](https://github.com/JonathanDC64/ps3recomp/commit/c3249798f27fd7e862e9d94abdd84d417b2abcd7) | 2026-12-04 | DLAA: NVIDIA DLSS as native AA (RSX_AA=5), through our bridge DLL | 21 | 2 renderer/runtime |
| 🆕 new | [`b0ab896e`](https://github.com/JonathanDC64/ps3recomp/commit/b0ab896efca7f3adc387bf8cd9639708eaceee6e) | 2026-12-03 | FSR: look for AMD's DLLs again after a setenv | 1 | 2 renderer/runtime |
| 🆕 new | [`15d452da`](https://github.com/JonathanDC64/ps3recomp/commit/15d452daf37f8480ab2b445907087ad44f1e87cb) | 2026-12-03 | rsxcore: RSX_AA=4, AMD FSR 3.1 native AA in place of TAA (off by defa… | 16 | 2 renderer/runtime |
| 🆕 new | [`3ac542b5`](https://github.com/JonathanDC64/ps3recomp/commit/3ac542b5e944e0133f948a09fcf1917a39cf0d9d) | 2026-12-03 | rsxcore: RSX_BLEND_DEPTH, soft edges give their depth to later depth … | 4 | 2 renderer/runtime |
| 🆕 new | [`8b3c7eba`](https://github.com/JonathanDC64/ps3recomp/commit/8b3c7eba4501f98fc50856e8e569647f7fb2748a) | 2026-12-03 | rsxcore: RSX_CS contact shadows reach 0.15, strength 0.3 | 1 | 2 renderer/runtime |
| 🆕 new | [`5d0b690e`](https://github.com/JonathanDC64/ps3recomp/commit/5d0b690ee052aae16f2205add88fa9df54e67de3) | 2026-12-03 | rsxcore: RSX_CS keeps the light steady as the camera turns | 1 | 2 renderer/runtime |
| 🆕 new | [`7790cf4a`](https://github.com/JonathanDC64/ps3recomp/commit/7790cf4abab2dcafc7331b80c5f389abac97aad8) | 2026-12-03 | rsxcore: RSX_SHADOW_SOFT variants build in the background | 2 | 2 renderer/runtime |
| 🆕 new | [`b15eb14f`](https://github.com/JonathanDC64/ps3recomp/commit/b15eb14f7cb7839b153822fbadda3e0b19eb6c6e) | 2026-12-03 | rsxcore: frames in flight on the D3D12 route by default | 2 | 2 renderer/runtime |
| 🆕 new | [`86137864`](https://github.com/JonathanDC64/ps3recomp/commit/86137864539569483ee526e9eca07ff61a85608c) | 2026-12-03 | rsxcore: RSX_CS, the atlas test at half size on integrated GPUs | 1 | 2 renderer/runtime |
| 🆕 new | [`df122a93`](https://github.com/JonathanDC64/ps3recomp/commit/df122a934b6497e0357ef7d603f36e040b3b085d) | 2026-12-03 | rsxcore: RSX_CS, contact shadows toward the shadow light (off by defa… | 5 | 2 renderer/runtime |
| 🆕 new | [`9c7a15cd`](https://github.com/JonathanDC64/ps3recomp/commit/9c7a15cdf2688df3fbf36b26db406a476d4bb5e4) | 2026-12-03 | rsxcore: RSX_MBLUR tile max in two passes (row, then column) | 3 | 2 renderer/runtime |
| 🆕 new | [`ccdb6f74`](https://github.com/JonathanDC64/ps3recomp/commit/ccdb6f7434a36eaafab0cce7498fb7275f605502) | 2026-12-03 | Object motion: no match that cannot be the same object (RSX_MV_GUARD) | 2 | 2 renderer/runtime |
| 🆕 new | [`94521483`](https://github.com/JonathanDC64/ps3recomp/commit/94521483de2c7f2624e4eb9b439a3cb247f8bbb3) | 2026-12-03 | TAA: the history's depth check in view depth on both sides | 1 | 2 renderer/runtime |
| 🆕 new | [`4a0f9d9b`](https://github.com/JonathanDC64/ps3recomp/commit/4a0f9d9b98e00c321722b99ebde9e12f61e18d49) | 2026-12-03 | RSX_AO_QUALITY: 8 steps on every level, so a higher level is never li… | 1 | 2 renderer/runtime |
| 🆕 new | [`341c97a8`](https://github.com/JonathanDC64/ps3recomp/commit/341c97a8c8b55cf83a8b22f28658f4bce4352e8f) | 2026-12-03 | RSX_MV: build missing motion-vector twins in the background | 5 | 2 renderer/runtime |
| 🆕 new | [`f63bdbea`](https://github.com/JonathanDC64/ps3recomp/commit/f63bdbea740dd8d82814f62ee192c26de7960e25) | 2026-12-03 | RSX_AO_QUALITY: four quality levels for ambient occlusion | 1 | 2 renderer/runtime |
| 🆕 new | [`387fd54d`](https://github.com/JonathanDC64/ps3recomp/commit/387fd54d2d894d576fdbeaca54d81477b77f8262) | 2026-12-03 | rsxcore: RSX_SHADOW_SOFT, each tap compares the receiver's own depth … | 1 | 2 renderer/runtime |
| 🆕 new | [`de34fa62`](https://github.com/JonathanDC64/ps3recomp/commit/de34fa624757b12df53f81847ababb06e21bc248) | 2026-12-03 | rsxcore: RSX_SHADOW_SOFT, each of the nine taps reads its whole step | 2 | 2 renderer/runtime |
| 🆕 new | [`c1268144`](https://github.com/JonathanDC64/ps3recomp/commit/c1268144991a96c8b50769ad63996467b6d79b0b) | 2026-12-03 | rsxcore: RSX_SHADOW_SOFT only where a depth surface is bound on the s… | 1 | 2 renderer/runtime |
| 🆕 new | [`e2da1865`](https://github.com/JonathanDC64/ps3recomp/commit/e2da186572af6c577fe7c5387ceb60511b48ba7e) | 2026-12-03 | rsxcore: RSX_SHADOW_SOFT, a shadow unit's sampler is rsx_sampN; tests | 4 | 2 renderer/runtime |
| 🆕 new | [`6097b3ba`](https://github.com/JonathanDC64/ps3recomp/commit/6097b3ba4f6a89d6360f5a5211a6654068922373) | 2026-12-03 | rsxcore: RSX_SHADOW_SOFT, soft shadow edges (a rotated 9-tap filter) | 4 | 2 renderer/runtime |
| 🆕 new | [`e608f4ca`](https://github.com/JonathanDC64/ps3recomp/commit/e608f4ca819ac4f00e745d969675e60a8f343b28) | 2026-12-03 | rsxcore: RSX_UI_RES split follows the Sharp filter going up | 1 | 2 renderer/runtime |
| 🆕 new | [`8af278cd`](https://github.com/JonathanDC64/ps3recomp/commit/8af278cdea0af46d9114ef70803e01665568a427) | 2026-12-03 | rsxcore: RSX_UI_RES split averages the footprint when going down | 1 | 2 renderer/runtime |
| 🆕 new | [`76a0e7ea`](https://github.com/JonathanDC64/ps3recomp/commit/76a0e7ea30557ad8eb5ed8942988e9e06f531a85) | 2026-12-03 | rsxcore: RSX_UI_RES, review fixes | 5 | 2 renderer/runtime |
| 🆕 new | [`cdc8e3b3`](https://github.com/JonathanDC64/ps3recomp/commit/cdc8e3b3d56a431e42fd5db24b7379b073b465a0) | 2026-12-03 | rsxcore: RSX_UI_RES, 2D frames at the UI's size too | 2 | 2 renderer/runtime |
| 🆕 new | [`561f2c73`](https://github.com/JonathanDC64/ps3recomp/commit/561f2c7319b31d7479dd699ef0106df7dd136563) | 2026-12-03 | rsxcore: RSX_UI_RES, the HUD and menus at the display buffers' size | 6 | 2 renderer/runtime |
| 🆕 new | [`398b9ac1`](https://github.com/JonathanDC64/ps3recomp/commit/398b9ac109585f20b49921f57974001d295b1e4f) | 2026-12-03 | rsxcore: TAA's RCAS gets its noise term | 1 | 2 renderer/runtime |
| 🆕 new | [`aa460411`](https://github.com/JonathanDC64/ps3recomp/commit/aa460411203c656e843d178fc6e8ef155ade2443) | 2026-12-03 | rsxcore: TAA, fixes from a second read | 3 | 2 renderer/runtime |
| 🆕 new | [`53a01adf`](https://github.com/JonathanDC64/ps3recomp/commit/53a01adff566156a8d64d4ce3db932d38798270f) | 2026-12-03 | rsxcore: TAA (RSX_AA=3), temporal anti-aliasing at the split | 6 | 2 renderer/runtime |
| 🆕 new | [`81795e43`](https://github.com/JonathanDC64/ps3recomp/commit/81795e43e5f4507b922fd53f90119694089c48b0) | 2026-12-03 | rsxcore: RSX_MBLUR review fixes (copy state, guards, tile size) | 2 | 2 renderer/runtime |
| 🆕 new | [`133a1574`](https://github.com/JonathanDC64/ps3recomp/commit/133a1574eb7b737cd431002c494e451680ac943a) | 2026-12-03 | rsxcore: RSX_MBLUR keeps four table regions (the goldens stand) | 3 | 2 renderer/runtime |
| 🆕 new | [`5335712c`](https://github.com/JonathanDC64/ps3recomp/commit/5335712cd5cd372e486ea5913b07995eebd0710c) | 2026-12-03 | rsxcore: RSX_MBLUR, motion blur along each pixel's own motion (off by… | 7 | 2 renderer/runtime |
| 🆕 new | [`c1ba62a1`](https://github.com/JonathanDC64/ps3recomp/commit/c1ba62a1665dd03f7174e17ba52bf37e6ee7989f) | 2026-12-03 | rsxcore: RSX_AO, history only where the cameras match (review) | 4 | 2 renderer/runtime |
| 🆕 new | [`b615c1ae`](https://github.com/JonathanDC64/ps3recomp/commit/b615c1ae906e7b416f6694b128c9e140577f79e7) | 2026-12-03 | rsxcore: RSX_AO, ambient occlusion on the 3D scene (off by default) | 10 | 2 renderer/runtime |
| 🆕 new | [`ee562ab4`](https://github.com/JonathanDC64/ps3recomp/commit/ee562ab4f62faff217f0e3e79710b42ec02470a6) | 2026-12-03 | rsx_replay: RSX_REPLAY_FLIP=1 ends each frame with the title's flip | 1 | 0 docs/tests/CI |
| 🆕 new | [`6cf464ba`](https://github.com/JonathanDC64/ps3recomp/commit/6cf464ba737254aebad9773183d712edb315e450) | 2026-12-03 | rsxcore: motion vectors, fixes from a second read | 9 | 2 renderer/runtime |
| 🆕 new | [`8b7ae2af`](https://github.com/JonathanDC64/ps3recomp/commit/8b7ae2af2e67e18a5cf634ba1bb5d6c2260305e0) | 2026-12-03 | rsxcore: RSX_JITTER, the scene drawn a fraction of a pixel off each f… | 5 | 2 renderer/runtime |
| 🆕 new | [`49a2134c`](https://github.com/JonathanDC64/ps3recomp/commit/49a2134cb5a5c6746991adfce841d0ba5dd71346) | 2026-12-03 | rsxcore: the scene's target, depth and camera (scene_pick) | 6 | 2 renderer/runtime |
| 🆕 new | [`5486c056`](https://github.com/JonathanDC64/ps3recomp/commit/5486c056e5c5155b1800503b21dde61268a420cb) | 2026-12-03 | rsxcore: RSX_MV camera fallback, camera cuts and the far plane | 3 | 2 renderer/runtime |
| 🆕 new | [`397585f5`](https://github.com/JonathanDC64/ps3recomp/commit/397585f585d2b939f20b9f7d304d2ee8b33f48dd) | 2026-12-03 | rsxcore: RSX_MV motion vectors, first two steps | 14 | 2 renderer/runtime |
| 🆕 new | [`e66cf572`](https://github.com/JonathanDC64/ps3recomp/commit/e66cf572ab850f5031eee38290d60839adbf4ccd) | 2026-12-02 | rsxcore: RSX_FX, post passes that read a scaled target at the game's … | 15 | 2 renderer/runtime |
| 🆕 new | [`b1dd305b`](https://github.com/JonathanDC64/ps3recomp/commit/b1dd305ba922f6c569c5acb5c5748e309a74d6c1) | 2026-12-02 | rsxcore: RSX_SHADOW_SCALE, a shadow map's own size | 2 | 2 renderer/runtime |
| 🆕 new | [`66862916`](https://github.com/JonathanDC64/ps3recomp/commit/66862916b20d5b2e27f3f0dea849342434c883a1) | 2026-12-02 | MoltenVK: say whether NoContraction is on, and test the RSX_SPV_NOCON… | 2 | 2 renderer/runtime |
| 🆕 new | [`5c152a33`](https://github.com/JonathanDC64/ps3recomp/commit/5c152a3396328d8c02059615a869a234a495a130) | 2026-12-02 | Vulkan on MoltenVK: shaders without NoContraction | 1 | 2 renderer/runtime |
| 🆕 new | [`78a38e38`](https://github.com/JonathanDC64/ps3recomp/commit/78a38e38036bfceba3f06ff9a0fdc72a8f6a88ea) | 2026-12-02 | Vulkan: A/B knobs for the shaders' NoContraction and SignedZeroInfNan… | 3 | 2 renderer/runtime |
| 🆕 new | [`4eba664a`](https://github.com/JonathanDC64/ps3recomp/commit/4eba664a42d74af2b42c48eb41d9a2879df0033d) | 2026-12-02 | sail_movie: a variable named far doesn't build beside windows.h | 1 | 3 values a title reads |
| 🆕 new | [`36564834`](https://github.com/JonathanDC64/ps3recomp/commit/365648344416c4ec9631a65c1042864102a3c677) | 2026-12-02 | Sharp scaling filter: a fixed 4 x 4 pass when the frame grows on both… | 1 | 2 renderer/runtime |
| 🆕 new | [`faef7e29`](https://github.com/JonathanDC64/ps3recomp/commit/faef7e2930c2aece3dcb17c574a11be0064ebfce) | 2026-12-02 | plat_main_thread_id on a Mac: noted as the program loads | 1 | 2 renderer/runtime |
| 🆕 new | [`eb0af122`](https://github.com/JonathanDC64/ps3recomp/commit/eb0af122e44386f746b54bd198d0d1f8cac89e7b) | 2026-12-02 | plat_posix.c on a Mac: Darwin's own declarations (pthread_main_thread… | 1 | 2 renderer/runtime |
| 🆕 new | [`75d47313`](https://github.com/JonathanDC64/ps3recomp/commit/75d473130c6a0e14504ed6255771256b2d880a9e) | 2026-12-01 | Problem reports on a Mac: the draw thread's waits and CPU per thread | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`df7066f8`](https://github.com/JonathanDC64/ps3recomp/commit/df7066f843ded6651c5cb2ab4b2984a4a11ebb17) | 2026-12-01 | On a Mac a held key repeats instead of opening the accents menu | 1 | 2 renderer/runtime |
| 🆕 new | [`a182b752`](https://github.com/JonathanDC64/ps3recomp/commit/a182b752a804acee02f2553650b178e4dc9f5554) | 2026-12-01 | Mods any case: a folder time in the future isn't "changed a moment ago" | 2 | 3 values a title reads |
| 🆕 new | [`dcce2ca7`](https://github.com/JonathanDC64/ps3recomp/commit/dcce2ca74cd8baaa4d5ba7ba31dcedb5eb894ddd) | 2026-12-01 | sys_memory: a block that doesn't fit still moves the bump, as before | 2 | 3 values a title reads |
| 🆕 new | [`8b5f9ce2`](https://github.com/JonathanDC64/ps3recomp/commit/8b5f9ce2de28d2ca4f46b4d13b14acebc3ede7d9) | 2026-12-01 | sail_movie: after a timestamp jump, the pictures count from the jump | 4 | 3 values a title reads |
| 🆕 new | [`e788e529`](https://github.com/JonathanDC64/ps3recomp/commit/e788e5291e2b47eb4857f920577167aba089c35a) | 2026-12-01 | CI: run the mod file case test on Linux, macOS and Windows | 3 | 0 docs/tests/CI |
| 🆕 new | [`727d75c5`](https://github.com/JonathanDC64/ps3recomp/commit/727d75c57866c847101e7dca437836abe9b1bec3) | 2026-12-01 | Mods: Linux and macOS find a mod's file whatever the case of its names | 6 | 3 values a title reads |
| 🆕 new | [`3e1e8e26`](https://github.com/JonathanDC64/ps3recomp/commit/3e1e8e261195e29553f0406d2c3b28812e903927) | 2026-12-01 | Patch files: depth and alias caps; segment sums that can't wrap | 2 | 2 renderer/runtime |
| 🆕 new | [`39b566e3`](https://github.com/JonathanDC64/ps3recomp/commit/39b566e3dbd8bb941bbcd947e6e477c1d007946a) | 2026-12-01 | Texture packs: a symlinked file is read (POSIX) | 2 | 2 renderer/runtime |
| 🆕 new | [`57bbb9ca`](https://github.com/JonathanDC64/ps3recomp/commit/57bbb9caeac3387995b8a5aec5c8d8b41f568647) | 2026-12-01 | sail_movie: a far-off timestamp doesn't stall the movie; too large pi… | 4 | 3 values a title reads |
| 🆕 new | [`dd744155`](https://github.com/JonathanDC64/ps3recomp/commit/dd744155613be0ba3d7ff88808b5abb74877a06f) | 2026-12-01 | FFmpeg: files are opened with the file protocol and the build's demux… | 3 | 3 values a title reads |
| 🆕 new | [`89e8b857`](https://github.com/JonathanDC64/ps3recomp/commit/89e8b8573089cccfb4d012ca679a62d261ae5bbd) | 2026-12-01 | Mods: edat_mod_game_twin keeps its last answers | 2 | 3 values a title reads |
| 🆕 new | [`88cd7bb5`](https://github.com/JonathanDC64/ps3recomp/commit/88cd7bb52950cdbdb2fffc0856920e36e2245adb) | 2026-12-01 | GPU fetch: VF_GROW appends only inside this frame's chunk | 1 | 2 renderer/runtime |
| 🆕 new | [`c588b9ff`](https://github.com/JonathanDC64/ps3recomp/commit/c588b9ff9bae4af857dc181722a2c8cef8ff8864) | 2026-12-01 | cellSail: look for a mod's .webm movie only with mods on | 1 | 3 values a title reads |
| 🆕 new | [`24332ab5`](https://github.com/JonathanDC64/ps3recomp/commit/24332ab53998d41f854baf3d6f2fc5dd5166618b) | 2026-12-01 | Syscall 330: a size or alignment past the limit is refused before the… | 1 | 2 renderer/runtime |
| 🆕 new | [`bdbda4fc`](https://github.com/JonathanDC64/ps3recomp/commit/bdbda4fc50e030c071f90c2ff2abef9d451be576) | 2026-12-01 | sys_memory: the old answers for no size and odd alignments; a failed … | 3 | 3 values a title reads |
| 🆕 new | [`66d81bb1`](https://github.com/JonathanDC64/ps3recomp/commit/66d81bb108ade67032ede3c22fa96cf38d447d50) | 2026-12-01 | rsx: hand the pipeline index rows to the renderer on a Mac too | 1 | 2 renderer/runtime |
| 🆕 new | [`270bc4b4`](https://github.com/JonathanDC64/ps3recomp/commit/270bc4b477f255a866a0602edc59d7ceeeb98321) | 2026-12-01 | rsxcore: build the pipeline index at every start when pipelines are kept | 3 | 2 renderer/runtime |
| 🆕 new | [`1448039c`](https://github.com/JonathanDC64/ps3recomp/commit/1448039cb24259cb1bbf7d60f644710d8c888cee) | 2026-12-01 | core sync: the legacy window's mouse scaling needs no port to the core | 1 | 2 renderer/runtime |
| 🆕 new | [`b85e0eec`](https://github.com/JonathanDC64/ps3recomp/commit/b85e0eec65febc84d05e5a27be6951fdb847e39b) | 2026-12-01 | rsx_d3d12_backend: mouse positions in pixels on a scaled SDL window | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`1429ec56`](https://github.com/JonathanDC64/ps3recomp/commit/1429ec56e83c8cff81560c483fc348a8606ae421) | 2026-12-01 | gpu_vk: keep the start-up pipelines on MoltenVK | 6 | 2 renderer/runtime |
| 🆕 new | [`9328a971`](https://github.com/JonathanDC64/ps3recomp/commit/9328a9712682aa1f7d91ce26a01c295803d4dcba) | 2026-12-01 | Lifter: extra_code has a default for a lifter made without __init__ | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`7067057a`](https://github.com/JonathanDC64/ps3recomp/commit/7067057a078bb236f9c2ce384bef9ad641e908c7) | 2026-12-01 | Lifter: --extra-code seeds without a range still become functions | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`317d7f34`](https://github.com/JonathanDC64/ps3recomp/commit/317d7f3421db10c3b15cc809cd88f3257398890d) | 2026-12-01 | Lifter: --extra-code lifts code outside the lifted window (code caves… | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`c58612b6`](https://github.com/JonathanDC64/ps3recomp/commit/c58612b6f1d6e6ddfaf78a748bb01548fcd6e235) | 2026-12-01 | test_rsx_synth: goldens for VF_GROW (draws that continue now merge) | 1 | 0 docs/tests/CI |
| 🆕 new | [`7e956933`](https://github.com/JonathanDC64/ps3recomp/commit/7e95693337b35ccef9cbefaf9d3ffa59509c49e7) | 2026-12-01 | GPU fetch: VF_GROW defaults to 8 | 1 | 2 renderer/runtime |
| 🆕 new | [`f06b793d`](https://github.com/JonathanDC64/ps3recomp/commit/f06b793deb5dd4b0652eeeed5fc2a3636ec398ac) | 2026-12-01 | GPU fetch: VF_ONCE_CHECK checks grown copies too | 1 | 2 renderer/runtime |
| 🆕 new | [`9fa0953d`](https://github.com/JonathanDC64/ps3recomp/commit/9fa0953dfb018b2e2ee83e62d1b771dcb2e8c85a) | 2026-12-01 | GPU fetch: a copy that a sliding index window runs past grows in plac… | 2 | 2 renderer/runtime |
| 🆕 new | [`ae724357`](https://github.com/JonathanDC64/ps3recomp/commit/ae724357533926eb110d8c87f9a0e54655ce1728) | 2026-12-01 | Patches: code patches the game's module was built with apply (PS3_PAT… | 4 | 2 renderer/runtime |
| 🆕 new | [`d9041348`](https://github.com/JonathanDC64/ps3recomp/commit/d90413486e3906c184beedf89b6558f69ee1b0e2) | 2026-12-01 | cellAtrac: a mono stand-in plays its whole file, at the file's level | 4 | 3 values a title reads |
| 🆕 new | [`55ae3392`](https://github.com/JonathanDC64/ps3recomp/commit/55ae339251e5e945010ba9fc672f690d47d657e7) | 2026-11-30 | Mods: a mod's locked copy of a game file under a new name, too | 5 | 3 values a title reads |
| 🆕 new | [`ad8e0a04`](https://github.com/JonathanDC64/ps3recomp/commit/ad8e0a04b0423a38ce055fe9ced427d961766815) | 2026-11-30 | Mods: a mod's locked file that is the game's own is left to the game | 5 | 3 values a title reads |
| 🆕 new | [`9f9bb5d2`](https://github.com/JonathanDC64/ps3recomp/commit/9f9bb5d2f89445f80edac2113fd8d2b94d6d4696) | 2026-11-29 | tests: test_sys_fs_mod_hook, the game's own files as -1 | 1 | 0 docs/tests/CI |
| 🆕 new | [`18293d3d`](https://github.com/JonathanDC64/ps3recomp/commit/18293d3dacb32568bdee18dd378183a43b4046ea) | 2026-11-29 | sys_fs: the mod hook is told of the game's own files too, as -1 | 2 | 3 values a title reads |
| 🆕 new | [`8bf64022`](https://github.com/JonathanDC64/ps3recomp/commit/8bf64022c80eb8df50af777ebf1459c7c2979266) | 2026-11-29 | tests: test_sys_fs_mod_hook, the mods overlay's hook | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`ab45c74f`](https://github.com/JonathanDC64/ps3recomp/commit/ab45c74f886b44da33bbd9d78641e920ddff41d9) | 2026-11-29 | sys_fs: a hook told of each file a mod folder serves | 2 | 3 values a title reads |
| 🆕 new | [`8381c28a`](https://github.com/JonathanDC64/ps3recomp/commit/8381c28a044bb3f2ac624844befaa047f8af025d) | 2026-11-29 | tests: the lifted SPU start test stubs vm_in_sysmem | 1 | 0 docs/tests/CI |
| 🆕 new | [`961f742c`](https://github.com/JonathanDC64/ps3recomp/commit/961f742cf8b5d8c9f557b4229eff896c3422db48) | 2026-11-29 | tests: the sys_memory window's second range and vm_sysmem_take | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`ab2978f5`](https://github.com/JonathanDC64/ps3recomp/commit/ab2978f52916268e8d53fccebcc82451468973df) | 2026-11-29 | sys_memory window: an optional second range above the HLE heap | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`b062630d`](https://github.com/JonathanDC64/ps3recomp/commit/b062630daa85803b0ff3069362f72fa1d035ab64) | 2026-11-29 | Patch files: a quote opens a quoted value only at a value's start | 2 | 2 renderer/runtime |
| 🆕 new | [`d06caa96`](https://github.com/JonathanDC64/ps3recomp/commit/d06caa960cd47bb06e5f34ad03aed3d113f9805b) | 2026-11-29 | ffmpeg_smoke.c: builds off Windows again | 1 | 0 docs/tests/CI |
| 🆕 new | [`1007cef1`](https://github.com/JonathanDC64/ps3recomp/commit/1007cef15757eb2da44efe9db9eaf2da3668e7ac) | 2026-11-29 | ffmpeg-archive.yml: every part asked for is checked, and the comment … | 1 | 0 docs/tests/CI |
| 🆕 new | [`a4aa1bf3`](https://github.com/JonathanDC64/ps3recomp/commit/a4aa1bf3cb6febdfb8bb195cf7d421bb5e1ae123) | 2026-11-29 | tests: WAV stand-ins read straight, and CI runs test_atrac_standin | 2 | 0 docs/tests/CI |
| 🆕 new | [`4915b3fc`](https://github.com/JonathanDC64/ps3recomp/commit/4915b3fcec75b5e345d61f41ce8bbe53f9a906d3) | 2026-11-29 | cellAtrac stand-ins and cellSail WebM: the review's fixes | 5 | 3 values a title reads |
| 🆕 new | [`12816dc5`](https://github.com/JonathanDC64/ps3recomp/commit/12816dc566c0871ee9d939e3fc446ff8e2f65bad) | 2026-11-29 | Patch files: RPCS3's type names, Games and Group, and its number rules | 5 | 2 renderer/runtime |
| 🆕 new | [`968e683f`](https://github.com/JonathanDC64/ps3recomp/commit/968e683fe89e3d0d0111353acbe43da4d16d9263) | 2026-11-29 | video: a texture pack also covers the shapes a port watches | 4 | 2 renderer/runtime |
| 🆕 new | [`cba86326`](https://github.com/JonathanDC64/ps3recomp/commit/cba86326160e84c219e0631177697f043038626e) | 2026-11-29 | CI: run the patch file test on Linux, macOS and Windows | 3 | 0 docs/tests/CI |
| 🆕 new | [`7b79ee9a`](https://github.com/JonathanDC64/ps3recomp/commit/7b79ee9adf3796e128de906fe49a7c22a1b05dc9) | 2026-11-29 | Patch files: RPCS3's patch.yml data patches for the running program | 6 | 2 renderer/runtime |
| 🆕 new | [`0f063c3a`](https://github.com/JonathanDC64/ps3recomp/commit/0f063c3aa576f200c4fb93cf73cb3c63d6d59127) | 2026-11-29 | cellSail: a mod's WebM movie plays in place of a PAMF | 7 | 3 values a title reads |
| 🆕 new | [`fdaed207`](https://github.com/JonathanDC64/ps3recomp/commit/fdaed207db07de0548038bfdccd6c9686cffe508) | 2026-11-29 | cellAtrac stand-ins: FLAC, Ogg and Opus through FFmpeg's readers | 7 | 3 values a title reads |
| 🆕 new | [`dc260235`](https://github.com/JonathanDC64/ps3recomp/commit/dc26023596e0719b2831c34bc89d22157c80f2d2) | 2026-11-29 | cellAtrac: stand-in tracks play a host sound file | 6 | 3 values a title reads |
| 🆕 new | [`c2e46fc6`](https://github.com/JonathanDC64/ps3recomp/commit/c2e46fc6243ea1639f8ba1b98d6785889f629eaa) | 2026-11-29 | ci: the FFmpeg package gains the open formats (WebM, Ogg, FLAC, WAV) | 2 | 0 docs/tests/CI |
| 🆕 new | [`76970e7b`](https://github.com/JonathanDC64/ps3recomp/commit/76970e7b9cbcfadeb454d350e5ab86de582b4b56) | 2026-11-29 | video: a texture pack, bigger images from a folder in place of the ti… | 11 | 2 renderer/runtime |
| 🆕 new | [`78eb5357`](https://github.com/JonathanDC64/ps3recomp/commit/78eb535798506fbb6abd470641dd1dfe988c8fb3) | 2026-11-29 | sys_mmapper_allocate_address: refuse a range that doesn't fit | 1 | 2 renderer/runtime |
| 🆕 new | [`debaf2e5`](https://github.com/JonathanDC64/ps3recomp/commit/debaf2e5a26ac974715c9627f343be78cce9ceb2) | 2026-11-29 | Mods: a locked file's plain copy beside it is used | 4 | 3 values a title reads |
| 🆕 new | [`0b5d4d5e`](https://github.com/JonathanDC64/ps3recomp/commit/0b5d4d5e4333cce386a765d5132456e06483813a) | 2026-11-28 | ppu_hle.cpp includes vm.h for the window's bounds | 1 | 3 values a title reads |
| 🆕 new | [`6be82233`](https://github.com/JonathanDC64/ps3recomp/commit/6be82233aa4040cc0e391a401cf5a894af848b9a) | 2026-11-28 | rsxcore: copy_synced.txt lists the write-back split as ported | 1 | 2 renderer/runtime |
| 🆕 new | [`56e43fc6`](https://github.com/JonathanDC64/ps3recomp/commit/56e43fc621ec58c4a85a2d57f0b89897771608a4) | 2026-11-28 | Local memory past 256 MB costs only the RAM a title fills | 6 | 3 values a title reads |
| 🆕 new | [`ee70339f`](https://github.com/JonathanDC64/ps3recomp/commit/ee70339f4352a618aa5ecdf89b2e9331176b7630) | 2026-11-28 | sys_memory: PS3_SYSMEM_MB sets the window's size, up to 511 MB | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`bd88ca9b`](https://github.com/JonathanDC64/ps3recomp/commit/bd88ca9ba0d542144b17d29efee5761b0117ce36) | 2026-11-28 | rsxcore: copy_synced.txt lists PS3_LOCAL_MB's change to today's rende… | 1 | 2 renderer/runtime |
| 🆕 new | [`935985f1`](https://github.com/JonathanDC64/ps3recomp/commit/935985f1e257578b18de3739f62b9c45f523251b) | 2026-11-28 | tests: test_spu_lifted_start has vm_rsx_local_base, which lv2_registe… | 1 | 0 docs/tests/CI |
| 🆕 new | [`b4c501b2`](https://github.com/JonathanDC64/ps3recomp/commit/b4c501b2538a81a91e9165c00635757fa21b0c13) | 2026-11-28 | RSX local memory can be bigger than a PS3's 256 MB (PS3_LOCAL_MB) | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`bd42147f`](https://github.com/JonathanDC64/ps3recomp/commit/bd42147f5f014d9b98f293d6b95cf091fd2dc601) | 2026-11-27 | CI: re-run macOS jobs that no Mac took | 2 | 0 docs/tests/CI |
| 🆕 new | [`d86c107a`](https://github.com/JonathanDC64/ps3recomp/commit/d86c107a0df24add01443fc4c7a9744265890172) | 2026-11-27 | tests: the denormal read multiplies by a volatile one | 1 | 0 docs/tests/CI |
| 🆕 new | [`24ff9417`](https://github.com/JonathanDC64/ps3recomp/commit/24ff9417c95e84f4d1c3fd6c0c90bcbc2d44fc7a) | 2026-11-27 | cellPad: an axial deadzone and stick smoothing, off by default | 5 | 3 values a title reads |
| 🆕 new | [`c56e6ea3`](https://github.com/JonathanDC64/ps3recomp/commit/c56e6ea3edf41f7d3cccce6f80126b07ba240922) | 2026-11-27 | CI: macOS runs after each merge to master, not once a night | 4 | 0 docs/tests/CI |
| 🆕 new | [`5e2c43cc`](https://github.com/JonathanDC64/ps3recomp/commit/5e2c43ccf99819773ada47b0f916e41284c81942) | 2026-11-27 | tests: test_sys_net's P2P ports below Linux's ephemeral range | 1 | 0 docs/tests/CI |
| 🆕 new | [`792ced93`](https://github.com/JonathanDC64/ps3recomp/commit/792ced936aa21dd37c7d9c1b6fbef41d7118851b) | 2026-11-27 | lwmutex: the hint reads as relaxed loads of the slot's own long | 1 | 2 renderer/runtime |
| 🆕 new | [`0772c24e`](https://github.com/JonathanDC64/ps3recomp/commit/0772c24e914d926b656ca9ec7da954ecf0e5596f) | 2026-11-27 | FFmpeg on a Mac: an app's Contents/Frameworks first, then beside the … | 2 | 3 values a title reads |
| 🆕 new | [`a6a91cd4`](https://github.com/JonathanDC64/ps3recomp/commit/a6a91cd401a19623c03a131251e4f93f2618cc4e) | 2026-11-27 | Vulkan on a Mac: SDL's window takes the app's own loader too | 3 | 2 renderer/runtime |
| 🆕 new | [`106ab752`](https://github.com/JonathanDC64/ps3recomp/commit/106ab75204e8040e7ee5d62c9fdb5f6be559e943) | 2026-11-27 | arm64: the lwmutex's wake handshake and the MFC slots' publication, o… | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`83b9924a`](https://github.com/JonathanDC64/ps3recomp/commit/83b9924a95250ce8400b40f59b5bf8ed2d66382d) | 2026-11-27 | Vulkan on a Mac: an app's own loader, from Contents/Frameworks | 1 | 2 renderer/runtime |
| 🆕 new | [`2da41136`](https://github.com/JonathanDC64/ps3recomp/commit/2da4113635dc69cbf499ea647f162de5f0d2fc94) | 2026-11-27 | CI: the runtime's thread tests on arm64 Linux, and under ThreadSanitizer | 1 | 0 docs/tests/CI |
| 🆕 new | [`1fcdacf0`](https://github.com/JonathanDC64/ps3recomp/commit/1fcdacf0536664fb2345f03195fc700f8d5d431c) | 2026-11-27 | SPU: flush denormals on arm64 too (FPCR's FZ bit) | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`eb4999f2`](https://github.com/JonathanDC64/ps3recomp/commit/eb4999f263526f9078e1e4ce4ba85111999ef023) | 2026-11-27 | macOS: bzero in the freestanding module | 1 | 2 renderer/runtime |
| 🆕 new | [`530a464c`](https://github.com/JonathanDC64/ps3recomp/commit/530a464c1259e3a5fb9164af9a0aa3997d5d0e45) | 2026-11-27 | CI: the split test, a freestanding game module and a host that loads it | 5 | 0 docs/tests/CI |
| 🆕 new | [`fb454adc`](https://github.com/JonathanDC64/ps3recomp/commit/fb454adcba827e4531920759e55d9476b0ba09cf) | 2026-11-27 | macOS: the game module split as a Mach-O dylib, freestanding as on Linux | 11 | 2 renderer/runtime |
| 🆕 new | [`069a21e3`](https://github.com/JonathanDC64/ps3recomp/commit/069a21e391ffeadf574446dc43157baa9ad2fd7c) | 2026-11-27 | macOS: boot_main's renderer is the route switch when built with the p… | 1 | 0 docs/tests/CI |
| 🆕 new | [`a922d019`](https://github.com/JonathanDC64/ps3recomp/commit/a922d0191a0046d5256c50fd04ddfcf3dc1762d4) | 2026-11-27 | core sync: the macOS stubs need no port to the core | 1 | 2 renderer/runtime |
| 🆕 new | [`591815b1`](https://github.com/JonathanDC64/ps3recomp/commit/591815b117c4079fd2a54cc082d687dde71c611d) | 2026-11-27 | macOS: the game's window on the first thread, and Vulkan through a Ma… | 6 | 2 renderer/runtime |
| 🆕 new | [`146b86eb`](https://github.com/JonathanDC64/ps3recomp/commit/146b86eb820c562a4ddd039900ed0605a54b19d9) | 2026-11-27 | Mac native: stubs for the rest of the route switch's legacy column | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`2ea27849`](https://github.com/JonathanDC64/ps3recomp/commit/2ea278495299e69eff5365b8bf1081e67bceb678) | 2026-11-27 | macOS: the route switch's condition on one line | 1 | 2 renderer/runtime |
| 🆕 new | [`965a767b`](https://github.com/JonathanDC64/ps3recomp/commit/965a767b413a15eaf782921906750d0efbe93292) | 2026-11-27 | macOS: the portable renderer's Vulkan and null routes build there | 5 | 2 renderer/runtime |
| 🆕 new | [`4120f447`](https://github.com/JonathanDC64/ps3recomp/commit/4120f4476ecbdb4712133843e45d37c95894c36a) | 2026-11-27 | CI: a macOS job that builds the runtime as the port does (renderer, V… | 1 | 0 docs/tests/CI |
| 🆕 new | [`8992d113`](https://github.com/JonathanDC64/ps3recomp/commit/8992d11353488fb5de5a263e675248b606db2419) | 2026-11-26 | D3D12 pipeline library: recover from a crash inside it | 7 | 2 renderer/runtime |
| 🆕 new | [`9b8d8704`](https://github.com/JonathanDC64/ps3recomp/commit/9b8d87046babc509dd486f395e03a816ca09ce5b) | 2026-11-26 | SPU: the synth's resampler block keeps word 0 alone in its loop | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`b04e1666`](https://github.com/JonathanDC64/ps3recomp/commit/b04e1666bfde509ee285ae3c21dcf4a0ffd70bec) | 2026-11-26 | Reports: the Linux CPU table says how often each thread ran, and what… | 4 | 2 renderer/runtime |
| 🆕 new | [`186c4702`](https://github.com/JonathanDC64/ps3recomp/commit/186c470268329275cc5f4ac88f8ea0b581b3dff3) | 2026-11-26 | RSX_CORE=auto: only with 6 cores or more | 4 | 2 renderer/runtime |
| 🆕 new | [`b087dd3c`](https://github.com/JonathanDC64/ps3recomp/commit/b087dd3c56c02a2ac07a5aa8408fc8df22e26b8e) | 2026-11-25 | SPU: the synth's blocks do less per pass (one lane where one is kept) | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`e49bc39c`](https://github.com/JonathanDC64/ps3recomp/commit/e49bc39c60e4ddfd006b8310d5e5565f5e279d40) | 2026-11-25 | SPU: native blocks for a software synth's four hot loops | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`56702f9b`](https://github.com/JonathanDC64/ps3recomp/commit/56702f9bc8bf9c420e45d8811183f939e0986bcd) | 2026-11-25 | cellAudioOutConfigure: the log line has what the title asked for | 2 | 3 values a title reads |
| 🆕 new | [`5b5057bc`](https://github.com/JonathanDC64/ps3recomp/commit/5b5057bcb54fdf39ccf03db582ffce2ae27413e8) | 2026-11-25 | SPU: the synth's priority line says whether the raise took | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`01bd5654`](https://github.com/JonathanDC64/ps3recomp/commit/01bd5654976ec6d1aafe84177c019d85e6655def) | 2026-11-25 | SPU_RATE: an image's thread CPU and the cost of a step; SPU_SLOW_CPU | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`2213ea16`](https://github.com/JonathanDC64/ps3recomp/commit/2213ea16cac1f573301db08d47cfd31c28662a65) | 2026-11-24 | cellPad: a PlayStation pad's L2 and R2 need the same press as other pads | 5 | 3 values a title reads |
| 🆕 new | [`abe1721d`](https://github.com/JonathanDC64/ps3recomp/commit/abe1721d388b83e3ff40bcd445a4f301fa97b8f9) | 2026-11-24 | cellPad: keys and mouse stay out of a Valve controller's port while S… | 2 | 3 values a title reads |
| 🆕 new | [`e09d96e5`](https://github.com/JonathanDC64/ps3recomp/commit/e09d96e545c57e8b60727788e4d4dbc6d63d6394) | 2026-11-24 | cellPad: PAD_FOLLOW, the controller used last plays (PAD_CONTROLLER a… | 3 | 3 values a title reads |
| 🆕 new | [`dd5d44c3`](https://github.com/JonathanDC64/ps3recomp/commit/dd5d44c3eb19682c0f8cf5037aa4cebcb3d64ef7) | 2026-11-24 | CI and docs: SDL3 off Windows | 11 | 2 renderer/runtime |
| 🆕 new | [`f5c8e6a0`](https://github.com/JonathanDC64/ps3recomp/commit/f5c8e6a0c0ba7cc3c9cad0b1c33aabed5c49c230) | 2026-11-24 | SDL3 off Windows: the sound, the windows and the pads; SDL2 gone | 20 | 3 values a title reads |
| 🆕 new | [`a80b8306`](https://github.com/JonathanDC64/ps3recomp/commit/a80b8306f1d6fc1643310eee55b65880bcf97911) | 2026-11-24 | SPURS job chains: reuse the walker threads, build a job's store in place | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`1a447af1`](https://github.com/JonathanDC64/ps3recomp/commit/1a447af17d1b68c68c07a0b4212b210c551641d2) | 2026-11-24 | test_rsx_synth: new goldens for the cleared new targets | 1 | 0 docs/tests/CI |
| 🆕 new | [`32d300af`](https://github.com/JonathanDC64/ps3recomp/commit/32d300af11b2ecf07faa62dc664680294f6a393d) | 2026-11-24 | D3D12/Vulkan targets: a new target from zeroed guest memory is cleare… | 1 | 2 renderer/runtime |
| 🆕 new | [`31b20fa6`](https://github.com/JonathanDC64/ps3recomp/commit/31b20fa6468b95a037b015008aa7c59b7b9a51de) | 2026-11-24 | tests/sdl3_smoke: on Windows, SDL opens libusb-1.0.dll and it is the … | 2 | 0 docs/tests/CI |
| 🆕 new | [`00353191`](https://github.com/JonathanDC64/ps3recomp/commit/003531916c4ec72efe6eca0626adac0c67958ce6) | 2026-11-24 | SDL3 on Windows: libusb-1.0.dll from a pinned release, for the Switch… | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`f913c237`](https://github.com/JonathanDC64/ps3recomp/commit/f913c2378b9eb9f45d6f1d4a062c9352858682b9) | 2026-11-24 | D3D12 pipelines: library loads of different pipelines run at once | 3 | 2 renderer/runtime |
| 🆕 new | [`dfb8f802`](https://github.com/JonathanDC64/ps3recomp/commit/dfb8f80252b8b6ddebbfc14b271cb8a96ecf4089) | 2026-11-24 | D3D12 pipelines: warm up one record per shader, not every record | 1 | 2 renderer/runtime |
| 🆕 new | [`9bb3f9e0`](https://github.com/JonathanDC64/ps3recomp/commit/9bb3f9e09a27d04ed2f6c6f3f7cba9fa374b9499) | 2026-11-24 | D3D12 pipelines: load the library's once at start, so draws don't wai… | 3 | 2 renderer/runtime |
| 🆕 new | [`3ff5dc1f`](https://github.com/JonathanDC64/ps3recomp/commit/3ff5dc1f9b0e09174a5f06f53b575fcbbf14376d) | 2026-11-23 | pad_hid_sony: a pad that has sent nothing for a second is left out | 1 | 3 values a title reads |
| 🆕 new | [`023ea5e6`](https://github.com/JonathanDC64/ps3recomp/commit/023ea5e6db506e4e754621a557b671602531d831) | 2026-11-23 | cellPad: cellPad_host_reader_sdl says whether SDL reads the pads | 2 | 3 values a title reads |
| 🆕 new | [`5c2e9115`](https://github.com/JonathanDC64/ps3recomp/commit/5c2e9115f35ac4ce8e7f2e37512cb005b02fc4eb) | 2026-11-23 | cellPad: cellPad_host_pads reads every pad for a title's menus | 2 | 3 values a title reads |
| 🆕 new | [`921c513c`](https://github.com/JonathanDC64/ps3recomp/commit/921c513cfec97f7319ea703d2bbd415455660374) | 2026-11-23 | cellPad: read the controllers through SDL3 on Windows | 6 | 3 values a title reads |
| 🆕 new | [`f04ef1d7`](https://github.com/JonathanDC64/ps3recomp/commit/f04ef1d795a5894719cfa709dc37fb32dffc212f) | 2026-11-23 | SDL3: a pinned build of 3.4.20 and a smoke test; nothing uses it yet | 5 | 1 other platforms, tools or lifter |
| 🆕 new | [`59b9b5f8`](https://github.com/JonathanDC64/ps3recomp/commit/59b9b5f8b7f7f54158ed0300b559fbe74c8f9440) | 2026-11-23 | lwmutex: the hand-off waits until the oldest waiter has waited 1 ms | 4 | 2 renderer/runtime |
| 🆕 new | [`a9f94895`](https://github.com/JonathanDC64/ps3recomp/commit/a9f948955794800cc87c896286b0896f0e56f377) | 2026-11-23 | lwmutex: an unlock hands the lock to the thread that waited longest | 1 | 2 renderer/runtime |
| 🆕 new | [`b970bbd8`](https://github.com/JonathanDC64/ps3recomp/commit/b970bbd87bf59f037e66ebc6a741e3b293451905) | 2026-11-23 | psnr_host.h: the join check's two HELLO refusals a port tells apart | 2 | 3 values a title reads |
| 🆕 new | [`2e89ec6b`](https://github.com/JonathanDC64/ps3recomp/commit/2e89ec6bac640970f897eabdf8a5211a00aefe5a) | 2026-11-23 | psnr: a join check, so a friend's game can try a code before it joins | 5 | 3 values a title reads |
| 🆕 new | [`1903d8c0`](https://github.com/JonathanDC64/ps3recomp/commit/1903d8c08c368698723c35a5344331eb00903104) | 2026-11-23 | sceNpMatching2: a LeaveRoom the lost connection left unanswered is done | 2 | 3 values a title reads |
| 🆕 new | [`615eb865`](https://github.com/JonathanDC64/ps3recomp/commit/615eb86555b1f75851fd6ddcaa09b26241a5685c) | 2026-11-21 | Tests: cellHttp closed from another thread under a waiting call, in CI | 4 | 0 docs/tests/CI |
| 🆕 new | [`7bddc5d7`](https://github.com/JonathanDC64/ps3recomp/commit/7bddc5d7c8f13c43fdc917676d51303cd86a9f60) | 2026-11-21 | cellHttp: a close from another thread no longer frees a connection in… | 3 | 3 values a title reads |

## tekulvw/ps3recomp (since 2026-11-21)

### Releases: 0 to look at

Not listed: none.

### Commits on `main` not in the trunk: 91 to look at

Not listed: 1 triaged: merged; 84 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`7ac18cca`](https://github.com/tekulvw/ps3recomp/commit/7ac18ccaffd717a606ac3944e32c423a5051020d) | 2026-12-12 | perf(spurs): opt-in cheaper native job path: ready read, wake only a … | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`8d077aaa`](https://github.com/tekulvw/ps3recomp/commit/8d077aaad84c44948757f9f54ee54755459712e6) | 2026-12-12 | test(spurs): link the latency statistics into the workload flag fixture | 1 | 0 docs/tests/CI |
| 🆕 new | [`9e77d4eb`](https://github.com/tekulvw/ps3recomp/commit/9e77d4ebb6b039367742801462b698970286ecb3) | 2026-12-12 | perf(ppu): fast path for indirect calls with no dispatch diagnostic a… | 5 | 2 renderer/runtime |
| 🆕 new | [`6c7e1203`](https://github.com/tekulvw/ps3recomp/commit/6c7e12030ac10e912d7535f94bed0d3de3976404) | 2026-12-12 | perf(spurs): opt-in job latency statistics, worker spin and poll wake | 12 | 4 SPU/SPURS/threads |
| 🆕 new | [`e0902e3f`](https://github.com/tekulvw/ps3recomp/commit/e0902e3ff93efc92d26165d724bd622ce7cd9019) | 2026-12-12 | perf(spu): opt-in lock-free snapshot for PPU loads of marked lines | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`a0376cd2`](https://github.com/tekulvw/ps3recomp/commit/a0376cd2ddb8edc9a283177652cb868d8dc977f7) | 2026-12-12 | test(spurs): raise the run-loop fixture's S atomically, and race PPU … | 4 | 0 docs/tests/CI |
| 🆕 new | [`8e19af5b`](https://github.com/tekulvw/ps3recomp/commit/8e19af5b0fbae151fcb699d63102a388baec7b54) | 2026-12-12 | test(spurs): force the run-loop fixture's reservation loss and report… | 1 | 0 docs/tests/CI |
| 🆕 new | [`be37fbb0`](https://github.com/tekulvw/ps3recomp/commit/be37fbb07614570ad58d4df221b5edd9994b72ca) | 2026-12-11 | feat(audio): opt-in larger device cushion and raised mixing thread | 4 | 3 values a title reads |
| 🆕 new | [`410ece81`](https://github.com/tekulvw/ps3recomp/commit/410ece81e5f95d120e48b3347322680ebd5101ca) | 2026-12-11 | test(bench): add a per-call benchmark of the PPU hot paths | 1 | 0 docs/tests/CI |
| 🆕 new | [`8442255f`](https://github.com/tekulvw/ps3recomp/commit/8442255f901b29bdb5ca8936cae829818665523b) | 2026-12-11 | perf(prx): remember export lookups per thread until the registry changes | 2 | 2 renderer/runtime |
| 🆕 new | [`9b66b4ed`](https://github.com/tekulvw/ps3recomp/commit/9b66b4ed1c90ccbd29d6ecb56cee097207edc0f1) | 2026-12-11 | perf(diagnostics): make the off audio chronology hooks cost a load | 1 | 2 renderer/runtime |
| 🆕 new | [`7663e292`](https://github.com/tekulvw/ps3recomp/commit/7663e292f3a8d049731e5ece50e4666d24483bf6) | 2026-12-11 | perf(spu): keep errno off the PPU marked-line read path | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`220ea076`](https://github.com/tekulvw/ps3recomp/commit/220ea0761a16c33411a3c07762bf8673eaeceb60) | 2026-12-11 | feat(gcm): scope semaphore acquire holds to listed labels and wake on… | 5 | 3 values a title reads |
| 🆕 new | [`e1f1ae0c`](https://github.com/tekulvw/ps3recomp/commit/e1f1ae0c7f0360a203dc7573fa61e77158820b29) | 2026-12-11 | feat(spurs): finish named job modules without running them, for lab A… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`13d8e43a`](https://github.com/tekulvw/ps3recomp/commit/13d8e43ad1bc5cdca33d0270b007709da278c11a) | 2026-12-05 | fix(fs): enforce read-only disc mount before host mutations | 9 | 3 values a title reads |
| 🆕 new | [`38213430`](https://github.com/tekulvw/ps3recomp/commit/38213430b5d55644d0af64ebefe3b3b2b465f5a0) | 2026-12-01 | feat(vfs): add optional HDD file overlay routing (#211) | 12 | 3 values a title reads |
| 🆕 new | [`da186f94`](https://github.com/tekulvw/ps3recomp/commit/da186f9457d40c4c96b53f05b97903c6c8027669) | 2026-12-01 | fix(gcm): scope semaphore timeouts to pending acquire lifetime | 4 | 3 values a title reads |
| 🆕 new | [`dabdd0b8`](https://github.com/tekulvw/ps3recomp/commit/dabdd0b87cad86ad7568820d35cd4020f3164de5) | 2026-11-29 | feat(hle): add cellRudpSetEventHandler and cellRudpEnableInternalIOTh… | 4 | 3 values a title reads |
| 🆕 new | [`4f67955f`](https://github.com/tekulvw/ps3recomp/commit/4f67955f3b1cbd8a5349cb810282411100525b60) | 2026-11-29 | feat(hle): grant NP entitlements and upgrade licenses through an expl… | 9 | 3 values a title reads |
| 🆕 new | [`4e49718e`](https://github.com/tekulvw/ps3recomp/commit/4e49718eeec5f9828b8149bdc7e6042f5546e63b) | 2026-11-29 | feat(hle): answer Move, store and entitlement imports with no device … | 89 | 4 SPU/SPURS/threads |
| 🆕 new | [`7be11543`](https://github.com/tekulvw/ps3recomp/commit/7be11543b184f71e5d12ef389324e5c2478f1041) | 2026-11-27 | test(host): give --depthtex-clear's zeta its own size and pitch so th… | 1 | 2 renderer/runtime |
| 🆕 new | [`a8fdfdd7`](https://github.com/tekulvw/ps3recomp/commit/a8fdfdd74bc70c29b7b8dae1b90eed8412e339f8) | 2026-11-27 | perf(rsx): sample a cleared depth target from a GPU snapshot | 7 | 2 renderer/runtime |
| 🆕 new | [`87496753`](https://github.com/tekulvw/ps3recomp/commit/87496753c4b053b2c2f1c0340c197f4ced6e35d7) | 2026-11-27 | docs(vulkan): describe the rewritten-surface hash and readback reuse | 1 | 0 docs/tests/CI |
| 🆕 new | [`ea9f25e1`](https://github.com/tekulvw/ps3recomp/commit/ea9f25e13b118e2eae36d695428a3e28a0bef619) | 2026-11-27 | test(vulkan): readbacks share one kept buffer | 1 | 0 docs/tests/CI |
| 🆕 new | [`d56e3e8f`](https://github.com/tekulvw/ps3recomp/commit/d56e3e8f7bb496d6e2e7092e0831ecda71186f55) | 2026-11-27 | perf(rsx): skip the upload of a stored surface whose pixels did not c… | 4 | 2 renderer/runtime |
| 🆕 new | [`2a0f95fb`](https://github.com/tekulvw/ps3recomp/commit/2a0f95fb6fbad6fa052f1047fa4f9a494a49b8c6) | 2026-11-27 | perf(rsx): let the texture cache grow past 1,024 entries within a mem… | 6 | 2 renderer/runtime |
| 🆕 new | [`3a7ade5a`](https://github.com/tekulvw/ps3recomp/commit/3a7ade5a206fe0a6c3f32032d228c135ff9327e6) | 2026-11-27 | docs(vulkan): describe the texture upload path and its switches | 1 | 0 docs/tests/CI |
| 🆕 new | [`92cd1bd1`](https://github.com/tekulvw/ps3recomp/commit/92cd1bd10a0009d6546c4363e381bfc842ed41c4) | 2026-11-27 | perf(vulkan): place engine textures in shared device-local blocks | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`5793e73f`](https://github.com/tekulvw/ps3recomp/commit/5793e73f4d46d28565029fc47c44bf835ac1cf4e) | 2026-11-27 | perf(rsx): re-upload changed textures into their own image | 5 | 2 renderer/runtime |
| 🆕 new | [`44f490c2`](https://github.com/tekulvw/ps3recomp/commit/44f490c2a6e6f64b949fee7390890d6fde97f8ec) | 2026-11-27 | feat(rsx): count texture uploads by kind and size, and their GPU waits | 5 | 2 renderer/runtime |
| 🆕 new | [`36816ee2`](https://github.com/tekulvw/ps3recomp/commit/36816ee2b0e8f428b8980739c4329e42822722ee) | 2026-11-27 | feat(fs): report guest file opens to an optional observer | 6 | 0 docs/tests/CI |
| 🆕 new | [`33261efe`](https://github.com/tekulvw/ps3recomp/commit/33261efe6f156562dc5537305a81fecc500b42cb) | 2026-11-27 | fix(log): keep repeating lines from filling a long session's log | 14 | 4 SPU/SPURS/threads |
| 🆕 new | [`dddbaf49`](https://github.com/tekulvw/ps3recomp/commit/dddbaf497c28431afcc684bba699e7724a714d57) | 2026-11-26 | feat(rsx): warm the SPIR-V cache without running the title | 9 | 2 renderer/runtime |
| 🆕 new | [`414ead39`](https://github.com/tekulvw/ps3recomp/commit/414ead39a8d9e8f19dc29180a7799ad21c2e2b61) | 2026-11-26 | perf(rsx): leave texture units a program does not read out of its text | 8 | 2 renderer/runtime |
| 🆕 new | [`bc5d3a2e`](https://github.com/tekulvw/ps3recomp/commit/bc5d3a2eb2a1d438d7b6eb0352b729c754114bc2) | 2026-11-26 | perf(rsx): read the SPIR-V disk cache into memory before the first draw | 5 | 2 renderer/runtime |
| 🆕 new | [`48b6c8eb`](https://github.com/tekulvw/ps3recomp/commit/48b6c8ebe462d372c239e2f0e9d9336c6cd8b359) | 2026-11-26 | test(rsx): link the build counters into the cache-key test | 1 | 0 docs/tests/CI |
| 🆕 new | [`adfab80d`](https://github.com/tekulvw/ps3recomp/commit/adfab80d2be9b995af52d1c808840889c8801207) | 2026-11-26 | fix(rsx): keep the SPIR-V disk cache across rebuilds of the same tran… | 3 | 2 renderer/runtime |
| 🆕 new | [`6ccd8a04`](https://github.com/tekulvw/ps3recomp/commit/6ccd8a047f1afe7d7656ed783f63445f1815e4a9) | 2026-11-26 | test(rsx): build the build-stats header test on Windows | 1 | 0 docs/tests/CI |
| 🆕 new | [`84189062`](https://github.com/tekulvw/ps3recomp/commit/84189062b0fd6475390ab992e92141089db369d2) | 2026-11-26 | test(rsx): check the build counters against the SPIR-V translation cache | 4 | 2 renderer/runtime |
| 🆕 new | [`9f8a0bf3`](https://github.com/tekulvw/ps3recomp/commit/9f8a0bf3ddb60642cd41eb57d094d9242d5e5762) | 2026-11-26 | feat(rsx): count first-use pipeline builds, shader translations and t… | 10 | 2 renderer/runtime |
| 🆕 new | [`33671a08`](https://github.com/tekulvw/ps3recomp/commit/33671a084cfa267677065a8266b49d50d230f2e3) | 2026-11-26 | fix(net): keep Winsock ICMP reports off datagram sockets | 1 | 3 values a title reads |
| 🆕 new | [`3dac6852`](https://github.com/tekulvw/ps3recomp/commit/3dac68521df5cca3c4a008a338762fb282f8e482) | 2026-11-26 | feat(net): report guest socket calls to an optional observer | 4 | 3 values a title reads |
| 🆕 new | [`692e63cb`](https://github.com/tekulvw/ps3recomp/commit/692e63cb75938b795396c6a1a86690348ac2edc5) | 2026-11-26 | test(net): a datagram that draws ICMP must not reset the socket | 2 | 0 docs/tests/CI |
| 🆕 new | [`bb8401f9`](https://github.com/tekulvw/ps3recomp/commit/bb8401f9b1dde1bc5e490347229e4cb83ad41906) | 2026-11-26 | fix(spu): store an aligned 4-byte SPU write as one word | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`d4f794d6`](https://github.com/tekulvw/ps3recomp/commit/d4f794d61025b80d4a5755c7c721bd7aa6b14177) | 2026-11-26 | fix(spu): store each line's first word last so the FIFO walker never … | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`cd3b7c32`](https://github.com/tekulvw/ps3recomp/commit/cd3b7c327ede7275ee233b99120213f0de303b59) | 2026-11-25 | ci: upload sccache entries only from main, gently, outside the backup… | 2 | 0 docs/tests/CI |
| 🆕 new | [`837851c1`](https://github.com/tekulvw/ps3recomp/commit/837851c131d2e5eb23f9ffefa2d2ad069fe194c2) | 2026-11-25 | ci: retry the sccache store check when the store is busy | 1 | 0 docs/tests/CI |
| 🆕 new | [`7f1d9cc3`](https://github.com/tekulvw/ps3recomp/commit/7f1d9cc3e5db2a1a41a5a7fccbfb1d7031a0ca35) | 2026-11-25 | ci: upload sccache entries 4 at a time with retries | 1 | 0 docs/tests/CI |
| 🆕 new | [`6a0888d7`](https://github.com/tekulvw/ps3recomp/commit/6a0888d74551a438a2d1aa66bfb800202425d860) | 2026-11-25 | ci: store sccache misses on disk and upload them when the job ends | 6 | 0 docs/tests/CI |
| 🆕 new | [`9597d613`](https://github.com/tekulvw/ps3recomp/commit/9597d613f278b5f3567efc031874652b4a880bce) | 2026-11-25 | ci: sccache 0.20.1 without its startup check; counters once at stop | 5 | 0 docs/tests/CI |
| 🆕 new | [`65d6be49`](https://github.com/tekulvw/ps3recomp/commit/65d6be49813eac5747c83f1efa6cd1c4377e0705) | 2026-11-25 | test(spurs): judge the run-loop mutants in parallel | 1 | 0 docs/tests/CI |
| 🆕 new | [`8a4a3ed9`](https://github.com/tekulvw/ps3recomp/commit/8a4a3ed9f6920160e556980dc4c4d3f516d06f95) | 2026-11-25 | ci: two Linux legs on pull requests, test suites in parallel | 2 | 0 docs/tests/CI |
| 🆕 new | [`85731f96`](https://github.com/tekulvw/ps3recomp/commit/85731f96409718611d1fc1a73a254492418a154b) | 2026-11-25 | ci: cache Linux compiles in sccache on the in-house S3 store | 5 | 0 docs/tests/CI |
| 🆕 new | [`b9b44350`](https://github.com/tekulvw/ps3recomp/commit/b9b443505dac748c6d6c7a478ae3fb0efbc121fc) | 2026-11-25 | fix(gcm): grow the release hold instead of forcing it at 1024 writes | 3 | 3 values a title reads |
| 🆕 new | [`f7dd32a1`](https://github.com/tekulvw/ps3recomp/commit/f7dd32a135873630c68a694ec352f55ea81799af) | 2026-11-25 | fix(spu): say the identical-transfer halt needed its full wall-time w… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`283439c9`](https://github.com/tekulvw/ps3recomp/commit/283439c9236f56bcad6e7143b59f6501cbce6ee8) | 2026-11-25 | fix(gcm): land label releases only after the walker fetches past them | 5 | 3 values a title reads |
| 🆕 new | [`441cdd9b`](https://github.com/tekulvw/ps3recomp/commit/441cdd9b344f4f70a79f2e3b00afcb16253ac175) | 2026-11-25 | fix(spurs): release a legacy taskset's workload slot when it is joined | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`8a3f0533`](https://github.com/tekulvw/ps3recomp/commit/8a3f0533dbc42a8bcbc016efe6cc68c7353c88e6) | 2026-11-25 | feat(fs): optional file overlay over the VFS root (PS3_VFS_OVERLAY) | 6 | 3 values a title reads |
| 🆕 new | [`12780579`](https://github.com/tekulvw/ps3recomp/commit/127805791dda0e7a551fe8d9ed0f7dfc86531b7d) | 2026-11-24 | ci: skip pull request workflows a change cannot reach | 9 | 0 docs/tests/CI |
| 🆕 new | [`d4bf8db2`](https://github.com/tekulvw/ps3recomp/commit/d4bf8db20b73661f55be59e72c3e27fe6166711e) | 2026-11-24 | ci: cancel a pull request's queued and running runs when it closes | 1 | 0 docs/tests/CI |
| 🆕 new | [`4fe26416`](https://github.com/tekulvw/ps3recomp/commit/4fe26416bc4f2116300bf54e094070df86d33bd7) | 2026-11-24 | test(np): give the ticket refill fixture the social tick stub | 1 | 0 docs/tests/CI |
| 🆕 new | [`a6e52855`](https://github.com/tekulvw/ps3recomp/commit/a6e5285561208978811f0bd0ca2faa1f2435000e) | 2026-11-24 | test: give the SPU context registry fixtures 300 s to run | 1 | 0 docs/tests/CI |
| 🆕 new | [`1cac62eb`](https://github.com/tekulvw/ps3recomp/commit/1cac62ebb9ee54644b699ca9d6748890a7f96025) | 2026-11-24 | feat(vulkan): present enlarged colour targets at their own resolution | 9 | 1 other platforms, tools or lifter |
| 🆕 new | [`c46aa713`](https://github.com/tekulvw/ps3recomp/commit/c46aa713779d7e6cf0b1304bb2ad10f7bb169689) | 2026-11-24 | feat(rsx): let the embedding application replace a guest texture's so… | 3 | 2 renderer/runtime |
| 🆕 new | [`e65c850a`](https://github.com/tekulvw/ps3recomp/commit/e65c850a853ad0c590c982657d9aa1f6e0a99643) | 2026-11-24 | feat(np): say once when social events first reach the title | 2 | 3 values a title reads |
| 🆕 new | [`6384710e`](https://github.com/tekulvw/ps3recomp/commit/6384710e02c4d08f55c56c278d84aaca025e6393) | 2026-11-24 | docs(np): point the NP Basic status row at the social provider | 1 | 0 docs/tests/CI |
| 🆕 new | [`52a3ea3c`](https://github.com/tekulvw/ps3recomp/commit/52a3ea3c1a2e4384115d5a32bd834bbb9535f4fe) | 2026-11-24 | feat(np): add an opt-in NP social provider for friends, presence and … | 24 | 3 values a title reads |
| 🆕 new | [`6f9c7ba5`](https://github.com/tekulvw/ps3recomp/commit/6f9c7ba572bd1ef18534a548512221f9ca99d233) | 2026-11-24 | test(spurs): make the withdrawal and service-table mutants observable | 4 | 0 docs/tests/CI |
| 🆕 new | [`62c06060`](https://github.com/tekulvw/ps3recomp/commit/62c060609edc1f12631df89ddfc3f7a58b63039d) | 2026-11-24 | feat(spurs): fall back to the lifted job manager on refusals before a… | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`4b929476`](https://github.com/tekulvw/ps3recomp/commit/4b9294761441ecc20c3e447eea5fcbe98d50a3c9) | 2026-11-24 | fix(spu): let interpreted job code reach native job-manager services | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`112f8c57`](https://github.com/tekulvw/ps3recomp/commit/112f8c573e29bbbd49d970201f7dde37e5a5edb7) | 2026-11-24 | feat(pad): let SDL controllers take a port at their first press | 3 | 3 values a title reads |
| 🆕 new | [`77ac017e`](https://github.com/tekulvw/ps3recomp/commit/77ac017e1ac0b296a540452a4b974546d5d4fe5e) | 2026-11-24 | feat(np): use each portal ticket file once and wait for a fresh one | 4 | 3 values a title reads |
| 🆕 new | [`58ae7734`](https://github.com/tekulvw/ps3recomp/commit/58ae7734685df2db13d468909c6425fc6297cfaa) | 2026-11-24 | feat(pad): read Windows controllers through SDL2 with PS3RECOMP_PAD_U… | 9 | 3 values a title reads |
| 🆕 new | [`6a928148`](https://github.com/tekulvw/ps3recomp/commit/6a9281482f72b7a9e3b75db49471838f7fd9d289) | 2026-11-23 | test(audio): copy the backend name without strcpy in the header test | 1 | 0 docs/tests/CI |
| 🆕 new | [`afa778d4`](https://github.com/tekulvw/ps3recomp/commit/afa778d443093094e5910cd944935ce6a1af5e96) | 2026-11-23 | feat(audio): count host audio timing events for the embedding applica… | 5 | 3 values a title reads |
| 🆕 new | [`feeb9b46`](https://github.com/tekulvw/ps3recomp/commit/feeb9b466123aba2b9d9c1d8bc5bfb371783f92e) | 2026-11-23 | test(spurs): run the second workload on one lane so the in-run flag a… | 2 | 0 docs/tests/CI |
| 🆕 new | [`573caf75`](https://github.com/tekulvw/ps3recomp/commit/573caf7587a405db2caa86e6d56625aee0f003dd) | 2026-11-23 | test: give every remaining fixture compile and link 300 s | 117 | 0 docs/tests/CI |
| 🆕 new | [`e23fd32e`](https://github.com/tekulvw/ps3recomp/commit/e23fd32e60fa778add903dc72cb3a6923c9f667c) | 2026-11-23 | fix(np): answer the imports a linked title calls after its update check | 7 | 3 values a title reads |
| 🆕 new | [`d82a2dd5`](https://github.com/tekulvw/ps3recomp/commit/d82a2dd5ea6c319c1944363f6f1e20ba0779ee59) | 2026-11-23 | fix(netctl): answer the game update check with "no update" | 16 | 3 values a title reads |
| 🆕 new | [`265b4fd1`](https://github.com/tekulvw/ps3recomp/commit/265b4fd1c7c7eb3ab20040ea428f784a7b29e5fe) | 2026-11-23 | test: give every fixture compile 300 s instead of 45 s | 24 | 0 docs/tests/CI |
| 🆕 new | [`eab8732c`](https://github.com/tekulvw/ps3recomp/commit/eab8732cc889088cddc787d49c29ed84c9ef98de) | 2026-11-23 | fix(spu): register the miss and DMA-shape counters' switches with bot… | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`b18dd092`](https://github.com/tekulvw/ps3recomp/commit/b18dd09244bb1d4d3fdc82859a2ce36dd3955382) | 2026-11-23 | test(spu): give the interpreter fixtures' sanitizer compiles 300 s in… | 4 | 0 docs/tests/CI |
| 🆕 new | [`87118315`](https://github.com/tekulvw/ps3recomp/commit/87118315ecb19a46318c9f3a7492ebc77ef0210d) | 2026-11-23 | docs(spurs): register-file events stay out of a shadow comparison | 1 | 0 docs/tests/CI |
| 🆕 new | [`270acf17`](https://github.com/tekulvw/ps3recomp/commit/270acf17434c37fc5a9d8ed6eada5a1d634010b7) | 2026-11-23 | fix(spurs): write local-store read events to the recording file only | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`91297400`](https://github.com/tekulvw/ps3recomp/commit/9129740069c8423f1bc7f4c2875069e4d3f13253) | 2026-11-23 | docs(spurs): local-store read events stay out of a shadow comparison | 1 | 0 docs/tests/CI |
| 🆕 new | [`33c8b09b`](https://github.com/tekulvw/ps3recomp/commit/33c8b09b5f110e08b882222beac6f861f9a4546c) | 2026-11-23 | test(spurs): anchor the armed-without-switch mutant on the merged LS-… | 1 | 0 docs/tests/CI |
| 🆕 new | [`17ec4086`](https://github.com/tekulvw/ps3recomp/commit/17ec408667f96f5f01c6bb7775b778f00cb6e969) | 2026-11-23 | test(spurs): publish the race entries inside the exit window so a ski… | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`852c9176`](https://github.com/tekulvw/ps3recomp/commit/852c91764e8e3898db1e7075f0b98222835eb683) | 2026-11-23 | test(input): the macOS window pad merges into a controller | 2 | 0 docs/tests/CI |
| 🆕 new | [`4259ba8c`](https://github.com/tekulvw/ps3recomp/commit/4259ba8c69f018a8079cf45398675406435c2ff4) | 2026-11-23 | feat(input): merge the keyboard pad into a connected controller | 12 | 3 values a title reads |
| 🆕 new | [`372aaef5`](https://github.com/tekulvw/ps3recomp/commit/372aaef5d3742990bcacddcc7a268408763ada23) | 2026-11-23 | feat(input): Windows keyboard pad uses the Linux layout | 9 | 3 values a title reads |
| 🆕 new | [`f5ec257c`](https://github.com/tekulvw/ps3recomp/commit/f5ec257c30adc75e3249487f49777864c3c53d05) | 2026-11-23 | feat(np): return exact bytes from a local ticket file | 5 | 3 values a title reads |

## mario910/ps3recomp (since 2026-11-21)

### Releases: 0 to look at

Not listed: none.

### Commits on `master` not in the trunk: 42 to look at

Not listed: 1 triaged: merged; 2 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`bba47a04`](https://github.com/mario910/ps3recomp/commit/bba47a042f4d71b17bdf032c9ad79255e886a815) | 2026-12-05 | Allow the longest scaled window-position expression | 1 | 2 renderer/runtime |
| 🆕 new | [`cc4a121a`](https://github.com/mario910/ps3recomp/commit/cc4a121af309f7351427ddd7c6945d90b879b656) | 2026-12-05 | Keep SPURS job chains active across pending passes | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`7008721d`](https://github.com/mario910/ps3recomp/commit/7008721d101fab6864e51e1bc8b9ea6ac45d1a9f) | 2026-12-05 | Route SPU thread DMA aliases outside the guest RAM fast paths | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`b90197ed`](https://github.com/mario910/ps3recomp/commit/b90197ed22a4a8156181a88e48b57ff5fc62106a) | 2026-12-05 | Recognize invariant vertex positions in the Metal shader fixture | 1 | 0 docs/tests/CI |
| 🆕 new | [`71bd6895`](https://github.com/mario910/ps3recomp/commit/71bd6895f136e6d75fed14f91654a935f9009299) | 2026-12-05 | Preserve RSX vertex addressing and compressed texture uploads | 7 | 2 renderer/runtime |
| 🆕 new | [`a8b270e7`](https://github.com/mario910/ps3recomp/commit/a8b270e71e61f55e9ac275a2d0e933a35552f07a) | 2026-12-05 | Restore user clips, sampler borders, and fragment shader semantics | 8 | 2 renderer/runtime |
| 🆕 new | [`6757161e`](https://github.com/mario910/ps3recomp/commit/6757161e942271a0ccc603e5fef30505cdace725) | 2026-12-05 | Match AVX2 conversions to the scalar saturation order | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`7d07b5cf`](https://github.com/mario910/ps3recomp/commit/7d07b5cfc29fe2f692ffe222b4084afd4e39c314) | 2026-12-05 | Share the legacy subchannel mode with upload batches | 1 | 3 values a title reads |
| 🆕 new | [`3833827e`](https://github.com/mario910/ps3recomp/commit/3833827eb03ef880e25380219f65f8a85cf506f4) | 2026-12-05 | Use one PUT hook in each standalone PPU fixture | 5 | 0 docs/tests/CI |
| 🆕 new | [`5fdcf6b3`](https://github.com/mario910/ps3recomp/commit/5fdcf6b38688813bb5fe1a695b0367c1d858fa7c) | 2026-12-05 | Restore bounded RSX uploads and depth snapshot coverage | 9 | 3 values a title reads |
| 🆕 new | [`87c19c7f`](https://github.com/mario910/ps3recomp/commit/87c19c7fd0c284443a6e3cc9f006f05c899971b9) | 2026-12-05 | Restore upstream x86 SPU integer and estimate helpers | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`13145f19`](https://github.com/mario910/ps3recomp/commit/13145f198e942bf39e005dd7a55117905af54e4b) | 2026-12-05 | Restore the dispatch cache and link standalone SPU fixtures | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`98d068d2`](https://github.com/mario910/ps3recomp/commit/98d068d2a696f5b6431faafbfba21c93309b8daa) | 2026-12-05 | Preserve the SPU context field used by existing titles | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`f48774c8`](https://github.com/mario910/ps3recomp/commit/f48774c8672f7f702e784da06ba664519c094a15) | 2026-12-05 | Resume SPURS job chains and honor guest SPU priorities | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`fb43bfea`](https://github.com/mario910/ps3recomp/commit/fb43bfeae3aaf774ae4649327c0cd554c29a27b3) | 2026-12-05 | Invalidate MFC lookup cache on context removal | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`4ddc9303`](https://github.com/mario910/ps3recomp/commit/4ddc93030d5ff7caaf30ac3433f7b0d03efce22a) | 2026-12-05 | Restore opt-in ARM64 SPU rounding mode | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`834defed`](https://github.com/mario910/ps3recomp/commit/834defed2973907a9d44b7778fb0d9d4438b3ea1) | 2026-12-05 | Restore verified SPU overlay residency and dispatch | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`7a702b94`](https://github.com/mario910/ps3recomp/commit/7a702b94c9d76ab62554e423eb3329cf2749d7e9) | 2026-12-05 | Restore the generated SPU direct-branch runtime ABI | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`da8554ed`](https://github.com/mario910/ps3recomp/commit/da8554ed12b6dbfa0f8fe6c08cb1ac6a91341f8b) | 2026-12-05 | Restore upstream flip and FIFO synchronization on the retained renderer | 17 | 3 values a title reads |
| 🆕 new | [`c7c1126a`](https://github.com/mario910/ps3recomp/commit/c7c1126a0176007f2b2a6f6f3a8cf9113cd9beb9) | 2026-12-05 | Restore single-channel depth texture remapping | 1 | 2 renderer/runtime |
| 🆕 new | [`c3f08ea7`](https://github.com/mario910/ps3recomp/commit/c3f08ea703359bb697151d2d85062a96167fa41e) | 2026-12-05 | Restore Apple timer precision and Metal depth rectangle clears | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`fa355491`](https://github.com/mario910/ps3recomp/commit/fa35549107e2959096ca88feaff823983e98a52a) | 2026-12-05 | Provide standalone signaling and SPURS coordinator fixture hooks | 2 | 0 docs/tests/CI |
| 🆕 new | [`df1eddf8`](https://github.com/mario910/ps3recomp/commit/df1eddf828a5afd3ee75f57b1abf5fa78013aaab) | 2026-12-05 | Exercise the retained compact EA-to-IO lookup | 3 | 3 values a title reads |
| 🆕 new | [`47680ab1`](https://github.com/mario910/ps3recomp/commit/47680ab1c4bc6f6b2d5bb87ea43acceedc474cb7) | 2026-12-05 | Keep guest RSX offset tables in sync with IO mappings | 1 | 3 values a title reads |
| 🆕 new | [`e8e1a0a0`](https://github.com/mario910/ps3recomp/commit/e8e1a0a0abb903cee2e0c2bc6e7bb2aa8d3a2aae) | 2026-12-05 | Honor raw SPU stop requests in channel operations | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`67897a95`](https://github.com/mario910/ps3recomp/commit/67897a95ab7125f6e9df6cecf39eae51ef47e724) | 2026-12-05 | Report dropped SPU programs and guard only guest buffers | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`5c2ff589`](https://github.com/mario910/ps3recomp/commit/5c2ff589966a7c57ae78b5d7b54aed0171a5b0d4) | 2026-12-05 | Restore SPU reservation and event handling and fix standalone fixtures | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`6392c28c`](https://github.com/mario910/ps3recomp/commit/6392c28c1c227857bdb1878c4d2c731a30aab4d4) | 2026-12-05 | Keep Vulkan FPS telemetry compatible with the Buzz SDL patch | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`544fbfd7`](https://github.com/mario910/ps3recomp/commit/544fbfd7d97f7a2f762cd26a9ea9a0eb8fd35e10) | 2026-12-05 | Restore coherent SPURS wakeups and opt-in Vulkan FPS reporting | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`5165781d`](https://github.com/mario910/ps3recomp/commit/5165781d44d5f3431c5bff1d51663dee9b1ea948) | 2026-12-05 | Fix cross-platform timer and standalone fixture dependencies | 36 | 4 SPU/SPURS/threads |
| 🆕 new | [`af14ff09`](https://github.com/mario910/ps3recomp/commit/af14ff094eb7de145ce4114e3d242eda6af53a08) | 2026-12-05 | Reconcile renderer checks with the retained backend interfaces | 6 | 1 other platforms, tools or lifter |
| 🆕 new | [`0ccb872a`](https://github.com/mario910/ps3recomp/commit/0ccb872aa2ee1d4e43ea5b2a34e618d70b12796b) | 2026-12-05 | Fix CI flag quoting and collect standalone failures | 3 | 0 docs/tests/CI |
| 🆕 new | [`826c272c`](https://github.com/mario910/ps3recomp/commit/826c272c69a77d2dc0a50787df77826a37e04483) | 2026-12-05 | Fix Windows linkage for SPU standalone checks | 3 | 0 docs/tests/CI |
| 🆕 new | [`8a51cc3b`](https://github.com/mario910/ps3recomp/commit/8a51cc3b92e54c61ddc0562e1902ff0fb6d153f3) | 2026-12-05 | Fix SPU drain resume and standalone DMA checks | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`9e0a6146`](https://github.com/mario910/ps3recomp/commit/9e0a614601607c8db14a70908acf0d01beb02dd5) | 2026-12-05 | Restore SPU channel and atomic DMA semantics | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`cd6ccbc0`](https://github.com/mario910/ps3recomp/commit/cd6ccbc03b8c355b7d7c4c725c5dd5445e5c902a) | 2026-12-05 | Supply Windows guest-wake hooks to standalone fixtures | 5 | 0 docs/tests/CI |
| 🆕 new | [`8b2b1110`](https://github.com/mario910/ps3recomp/commit/8b2b111081277107ae5819a86f6da7f534c43c48) | 2026-12-05 | Link SDK fixtures against retained SPU runtime | 10 | 0 docs/tests/CI |
| 🆕 new | [`4c9ba359`](https://github.com/mario910/ps3recomp/commit/4c9ba359cfe938c382237c36d7b21c8bf9fe36c9) | 2026-12-05 | Fix retained SPU and renderer compatibility checks | 26 | 4 SPU/SPURS/threads |
| 🆕 new | [`02cc5348`](https://github.com/mario910/ps3recomp/commit/02cc5348119b2d91485fb9d80b97a7a7712411c5) | 2026-12-05 | Keep the camera background out of static TLS | 1 | 3 values a title reads |
| 🆕 new | [`e3051ff6`](https://github.com/mario910/ps3recomp/commit/e3051ff6c18d15c20a836cd08a4a646dcaa1d45c) | 2026-12-05 | Reconcile upstream v0.20 merge for native Buzz builds | 36 | 4 SPU/SPURS/threads |
| 🆕 new | [`385f552c`](https://github.com/mario910/ps3recomp/commit/385f552c5d63babc90ffbdacfdd7a36b9e068887) | 2026-11-23 | Use the portable monotonic timer for RSX causal profiling | 1 | 2 renderer/runtime |
| 🆕 new | [`137563c2`](https://github.com/mario910/ps3recomp/commit/137563c2a72472235004f7016f1114966754991b) | 2026-11-23 | Reduce SPU transfer, waiter and RSX draw overhead | 17 | 4 SPU/SPURS/threads |

## Ariq139/ps3recomp (since 2026-11-21)

### Releases: 0 to look at

Not listed: none.

### Commits on `master` not in the trunk: 308 to look at

Not listed: 5 triaged: merged, 1 triaged: evaluate; 108 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`8d87d6b0`](https://github.com/Ariq139/ps3recomp/commit/8d87d6b054f6ef4154fbbb02e11fefa9eaf9ad03) | 2026-12-09 | Reduce redundant scheduler scans and renderer speculation | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`7bd60895`](https://github.com/Ariq139/ps3recomp/commit/7bd60895d5f094496be5e63422754be861de1793) | 2026-12-09 | Avoid redundant shader prewarm probes and retry budget-denied packets | 4 | 2 renderer/runtime |
| 🆕 new | [`194cf7b2`](https://github.com/Ariq139/ps3recomp/commit/194cf7b24997e851a5628d01982b31bd8e4a714d) | 2026-12-08 | Report 30 FPS deadline overlap and document validation boundaries | 4 | 1 other platforms, tools or lifter |
| 🆕 new | [`ed6b1f72`](https://github.com/Ariq139/ps3recomp/commit/ed6b1f72a5a2672dfdea71d19e3efa91d48e4796) | 2026-12-08 | Coalesce complete indexed quad runs and isolate coherence shard cache… | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`4e61baa6`](https://github.com/Ariq139/ps3recomp/commit/4e61baa66c7b266c35b173137916514a802ef041) | 2026-12-08 | Add fence-retired texture staging ring and optional PPU PGO campaign | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`6c049cdd`](https://github.com/Ariq139/ps3recomp/commit/6c049cdd809920b98e9907a8532252576d3a45f4) | 2026-12-08 | Keep speculative shader compilation in a bounded persistent worker | 2 | 2 renderer/runtime |
| 🆕 new | [`3b394839`](https://github.com/Ariq139/ps3recomp/commit/3b394839d09bd837433aa00a6bd97a0ee72b3bee) | 2026-12-08 | Reduce adaptive core pressure, REF poll lock traffic and JQ priority … | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`776a5b30`](https://github.com/Ariq139/ps3recomp/commit/776a5b3019fc9c861f228682a029321160d6f076) | 2026-12-08 | Preserve serial fallback under worker budget and document opt-in vali… | 4 | 3 values a title reads |
| 🆕 new | [`13dbbef1`](https://github.com/Ariq139/ps3recomp/commit/13dbbef1a542b02a54406806d631de44df779a9a) | 2026-12-08 | Prototype bounded D3D12 scanout handoff with explicit flip completion… | 8 | 3 values a title reads |
| 🆕 new | [`d5f12f1d`](https://github.com/Ariq139/ps3recomp/commit/d5f12f1d81db690fa1e573c6cc704e84f76aa588) | 2026-12-08 | Budget renderer helpers and overlap immutable shader compilation with… | 2 | 2 renderer/runtime |
| 🆕 new | [`7e1a989d`](https://github.com/Ariq139/ps3recomp/commit/7e1a989deef77e244e596f49b93a49152de14d86) | 2026-12-08 | Add topology-aware Windows soft placement and adaptive helper budget | 5 | 2 renderer/runtime |
| 🆕 new | [`8368d00d`](https://github.com/Ariq139/ps3recomp/commit/8368d00d6439efa1e223a02249e5034816fac1cb) | 2026-12-08 | Add opt-in dependency dispatch and host CPU contention experiments | 14 | 4 SPU/SPURS/threads |
| 🆕 new | [`ba690fa7`](https://github.com/Ariq139/ps3recomp/commit/ba690fa7092fadfa0a0f1809b3a432fad2a9cdf7) | 2026-12-08 | Prepare ten-loop local manifests and geometry differential fixtures | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`527db9a1`](https://github.com/Ariq139/ps3recomp/commit/527db9a1011f3602c95344811646f84ca6b65c29) | 2026-12-08 | Integrate geometry plans with chained replay and fix profile insertion | 4 | 1 other platforms, tools or lifter |
| 🆕 new | [`32d11e21`](https://github.com/Ariq139/ps3recomp/commit/32d11e2168d880f6fad9adeab301b9c2372c2040) | 2026-12-08 | Implement guarded geometry helpers and block-local optimizer | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`e310ef08`](https://github.com/Ariq139/ps3recomp/commit/e310ef0878acd609668a3efa4e0cf1ad48faac27) | 2026-12-08 | Keep diagnostic artifacts and scratch outputs out of Git | 21 | 2 runtime (unmatched) |
| 🆕 new | [`c9033219`](https://github.com/Ariq139/ps3recomp/commit/c90332194f84ad92ed3c25e3a89f8503b3b186f7) | 2026-12-08 | Organize project navigation and archive historical artifacts | 16 | 2 runtime (unmatched) |
| 🆕 new | [`74e52c0f`](https://github.com/Ariq139/ps3recomp/commit/74e52c0f9de490b3896aa5a51c45b47e09a53447) | 2026-12-08 | Specialize verified invariant SPU word interleaves | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`e65fe6aa`](https://github.com/Ariq139/ps3recomp/commit/e65fe6aace43597be31505b7143bc82aabd2d6a9) | 2026-12-08 | Fix verified SPU replay fixture dependency path | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`4d73c25d`](https://github.com/Ariq139/ps3recomp/commit/4d73c25d17e56dec51a9750e1e1dd29190c3401f) | 2026-12-08 | Gate and profile verified SPU geometry loop chains | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`e3ed89e2`](https://github.com/Ariq139/ps3recomp/commit/e3ed89e2f9268d098f61d9b769091718e9eba96a) | 2026-12-08 | Document third optimization batch, activation gates and isolated vali… | 1 | 0 docs/tests/CI |
| 🆕 new | [`fdbe87f4`](https://github.com/Ariq139/ps3recomp/commit/fdbe87f44124e89f738817dbd2e25c6b14a0eb2b) | 2026-12-08 | Cache exact static D3D12 draw templates without caching guest address… | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`f96652d4`](https://github.com/Ariq139/ps3recomp/commit/f96652d459afe51a75eb34d3de630b882570a5b8) | 2026-12-08 | Recycle exact texture snapshots and extend indexed selection and Mort… | 7 | 2 renderer/runtime |
| 🆕 new | [`3ed58863`](https://github.com/Ariq139/ps3recomp/commit/3ed588634c6d70c87df6168408971a6da10dfa33) | 2026-12-08 | Add an explicit persistent pure-kernel worker pool with synchronous l… | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`25a5d8a3`](https://github.com/Ariq139/ps3recomp/commit/25a5d8a3700b8beb8c8130e7262746ccd5e066eb) | 2026-12-08 | Add bounded associative SPURS image reuse and outline DMA diagnostics | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`3735c541`](https://github.com/Ariq139/ps3recomp/commit/3735c54198c04fcca14dc576d9b1059137bf9c4a) | 2026-12-08 | Cache immutable job dispatch and reset geometry; add reservation subg… | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`6db32884`](https://github.com/Ariq139/ps3recomp/commit/6db32884e3c9c188870b2227f9352033b3852d53) | 2026-12-08 | Document second critical-path batch, validation and runtime gates | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`409c2397`](https://github.com/Ariq139/ps3recomp/commit/409c2397dc45bf1c8194f8f5bf142e62443590f5) | 2026-12-08 | Add standalone scaled-blit access-order and audio ramp equivalence fi… | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`663080e2`](https://github.com/Ariq139/ps3recomp/commit/663080e2e1e572d397cb6a5c6c83bd0a1a720ae4) | 2026-12-08 | Reuse exact indexed VMX addresses and extend PPU and SPU regression c… | 6 | 1 other platforms, tools or lifter |
| 🆕 new | [`be573158`](https://github.com/Ariq139/ps3recomp/commit/be573158d2364f4cb3864dbd96d6fd3cebf9cc04) | 2026-12-08 | Improve recent PSO reuse, sampler handle/hash overhead and linear sca… | 4 | 3 values a title reads |
| 🆕 new | [`d366f886`](https://github.com/Ariq139/ps3recomp/commit/d366f88639c3f44862833c4eb439706c9ddcb034) | 2026-12-08 | Snapshot eligible audio gain ramps and cache mixer launch options | 1 | 3 values a title reads |
| 🆕 new | [`476dcc0c`](https://github.com/Ariq139/ps3recomp/commit/476dcc0cf221f50b053f9d5ef142d6a6d7096d17) | 2026-12-08 | Specialize registered PPU call sites and extend adjacent floating-poi… | 4 | 2 renderer/runtime |
| 🆕 new | [`358a0a71`](https://github.com/Ariq139/ps3recomp/commit/358a0a7169ea522644a74e16c864ac4e57191307) | 2026-12-08 | Extend private LS alias proofs, head-entry loop discovery and DMA not… | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`b6ca22f8`](https://github.com/Ariq139/ps3recomp/commit/b6ca22f8d1130715e82a92fb69e7281f180dfab9) | 2026-12-08 | Document critical-path switches, exact standalone validation and inte… | 1 | 0 docs/tests/CI |
| 🆕 new | [`35ff8317`](https://github.com/Ariq139/ps3recomp/commit/35ff83178a781f64c7aae99b550fdcc4263bc609) | 2026-12-08 | Add audited RSX raw vertex write generations and extend runtime regre… | 7 | 2 renderer/runtime |
| 🆕 new | [`0406acbc`](https://github.com/Ariq139/ps3recomp/commit/0406acbc654c291fbb279e403a992b75c179db3f) | 2026-12-08 | Consume aligned cached vertex IDs and fuse SIMD index decode with bounds | 7 | 2 renderer/runtime |
| 🆕 new | [`7740f112`](https://github.com/Ariq139/ps3recomp/commit/7740f112e663436c07bd0dc419d338f8bc39778c) | 2026-12-08 | Add scoped private MFC, direct LS staging, compact interpreter blocks… | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`2757680b`](https://github.com/Ariq139/ps3recomp/commit/2757680bd73199bdff928b277e103caab2218979) | 2026-12-08 | Remove redundant coherency locks and streamline DMA and VP upload hot… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`a7b5f830`](https://github.com/Ariq139/ps3recomp/commit/a7b5f8308bf12695930fa53d4063a2ea60a155a5) | 2026-12-08 | Fix Windows build and RSX upload validation | 8 | 3 values a title reads |
| 🆕 new | [`46996682`](https://github.com/Ariq139/ps3recomp/commit/46996682661d16238d26ed9a5a9facb6f1f6cb1d) | 2026-12-07 | Validate constant-generation cache ownership and add round-four perfo… | 7 | 3 values a title reads |
| 🆕 new | [`818f4b08`](https://github.com/Ariq139/ps3recomp/commit/818f4b08f6095a7f3559b81cd5761a8695900c80) | 2026-12-07 | Fix leaf drain build visibility and waiter-priority credit; add nativ… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`aa077ab0`](https://github.com/Ariq139/ps3recomp/commit/aa077ab0f429201ccd6d2f312fb950c27d51106d) | 2026-12-07 | Record isolated round four PPU generator fixture validation | 1 | 0 docs/tests/CI |
| 🆕 new | [`745f593e`](https://github.com/Ariq139/ps3recomp/commit/745f593e6a5160e8f2fa3c7b70985a023fb6114f) | 2026-12-07 | Document round four optimization switches, capture gates and outstand… | 1 | 0 docs/tests/CI |
| 🆕 new | [`4cc6f052`](https://github.com/Ariq139/ps3recomp/commit/4cc6f052f2ece3d075396982408e7cce20b41e8b) | 2026-12-07 | Discover measured hot SPU loop candidates through existing capture-on… | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`d95bc723`](https://github.com/Ariq139/ps3recomp/commit/d95bc7237c627ceb529f7507acc7877114569e5c) | 2026-12-07 | Add guarded D3D12 indirect draw runs with fence-owned arguments | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`8ffcd7e9`](https://github.com/Ariq139/ps3recomp/commit/8ffcd7e9e242a49196a2d5c9f08f0d8049ba1d0d) | 2026-12-07 | Fast exact PSO input matching and bounded parallel guest-FP shader pr… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`debec390`](https://github.com/Ariq139/ps3recomp/commit/debec3905ccdd84ecbdfa3c444c7926d84119b4a) | 2026-12-07 | Extend proven leaf returns, private LS forwarding and adjacent PPU me… | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`c0cdf968`](https://github.com/Ariq139/ps3recomp/commit/c0cdf9689830ad704db8e19766411ac550a3d83e) | 2026-12-07 | Add audited fragment metadata watch and bounded waiter-aware queue se… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`9d8d2a95`](https://github.com/Ariq139/ps3recomp/commit/9d8d2a9561e1482a662b8b48a737db86c5b95b55) | 2026-12-07 | Add guarded GCM scaled row stores and D3D12 VP constant generation reuse | 4 | 3 values a title reads |
| 🆕 new | [`af5ba42b`](https://github.com/Ariq139/ps3recomp/commit/af5ba42b613e98de1ceffe9d788dbf772abc5f5c) | 2026-12-07 | Experiment with eligible worker wakes and queue-local producer notifi… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`9c342a80`](https://github.com/Ariq139/ps3recomp/commit/9c342a809a7a8ac87c1e4dc151d5404aaeaca49e) | 2026-12-07 | Document round-three XRD experiments and isolated validation | 1 | 0 docs/tests/CI |
| 🆕 new | [`35041ad2`](https://github.com/Ariq139/ps3recomp/commit/35041ad23af818b8b49c66e3bad5112896f83b66) | 2026-12-07 | Extend guarded linear scaling and shared backend constant reuse; add … | 7 | 3 values a title reads |
| 🆕 new | [`c92be309`](https://github.com/Ariq139/ps3recomp/commit/c92be3095f2ee5a2df9da6920839cda03e4661d4) | 2026-12-07 | Reuse unmodified feedback surfaces, batch sampled-resource barriers a… | 6 | 2 renderer/runtime |
| 🆕 new | [`4efb176f`](https://github.com/Ariq139/ps3recomp/commit/4efb176f8b1ff0c9866422756013646b2a90d9a3) | 2026-12-07 | Add OS-tracked private LS resets, dirty shared constant staging and A… | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`e95a3994`](https://github.com/Ariq139/ps3recomp/commit/e95a39946dedbba7b0debe2e2301c826873823ec) | 2026-12-07 | Add guarded MFC submit, pure SPU leaf inlining, ready-head scheduling… | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`97eb95fe`](https://github.com/Ariq139/ps3recomp/commit/97eb95fe6d3a08c39cdd7353b618054d5a23d977) | 2026-12-07 | Document additional XRD hot paths and isolated SSE2 validation | 2 | 0 docs/tests/CI |
| 🆕 new | [`18e07356`](https://github.com/Ariq139/ps3recomp/commit/18e073568c2b0f4a154cd742d71516e928121fe4) | 2026-12-07 | Add exact SSE2 SPU estimates and paired shader/base PSO compilation | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`963a9cb6`](https://github.com/Ariq139/ps3recomp/commit/963a9cb6c542a48e35974caec86c50edcc8036c6) | 2026-12-07 | Add D3D12 upload arena, footprint and resource indexes, address-based… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`1d87a069`](https://github.com/Ariq139/ps3recomp/commit/1d87a0697072cb0b62953042ce542c533895a5bf) | 2026-12-07 | Add bounded PPU CFG state promotion, context reservation tracking, SP… | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`a95991f3`](https://github.com/Ariq139/ps3recomp/commit/a95991f3c1d2d0781149aafff370332159a06dc0) | 2026-12-07 | Consolidate XRD build optimizations under one opt-in profile | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`d447e14e`](https://github.com/Ariq139/ps3recomp/commit/d447e14ecd226210ab4e8375b256f82a0a7a6f3f) | 2026-12-07 | Gate independent unrolled FMA pairing on capture replay; register fol… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`9336dafa`](https://github.com/Ariq139/ps3recomp/commit/9336dafa54fee0738567acd8328801d1dd262480) | 2026-12-07 | Experiment with shared-domain sharding for Windows single-line PPU co… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`4a6fbf46`](https://github.com/Ariq139/ps3recomp/commit/4a6fbf467de0170a17ead20a16777a926169430c) | 2026-12-07 | Add opt-in D3D12 compute decode for large swizzled RGBA8 textures | 2 | 2 renderer/runtime |
| 🆕 new | [`6b9907c2`](https://github.com/Ariq139/ps3recomp/commit/6b9907c22eee8132cb7c9c24d3c021a10d11c682) | 2026-12-07 | Expose experimental three-slot D3D12 submissions and SIMD build switches | 3 | 2 renderer/runtime |
| 🆕 new | [`6448a537`](https://github.com/Ariq139/ps3recomp/commit/6448a53709200e495e85356c4277f5d266e43ba3) | 2026-12-07 | Add audited write-generation reuse for immutable SPURS images and sha… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`4ec1c103`](https://github.com/Ariq139/ps3recomp/commit/4ec1c1037b7ca929b0f8fe884d7695127cf1181e) | 2026-12-07 | Add bounded interpreter blocks, PPU multiword memory fast paths, JobG… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`ec50d6ec`](https://github.com/Ariq139/ps3recomp/commit/ec50d6ec3d01988ea3382b7ae07049a923cf1bff) | 2026-12-07 | Add opt-in VMX SIMD, SPU masked hashes and halfword shifts, small DMA… | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`be56b188`](https://github.com/Ariq139/ps3recomp/commit/be56b188b14cb4f10c3f1ff6c27d899fb02e44d4) | 2026-12-07 | Bulk-dispatch published GCM shader packets to register-file engines | 8 | 3 values a title reads |
| 🆕 new | [`f8b88fbd`](https://github.com/Ariq139/ps3recomp/commit/f8b88fbd0a7099080242ac20cb13c18c9a9ca9c4) | 2026-12-07 | Add opt-in closed SPU CFG loop promotion and immutable job-plan cache | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`fe79a092`](https://github.com/Ariq139/ps3recomp/commit/fe79a092738257708e5df25e328d7bb3bbc9821e) | 2026-12-07 | Disable CI workflows | 4 | 0 docs/tests/CI |
| 🆕 new | [`99f158ae`](https://github.com/Ariq139/ps3recomp/commit/99f158aeaf653ecb197ea0f002d78578a6e7f26f) | 2026-12-07 | Vectorize stereo and six-channel audio producers under existing SIMD … | 4 | 3 values a title reads |
| 🆕 new | [`b1467de4`](https://github.com/Ariq139/ps3recomp/commit/b1467de42e471e36fcd96b02aa79185f274faf55) | 2026-12-07 | Index exact RSX texture keys, retain layouts and maintain constant-ti… | 4 | 2 renderer/runtime |
| 🆕 new | [`a628e997`](https://github.com/Ariq139/ps3recomp/commit/a628e997ffd056beb5e2272106ea5d6f48c32cd3) | 2026-12-07 | Skip empty SPU reservation regions with monotonic bitmap summary | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`3ea7e0be`](https://github.com/Ariq139/ps3recomp/commit/3ea7e0be21acde3da446aae4d4c207009f079603) | 2026-12-07 | Remove branch-specific optimization CI at user request | 1 | 0 docs/tests/CI |
| 🆕 new | [`579b340d`](https://github.com/Ariq139/ps3recomp/commit/579b340de0d6b4078926be239703133433ee1709) | 2026-12-07 | Keep generated inline memory macros out of PPU loader ABI definitions | 1 | 2 renderer/runtime |
| 🆕 new | [`345ac074`](https://github.com/Ariq139/ps3recomp/commit/345ac0744281c46a48edad4ff3d16786c1dc5241) | 2026-12-07 | Add branch-scoped baseline and optimized runtime validation CI | 1 | 0 docs/tests/CI |
| 🆕 new | [`86fe2921`](https://github.com/Ariq139/ps3recomp/commit/86fe2921c78513ec5c13ec53addc6fc5265641ac) | 2026-12-07 | Exercise event flag retirement interleavings and private MFC owner li… | 5 | 1 other platforms, tools or lifter |
| 🆕 new | [`88a2a3b5`](https://github.com/Ariq139/ps3recomp/commit/88a2a3b558c8b36abd8c06dd0dec96379fdf52a2) | 2026-12-07 | Invalidate cached RSX CONTROL2 writes and exercise both draw-engine p… | 3 | 2 renderer/runtime |
| 🆕 new | [`1b45f675`](https://github.com/Ariq139/ps3recomp/commit/1b45f675dfeef97ad3aea9605d4a975bae21dbec) | 2026-12-07 | Tighten JobQueue shutdown preflight and document follow-up validation | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`b9051348`](https://github.com/Ariq139/ps3recomp/commit/b90513484b1f5d9fe7fc7737944b4caa4c08e2a4) | 2026-12-07 | Vectorize saturating VMX multiply-accumulate with exact overflow and … | 3 | 2 renderer/runtime |
| 🆕 new | [`71c204cd`](https://github.com/Ariq139/ps3recomp/commit/71c204cdb391c58bcc533d44dad568d956ab187b) | 2026-12-07 | Specialize predicted LS-loaded SPU shuffle controls with exact regist… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`01cbea95`](https://github.com/Ariq139/ps3recomp/commit/01cbea95387d33854a562d64e1476cd2ef296ea4) | 2026-12-07 | Index JobQueue IDs and preflight nonblocking guest-copy admission | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`6791884c`](https://github.com/Ariq139/ps3recomp/commit/6791884cefc3fbbc749700ffc2729ad35204dd1c) | 2026-12-07 | Cache derived shader texture features on existing per-unit invalidation | 1 | 2 renderer/runtime |
| 🆕 new | [`1d48967f`](https://github.com/Ariq139/ps3recomp/commit/1d48967fe2e37c87b1e0b344f236baf2e1a312a8) | 2026-12-07 | Cache shared draw-engine shader metadata with exact fragment payload … | 4 | 2 renderer/runtime |
| 🆕 new | [`28c4a123`](https://github.com/Ariq139/ps3recomp/commit/28c4a123c779a2f94e3359fef6ce272599abd152) | 2026-12-07 | Use guarded per-owner MFC access and retire event flags without table… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`b61f4a71`](https://github.com/Ariq139/ps3recomp/commit/b61f4a713c56069326658d3862e6b72ae47faa25) | 2026-12-07 | Synchronize PPU profiler inverse registry and split registered indire… | 1 | 2 renderer/runtime |
| 🆕 new | [`567387c5`](https://github.com/Ariq139/ps3recomp/commit/567387c53e3835cc4edaa5284ba47630f5bf963d) | 2026-12-02 | Preserve actual direct HLE caller metadata and document six-optimizat… | 6 | 3 values a title reads |
| 🆕 new | [`7ee88095`](https://github.com/Ariq139/ps3recomp/commit/7ee8809556e5357b5078216f41fa6be0bf7310f5) | 2026-12-02 | Wake only matching event flag waiters and pin native lock lifetime | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`4ec95fe5`](https://github.com/Ariq139/ps3recomp/commit/4ec95fe556544fdfbbf4fefd4a305bc510c9ed7b) | 2026-12-02 | Track vertex microcode modification ranges for D3D12 metadata reuse | 9 | 3 values a title reads |
| 🆕 new | [`8bb82081`](https://github.com/Ariq139/ps3recomp/commit/8bb820814e17449348e878a7cfd72c6baf490b71) | 2026-12-02 | Specialize proven straight-line SPU shuffle controls for native SIMD | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`c3406d13`](https://github.com/Ariq139/ps3recomp/commit/c3406d13c1b07d86928b6e1df1fdc311f24b9b41) | 2026-12-02 | Add bounded sparse PPU registry shadow and callsite regression coverage | 5 | 2 renderer/runtime |
| 🆕 new | [`5d2c62b3`](https://github.com/Ariq139/ps3recomp/commit/5d2c62b394f4bb41dd27c3a1f7bfe48f419884fc) | 2026-12-02 | Embed known PPU syscall and import-stub addresses in lifted calls | 4 | 3 values a title reads |
| 🆕 new | [`21951626`](https://github.com/Ariq139/ps3recomp/commit/21951626e283519056c2e909b8b082f234373ce0) | 2026-12-02 | Extend SSE2 VMX profile with modular multiply-accumulate | 3 | 2 renderer/runtime |
| 🆕 new | [`598024fb`](https://github.com/Ariq139/ps3recomp/commit/598024fb9fedb04e47bf143fcf2182e31a29a92e) | 2026-12-02 | Check effective grouped settings in integration fixtures | 5 | 0 docs/tests/CI |
| 🆕 new | [`68c18f9c`](https://github.com/Ariq139/ps3recomp/commit/68c18f9c8352d418e0c38e700938d0fb940a7edb) | 2026-12-02 | Consolidate SPU lifting and capture-loop configuration | 10 | 1 other platforms, tools or lifter |
| 🆕 new | [`cf234cb3`](https://github.com/Ariq139/ps3recomp/commit/cf234cb38b17b6279e343dacb7e5006aa59dea5a) | 2026-12-02 | Group overlapping runtime performance switches with legacy precedence | 19 | 4 SPU/SPURS/threads |
| 🆕 new | [`c51be886`](https://github.com/Ariq139/ps3recomp/commit/c51be8867b076b509b7c08ff05490b092247a617) | 2026-12-02 | Use CI-compatible compiler and generator in CMake fixtures | 2 | 0 docs/tests/CI |
| 🆕 new | [`700c2b46`](https://github.com/Ariq139/ps3recomp/commit/700c2b4648be3de5812b83a10e9b2b82fcf123b9) | 2026-12-02 | Consolidate PR-wide CPU build options into one optimization profile | 11 | 1 other platforms, tools or lifter |
| 🆕 new | [`5af4ebea`](https://github.com/Ariq139/ps3recomp/commit/5af4ebeaa5bf809e1340ac7132b99fa5ca0ab808) | 2026-12-02 | Fix rounding, LS forwarding, signal deadlines and VMX test false passes | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`12ccebb8`](https://github.com/Ariq139/ps3recomp/commit/12ccebb867d202f4fdae0a9b919b8777cfc50110) | 2026-12-02 | Exercise upstream adaptations through actual registry and remap fixtures | 5 | 0 docs/tests/CI |
| 🆕 new | [`deb8062f`](https://github.com/Ariq139/ps3recomp/commit/deb8062f57b4a9b98b75dfb2166f8c6b850de360) | 2026-12-02 | Adapt upstream #896 vertex compaction and remap with legacy D3D12 parity | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`ab071570`](https://github.com/Ariq139/ps3recomp/commit/ab071570b92e5f97b39fab39335f8f99acdc1826) | 2026-12-02 | Index full SPU image/address keys without changing wildcard precedence | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`02d80cdd`](https://github.com/Ariq139/ps3recomp/commit/02d80cdd554bb0db41903815ba7c0e548fd5c1b6) | 2026-12-02 | Adapt upstream SPU return, LS probes, signal and sync hot paths | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`6dbe21e1`](https://github.com/Ariq139/ps3recomp/commit/6dbe21e1a20674d3fc274f79680dadddd8036081) | 2026-12-02 | Add capability-gated mapped D3D12 GPU upload heaps | 6 | 2 renderer/runtime |
| 🆕 new | [`9305307c`](https://github.com/Ariq139/ps3recomp/commit/9305307c35e1343679e40cc0b45f01989285bd22) | 2026-12-02 | Cache bounded raw vertex preparation for local-memory draws | 4 | 2 renderer/runtime |
| 🆕 new | [`57a775b6`](https://github.com/Ariq139/ps3recomp/commit/57a775b6ba04f0b6204a075f8fc90b4302c2e43c) | 2026-12-02 | Index SPU overlay signatures and add native PPU VMX permutation | 11 | 4 SPU/SPURS/threads |
| 🆕 new | [`ba0b6bd8`](https://github.com/Ariq139/ps3recomp/commit/ba0b6bd860ca53aa816265b0b828af69fcb0f44a) | 2026-12-02 | Fix fast DMA statistics image reference after eligibility extraction | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`96ac0cc9`](https://github.com/Ariq139/ps3recomp/commit/96ac0cc9c46dff6ec9ebc2d09056d12321f5a7ce) | 2026-12-02 | Add opt-in predicate-targeted SPURS completion wakeups | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`cc29de3a`](https://github.com/Ariq139/ps3recomp/commit/cc29de3ad8b9a535fd34367938d2f8bae176b5a0) | 2026-12-02 | Add opt-in contiguous private SPU GET list runs | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`dff659b5`](https://github.com/Ariq139/ps3recomp/commit/dff659b540d1f3a892bce86eddc0ed009bf2d719) | 2026-12-01 | Add selective SPU PGO, compiler tuning and LTO experiments with valid… | 6 | 1 other platforms, tools or lifter |
| 🆕 new | [`786249be`](https://github.com/Ariq139/ps3recomp/commit/786249be33f8161caecab2341199861adf8fff41) | 2026-12-01 | Add CPU and OS guarded exact AVX-512 two-vector FMA path | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`d88489e7`](https://github.com/Ariq139/ps3recomp/commit/d88489e7f1c2e9d27155d84e382be7b9f2ee0c3e) | 2026-12-01 | Generate guarded MFC setup fusion and private LS forwarding with inde… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`d7ab5898`](https://github.com/Ariq139/ps3recomp/commit/d7ab5898a1bcb3a9b7964828e4f46f77bafdfcc0) | 2026-12-01 | Wake repeated SPU DMA polls on coherent writes and specialize ordinar… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`632166a7`](https://github.com/Ariq139/ps3recomp/commit/632166a7f78ba56087087a6c6367dc9bb908ccc3) | 2026-12-01 | Add pure-kernel parallel execution harness and raw fallback attributi… | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`f1007c18`](https://github.com/Ariq139/ps3recomp/commit/f1007c18213baf61f308455aecd147f8f78a3632) | 2026-12-01 | Add opt-in dual-ISA SPU dispatch, verified loop manifest and full-lay… | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`feafe199`](https://github.com/Ariq139/ps3recomp/commit/feafe19935024a53de2148eedb9b29b586c3cc0a) | 2026-12-01 | Index guest allocator and add opt-in precommitted descriptor arena wi… | 6 | 3 values a title reads |
| 🆕 new | [`90bdfe19`](https://github.com/Ariq139/ps3recomp/commit/90bdfe1962aa374e13428cdd482a6e0c13de0e7f) | 2026-12-01 | Reduce exact SSE FMA cost and extend opt-in SPU register regions | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`4e4ef9a0`](https://github.com/Ariq139/ps3recomp/commit/4e4ef9a077172ce8366aa45b0ee2238d83318564) | 2026-12-01 | Attribute job phases, fence and reference delays; add regression cove… | 13 | 4 SPU/SPURS/threads |
| 🆕 new | [`3a5aef3b`](https://github.com/Ariq139/ps3recomp/commit/3a5aef3b7324eef901177f3427d0cf1fda782d3f) | 2026-12-01 | Reduce XRD664 submission overhead and correlate frame latency | 11 | 4 SPU/SPURS/threads |
| 🆕 new | [`4ce120ae`](https://github.com/Ariq139/ps3recomp/commit/4ce120ae73db9e136c5ddbc68fd65a0a9cbabcf3) | 2026-11-30 | Reduce JQ snapshot, SPU MFC lookup and full VP upload overhead | 12 | 4 SPU/SPURS/threads |
| 🆕 new | [`49a8dd8e`](https://github.com/Ariq139/ps3recomp/commit/49a8dd8e926880ca0b377041ecc5daea9f4df366) | 2026-11-30 | Reduce JQ retirement, SPU staging and GCM FIFO preflight costs | 12 | 4 SPU/SPURS/threads |
| 🆕 new | [`86d19afb`](https://github.com/Ariq139/ps3recomp/commit/86d19afbcc196078ad9341b23eacaf031c6de009) | 2026-11-30 | Give XRD664 two JQ service lanes by default | 7 | 2 runtime (unmatched) |
| 🆕 new | [`357e887c`](https://github.com/Ariq139/ps3recomp/commit/357e887c08e004e312f0df471397775457e9bbe8) | 2026-11-30 | P5: default-enable remaining runtime optimization experiments | 3 | 2 runtime (unmatched) |
| 🆕 new | [`8c156e6e`](https://github.com/Ariq139/ps3recomp/commit/8c156e6ec40e208b517031649719f93b9822491a) | 2026-11-30 | RSX: preflight rejected raw runs and coalesce bounded adjacent FIFO p… | 6 | 3 values a title reads |
| 🆕 new | [`cf839795`](https://github.com/Ariq139/ps3recomp/commit/cf8397951e73552fcd05694e92eabc3a66327720) | 2026-11-30 | D3D12: retain exact raw packets at fenced upload-half cursors | 5 | 2 renderer/runtime |
| 🆕 new | [`46a6fdcb`](https://github.com/Ariq139/ps3recomp/commit/46a6fdcb6920bed3fff7b904825667e302aaeaa2) | 2026-11-30 | RSX/SPU: qualify watched texture reuse, cache layouts and index reser… | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`f034c6aa`](https://github.com/Ariq139/ps3recomp/commit/f034c6aa5a71ad31fbc91026ecd6a060c750eee6) | 2026-11-30 | RSX: index sparse dirty fragment constant vectors | 6 | 2 renderer/runtime |
| 🆕 new | [`76566549`](https://github.com/Ariq139/ps3recomp/commit/76566549747ae5109195f458dc38d51e286af969) | 2026-11-30 | SPU: memoize ordinary musttail overlay-first registry resolution | 6 | 4 SPU/SPURS/threads |
| 🆕 new | [`1061e415`](https://github.com/Ariq139/ps3recomp/commit/1061e4152100515d33a71c8f3195aa42e9d1941b) | 2026-11-30 | D3D12: measure texture write-watch reuse in checksum-preserving shado… | 5 | 2 renderer/runtime |
| 🆕 new | [`7c7f4b76`](https://github.com/Ariq139/ps3recomp/commit/7c7f4b76a6525a89b7dd5e1b3b43e836997b6d1a) | 2026-11-30 | D3D12: opt-in bitmap for SRV batch pinned source slots | 5 | 2 renderer/runtime |
| 🆕 new | [`463af2a7`](https://github.com/Ariq139/ps3recomp/commit/463af2a74122770a2cac075da9a8cb936d3c6d34) | 2026-11-30 | SPU: opt-in two-way lifted dispatch cache within original entry budget | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`ae27ebd8`](https://github.com/Ariq139/ps3recomp/commit/ae27ebd88a26a7fff31f5b5471dfaf3fd6de8842) | 2026-11-30 | D3D12: indexed SRV table reuse and occupied-slot reset experiments | 5 | 2 renderer/runtime |
| 🆕 new | [`d5e84b6f`](https://github.com/Ariq139/ps3recomp/commit/d5e84b6fd9103bb2310a0978f59bdf814c37ee4e) | 2026-11-30 | D3D12: retain eight recent exact translated sampler keys | 5 | 2 renderer/runtime |
| 🆕 new | [`9690cb00`](https://github.com/Ariq139/ps3recomp/commit/9690cb00a36830078bbbcf19adac9851d1b97897) | 2026-11-30 | P5: enable previous scene complexity experiments by default | 4 | 2 runtime (unmatched) |
| 🆕 new | [`d783ce72`](https://github.com/Ariq139/ps3recomp/commit/d783ce72114cbf22693001b798d217790c9f1194) | 2026-11-30 | RSX: opt-in bulk vertex program and constant FIFO uploads | 5 | 2 renderer/runtime |
| 🆕 new | [`fa4423f4`](https://github.com/Ariq139/ps3recomp/commit/fa4423f48f82085bf3ce03c294a34f84c1fea888) | 2026-11-30 | D3D12: expose bounded raw upload cache capacity experiments | 5 | 2 renderer/runtime |
| 🆕 new | [`813a8651`](https://github.com/Ariq139/ps3recomp/commit/813a8651bbb9d8c9689689f39017cd09d1a25066) | 2026-11-30 | D3D12: index exact per-submission sampler descriptor tables | 5 | 2 renderer/runtime |
| 🆕 new | [`5512d90d`](https://github.com/Ariq139/ps3recomp/commit/5512d90d9f19270f267959f2ace541014eaa9aff) | 2026-11-30 | D3D12: opt-in indexed texture miss and frozen LRU slot selection | 5 | 2 renderer/runtime |
| 🆕 new | [`f33a82dc`](https://github.com/Ariq139/ps3recomp/commit/f33a82dcf74a37d1fcf27a02094fa28eda16ce69) | 2026-11-30 | D3D12: opt-in prepass resident surface membership filtering | 5 | 2 renderer/runtime |
| 🆕 new | [`1b40e3b0`](https://github.com/Ariq139/ps3recomp/commit/1b40e3b05ebe5c2ae091d2e9098c8f285a9e87cd) | 2026-11-30 | Narrow modulo vertex snapshots and preserve feedback draw boundaries | 8 | 2 renderer/runtime |
| 🆕 new | [`d3792334`](https://github.com/Ariq139/ps3recomp/commit/d3792334562da03c8b7501f23daff345ea6348fc) | 2026-11-30 | Coalesce contiguous indexed FIFO ranges into one guarded raw GPU draw | 10 | 3 values a title reads |
| 🆕 new | [`c1cb0e66`](https://github.com/Ariq139/ps3recomp/commit/c1cb0e66adb333f775d64b768ec4ff0542f38f5f) | 2026-11-30 | Compact fragment metadata and defer constant decoding for code-only c… | 9 | 2 renderer/runtime |
| 🆕 new | [`3959885d`](https://github.com/Ariq139/ps3recomp/commit/3959885d515d7d378a0f49ee08c95eca4d242feb) | 2026-11-30 | Retain colliding raw vertex packets and share vertex bounds across fa… | 8 | 2 renderer/runtime |
| 🆕 new | [`520dea1a`](https://github.com/Ariq139/ps3recomp/commit/520dea1a0d6d560f2520f24daf8d11adce9b693f) | 2026-11-30 | Reuse buffered fragment constants and refresh only changed inline pay… | 9 | 2 renderer/runtime |
| 🆕 new | [`6c8cdac0`](https://github.com/Ariq139/ps3recomp/commit/6c8cdac0408f9a1f79803daa62b37f369a8c4c7d) | 2026-11-30 | Extend GPU vertex fetch to safe primitive restart draws and report fa… | 7 | 2 renderer/runtime |
| 🆕 new | [`82aca7cc`](https://github.com/Ariq139/ps3recomp/commit/82aca7cc47c5476c6c04d98af76205e4ea8dde78) | 2026-11-30 | Enable P5 scene-complexity fast paths and reuse recent D3D12 draw state | 6 | 2 renderer/runtime |
| 🆕 new | [`e94463c6`](https://github.com/Ariq139/ps3recomp/commit/e94463c61f06db51569ec1dd3e82dc78777f1ba5) | 2026-11-30 | Disable pull request workflow runs | 4 | 0 docs/tests/CI |
| 🆕 new | [`750fa9ee`](https://github.com/Ariq139/ps3recomp/commit/750fa9eec5acd16de2bb1cfbc8d0c9f23a4a9a5d) | 2026-11-30 | Retain SPU registry collision victims by default in P5 builds | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`a019dbee`](https://github.com/Ariq139/ps3recomp/commit/a019dbee7d5a851a8b3ae1debcb2c60aeb4e3b6b) | 2026-11-30 | Optimize split RSX constant snapshots and enable for P5 by default | 7 | 2 renderer/runtime |
| 🆕 new | [`0af1e4ec`](https://github.com/Ariq139/ps3recomp/commit/0af1e4eccdca05acd529eee6b0513d98910f5cd3) | 2026-11-30 | D3D12: align copy footprints and upload optional full mip chains | 6 | 2 renderer/runtime |
| 🆕 new | [`6d6f4807`](https://github.com/Ariq139/ps3recomp/commit/6d6f48078f95d6b27244894018b5b6104dbfa8cf) | 2026-11-30 | CI: isolate Win32 codepage helper and disk cache fixture GUIDs | 2 | 3 values a title reads |
| 🆕 new | [`1955f0b6`](https://github.com/Ariq139/ps3recomp/commit/1955f0b687717bd611a4ddffc1365d8f413965d7) | 2026-11-30 | D3D12: pin frame depth targets and experiment with layout-aware attac… | 6 | 2 renderer/runtime |
| 🆕 new | [`89f39295`](https://github.com/Ariq139/ps3recomp/commit/89f392955dc0c0bb3dbfe687a91b1e375e9890d0) | 2026-11-30 | D3D12: opt-in exact texture snapshot validation and reliable cache by… | 6 | 2 renderer/runtime |
| 🆕 new | [`9bd9a3c2`](https://github.com/Ariq139/ps3recomp/commit/9bd9a3c2928b19e48ab56e35e240e4edca6574e0) | 2026-11-29 | Vectorize more texture formats, coalesce mixed DMA runs and simplify … | 10 | 4 SPU/SPURS/threads |
| 🆕 new | [`4e700cea`](https://github.com/Ariq139/ps3recomp/commit/4e700ceac54bc3a9aeb0f635ab9b1f3c804478a0) | 2026-11-29 | Exercise bulk reservation traversal and FP metadata collisions; stren… | 7 | 2 renderer/runtime |
| 🆕 new | [`a3b6c9ed`](https://github.com/Ariq139/ps3recomp/commit/a3b6c9ed99b4d4d8ae3c89ac0c76631c4f30a799) | 2026-11-29 | Add bulk-memory, audio, texture and PPU lookup speed experiments | 11 | 3 values a title reads |
| 🆕 new | [`27d77521`](https://github.com/Ariq139/ps3recomp/commit/27d7752197931c426593fac76edcee53dcc501a5) | 2026-11-29 | Review speed paths: preserve baseline loops and exercise integrated p… | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`31936e00`](https://github.com/Ariq139/ps3recomp/commit/31936e001852ca94768dac6f2d02d7cb20a32b8a) | 2026-11-29 | Optimize CopyPush lifecycle, reservation notification buckets, worker… | 18 | 4 SPU/SPURS/threads |
| 🆕 new | [`5f911daf`](https://github.com/Ariq139/ps3recomp/commit/5f911daf2faaffa182d7050841d41e44a3d80db9) | 2026-11-29 | Add opt-in decoded SPU cache, DMA coalescing, SIMD primitive expansio… | 13 | 4 SPU/SPURS/threads |
| 🆕 new | [`755032c5`](https://github.com/Ariq139/ps3recomp/commit/755032c5df389f5ae52b66738defbcb899065969) | 2026-11-29 | Add guarded SPU dispatch miss caching and holder membership indexing | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`9713b6fd`](https://github.com/Ariq139/ps3recomp/commit/9713b6fd05d173c0782124c22a43fa837e90dc51) | 2026-11-29 | Reduce JQ header allocation and stage initialization; add opt-in SSE2… | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`08dbde91`](https://github.com/Ariq139/ps3recomp/commit/08dbde916f36461b015c84d868d8ac993fcb1aa3) | 2026-11-29 | Add opt-in SPURS queue heads and immutable image fingerprint reuse | 13 | 4 SPU/SPURS/threads |
| 🆕 new | [`2a5c6dc9`](https://github.com/Ariq139/ps3recomp/commit/2a5c6dc92500206f782272df8731bf1fac5587c6) | 2026-11-27 | Use XRD664 for prototype display name | 1 | 0 docs/tests/CI |
| 🆕 new | [`773c6d3e`](https://github.com/Ariq139/ps3recomp/commit/773c6d3ef129cb1a4bb0d4296db770b67929a5bd) | 2026-11-27 | Integrate PPU, SPU, RSX, and build updates | 27 | 4 SPU/SPURS/threads |
| 🆕 new | [`2b2102a4`](https://github.com/Ariq139/ps3recomp/commit/2b2102a4374772ae924ac9990ce9dadc973771f1) | 2026-11-26 | test: verify SIMD texture decode dispatch | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`0437af6b`](https://github.com/Ariq139/ps3recomp/commit/0437af6b338c2513c64c84e3e7241c2bdf2a101e) | 2026-11-26 | test: register D3D12 SRV batching fixture | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`bf81b14e`](https://github.com/Ariq139/ps3recomp/commit/bf81b14ed7d9fb05c5e71892ba3f5919d773a0b0) | 2026-11-26 | test: cover full local-store context initialization | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`ea5e477b`](https://github.com/Ariq139/ps3recomp/commit/ea5e477b6f346cba45c3591913a85287e6144a8b) | 2026-11-26 | test: register RSX constant snapshot cache fixture | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`ab159bee`](https://github.com/Ariq139/ps3recomp/commit/ab159bee698ae54b9ada7dc82ee07a42978088a8) | 2026-11-26 | Make reservation bitmap updates atomic | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`54bd1d25`](https://github.com/Ariq139/ps3recomp/commit/54bd1d253896f6cf97a4eab15beaaae08b6376a6) | 2026-11-26 | Fix Windows PGO profile merge instructions | 1 | 0 docs/tests/CI |
| 🆕 new | [`1f8dbe35`](https://github.com/Ariq139/ps3recomp/commit/1f8dbe356d41eabf46baeff933c5600c07decf0d) | 2026-11-26 | Make SPU lookup hash mixing opt-in | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`174b3e3b`](https://github.com/Ariq139/ps3recomp/commit/174b3e3b917e3b18f9ccd0746d8c8f288c715880) | 2026-11-26 | Wire SPU fingerprint cache regression into test sweep | 1 | 0 docs/tests/CI |
| 🆕 new | [`c3a9f56e`](https://github.com/Ariq139/ps3recomp/commit/c3a9f56e0d5da6aff04c32cd9e6a1325f1843fe2) | 2026-11-26 | Avoid Windows Clang builtin collision in lwmutex test | 1 | 0 docs/tests/CI |
| 🆕 new | [`9cb7e42a`](https://github.com/Ariq139/ps3recomp/commit/9cb7e42a85cd5dd930decda930de21640c6fe17b) | 2026-11-26 | Run GCM FIFO history fixture on Windows | 1 | 0 docs/tests/CI |
| 🆕 new | [`fd9f756f`](https://github.com/Ariq139/ps3recomp/commit/fd9f756f870606ed19d1850948b906efe8dae580) | 2026-11-26 | Run SPU workload registry fixture on Windows | 2 | 0 docs/tests/CI |
| 🆕 new | [`ab7340f5`](https://github.com/Ariq139/ps3recomp/commit/ab7340f5a9ab8bdd63c5c543942a7b42ad212ee2) | 2026-11-26 | Test SPU job-prefix initialization equivalence | 2 | 0 docs/tests/CI |
| 🆕 new | [`eb29b9a8`](https://github.com/Ariq139/ps3recomp/commit/eb29b9a8f94f496364df793eb2ec8ae6ca3cb97c) | 2026-11-26 | Restore filesystem fixture link stubs | 3 | 0 docs/tests/CI |
| 🆕 new | [`381ac9a1`](https://github.com/Ariq139/ps3recomp/commit/381ac9a1faf55edd24b59055b375d0992475734d) | 2026-11-26 | Fix EOF diagnostic limit reference | 1 | 2 renderer/runtime |
| 🆕 new | [`d843f667`](https://github.com/Ariq139/ps3recomp/commit/d843f6676f5dca123a4668013926f134664fc8d6) | 2026-11-25 | Avoid optional bucket calculations in linear-cache baseline | 1 | 2 renderer/runtime |
| 🆕 new | [`70b6eaf5`](https://github.com/Ariq139/ps3recomp/commit/70b6eaf5605f315a91cd664455bedbbe2886af4a) | 2026-11-25 | Clarify private and shared job snapshot lifetime | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`fdcee69d`](https://github.com/Ariq139/ps3recomp/commit/fdcee69d73ff5963705f1a991aafa2adbd4f9116) | 2026-11-25 | Skip optional shader bucket computation in baseline mode | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`f3a45660`](https://github.com/Ariq139/ps3recomp/commit/f3a4566073b92f6e5d135cbe0daeaca1cf386fc5) | 2026-11-25 | Isolate verified capture cache identity per outliner invocation | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`b0208bd1`](https://github.com/Ariq139/ps3recomp/commit/b0208bd1a92d7dee893913a95b1a5bcf70b8f8f2) | 2026-11-25 | P5: key verified build outputs by capture provenance and test negativ… | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`5758b692`](https://github.com/Ariq139/ps3recomp/commit/5758b69235f713bf1f72d27071ee82ada9daed01) | 2026-11-25 | RSX: add tested standalone SIMD differential fixture and scalar build… | 2 | 2 renderer/runtime |
| 🆕 new | [`84270c90`](https://github.com/Ariq139/ps3recomp/commit/84270c9021a5f91a76550ddebe63accfe9bc2585) | 2026-11-25 | SPURS: enforce read-only image references and preserve disabled-mode … | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`2f5ab00f`](https://github.com/Ariq139/ps3recomp/commit/2f5ab00f11b5cd51f6a26e8dedd19faf04949fba) | 2026-11-25 | SPU: move gated observational DMA probes out of hot transfer bodies | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`c5710285`](https://github.com/Ariq139/ps3recomp/commit/c57102857b29c21d55ce4a0a5d07ab8dbdb9d234) | 2026-11-25 | D3D12: gate last-key fast path and clear it on eviction | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`4f5e34d4`](https://github.com/Ariq139/ps3recomp/commit/4f5e34d47c473228df7cfffa2ffb877bed7ab25b) | 2026-11-25 | RSX live draw: index resident caches and reuse exact pixel constant s… | 1 | 2 renderer/runtime |
| 🆕 new | [`3e2d09db`](https://github.com/Ariq139/ps3recomp/commit/3e2d09db26086feb3f5da7cd44d0a3db14e98eeb) | 2026-11-25 | P5 release: require real capture replay for native SPU loop promotion | 4 | 1 other platforms, tools or lifter |
| 🆕 new | [`bbf3c436`](https://github.com/Ariq139/ps3recomp/commit/bbf3c436cb66ccc027d2c5c2f7dffb1f4f3dca52) | 2026-11-25 | D3D12: index vertex shaders and resident texture fallback hits | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`05c8babd`](https://github.com/Ariq139/ps3recomp/commit/05c8babd83ac74333a7dfacc9a5f08f364fa3c96) | 2026-11-25 | RSX: exact SSE2 packed-color and Morton 2x2 texture decode | 3 | 2 renderer/runtime |
| 🆕 new | [`61f33cee`](https://github.com/Ariq139/ps3recomp/commit/61f33ceebd4734579c4b21d6ab9f74ade7777aa1) | 2026-11-25 | SPURS: opt in to sharing exact active immutable job images | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`7f77fae1`](https://github.com/Ariq139/ps3recomp/commit/7f77fae10f69e183c4f681b731f9135ee2382558) | 2026-11-25 | D3D12: reuse sampler tables before retranslating identical guest state | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`38b1f3ea`](https://github.com/Ariq139/ps3recomp/commit/38b1f3ea604eb374399b104a75b72d974192de12) | 2026-11-25 | SPU: consolidate ordinary DMA diagnostic gates | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`27f1e832`](https://github.com/Ariq139/ps3recomp/commit/27f1e83255cefcd5f101ce5b2b619b5027704273) | 2026-11-25 | D3D12: bypass pipeline hashing for consecutive exact keys | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`2121f28d`](https://github.com/Ariq139/ps3recomp/commit/2121f28d8e0057f867642ade643eb00303129071) | 2026-11-25 | D3D12: batch SRV descriptor copies and reuse identical consecutive ta… | 3 | 2 renderer/runtime |
| 🆕 new | [`d0c9555a`](https://github.com/Ariq139/ps3recomp/commit/d0c9555a17a74d1177158e13aa1feb0a1ddddb26) | 2026-11-25 | SPU: cover bounded poll interval policy and raw/event fallbacks | 1 | 0 docs/tests/CI |
| 🆕 new | [`7f5d71c8`](https://github.com/Ariq139/ps3recomp/commit/7f5d71c87dbc460c963b5fd7f1cdd9f7db09da71) | 2026-11-25 | SPURS: test recycled snapshot isolation, class capacity and shutdown … | 1 | 0 docs/tests/CI |
| 🆕 new | [`2509d05a`](https://github.com/Ariq139/ps3recomp/commit/2509d05a14bb44607088c7c5d93eba21d741f23e) | 2026-11-25 | RSX: gate split snapshots for A/B and fix bank extent at compile time | 3 | 2 renderer/runtime |
| 🆕 new | [`d8861996`](https://github.com/Ariq139/ps3recomp/commit/d8861996a771f3989f37cbe64fe641f913d71bcb) | 2026-11-25 | D3D12: keep disabled baseline clean and invalidate optional CBV indep… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`ab66086a`](https://github.com/Ariq139/ps3recomp/commit/ab66086aa623f8c0ca24f8b93488513ddd2217dc) | 2026-11-25 | SPU: preserve original LS copy-in timing for private job wrappers | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`c41c8975`](https://github.com/Ariq139/ps3recomp/commit/c41c8975dd629c2ea2c4ba7abd660db287cf6c1f) | 2026-11-25 | SPURS: suppress notification broadcasts for empty wait domains | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`d8730f86`](https://github.com/Ariq139/ps3recomp/commit/d8730f861633d2f5cfd67dbd226f3d6d89aa3640) | 2026-11-25 | RSX: avoid duplicate metadata scans and test instruction/layout inval… | 2 | 2 renderer/runtime |
| 🆕 new | [`212df564`](https://github.com/Ariq139/ps3recomp/commit/212df5640fa7727292ecc0e54b78bf9b18b13052) | 2026-11-25 | SPU: instrument channel waits and opt in to bounded mailbox polling i… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`c0debe39`](https://github.com/Ariq139/ps3recomp/commit/c0debe39d628d512f84f3d48204685dd8941eccd) | 2026-11-25 | SPU: avoid zeroing full private local-store snapshots before copying | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`465f2c03`](https://github.com/Ariq139/ps3recomp/commit/465f2c038b361d7b9f936b0203ab19af84e11e42) | 2026-11-25 | RSX: compare vertex constant bank and draw tail without assembling re… | 3 | 2 renderer/runtime |
| 🆕 new | [`68bc62f9`](https://github.com/Ariq139/ps3recomp/commit/68bc62f91a2dfe54dc4a9d52b901ab35a1a4b8d4) | 2026-11-25 | SPU: recycle detached MFC allocations and remove duplicate job cleanup | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`13e08610`](https://github.com/Ariq139/ps3recomp/commit/13e08610556f345c6bee812fe22d94f2fcb881ed) | 2026-11-25 | SPURS: opt in to bounded job snapshot allocation recycling | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`50afd1bc`](https://github.com/Ariq139/ps3recomp/commit/50afd1bc6b9c19790f379846cdd487bee1b553eb) | 2026-11-25 | RSX: reuse exact fragment instruction metadata when only constants ch… | 3 | 2 renderer/runtime |
| 🆕 new | [`4cb20391`](https://github.com/Ariq139/ps3recomp/commit/4cb203918e2d8a19e00d857b9d2c8ceb2146cfda) | 2026-11-25 | SPURS: separate worker, producer and completion notifications | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`24bff6ca`](https://github.com/Ariq139/ps3recomp/commit/24bff6cac08401362bbcf36c0af1bd825c0d68b9) | 2026-11-25 | D3D12: opt in to command-list-local redundant state binding elimination | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`5d7db2d4`](https://github.com/Ariq139/ps3recomp/commit/5d7db2d43b918e06f3644f070daed67319b89e48) | 2026-11-25 | SPU: scan reservation bitmap ranges by atomic byte | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`35e0b6c4`](https://github.com/Ariq139/ps3recomp/commit/35e0b6c4a9f8cc0ae91fd262d8da55d943e1494a) | 2026-11-25 | Consume failed generated store-conditionals and bound OPD diagnostics | 2 | 2 renderer/runtime |
| 🆕 new | [`fb6fc78d`](https://github.com/Ariq139/ps3recomp/commit/fb6fc78d62311dd22940d56a678577418df48651) | 2026-11-25 | Keep destructor ownership while accelerating POSIX fingerprint cache … | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`20d23665`](https://github.com/Ariq139/ps3recomp/commit/20d236658a8abaac2b2ce67b9ef30e0025f95ae6) | 2026-11-25 | SPURS: keyed task claims, terminal failure and restored scheduler fix… | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`40d41253`](https://github.com/Ariq139/ps3recomp/commit/40d412534e3de017a2029e120a2889d6b81c4aeb) | 2026-11-25 | Restore writable protection on reused former guard pages | 2 | 3 values a title reads |
| 🆕 new | [`941215fa`](https://github.com/Ariq139/ps3recomp/commit/941215fa3424041226f378a399c1ade528dcf3bf) | 2026-11-25 | PPU: prepare stacks before publication and retire reservation context… | 7 | 3 values a title reads |
| 🆕 new | [`0ba77d4f`](https://github.com/Ariq139/ps3recomp/commit/0ba77d4f8fc8d2f6265a8cea305ccee803e7b1bc) | 2026-11-25 | LV2: remove shared pin lock and validate owner/target publication | 8 | 4 SPU/SPURS/threads |
| 🆕 new | [`bcc58f11`](https://github.com/Ariq139/ps3recomp/commit/bcc58f11b1a4b1d3286d3713d0777b4f8e8abd4b) | 2026-11-25 | Avoid C compound literal in shared C/C++ stack allocator | 1 | 3 values a title reads |
| 🆕 new | [`236e732d`](https://github.com/Ariq139/ps3recomp/commit/236e732dcec862c11fe4f9c429eabd26a57a9407) | 2026-11-25 | Make Windows worker header self-contained and clean fixture indentation | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`7f8ee01f`](https://github.com/Ariq139/ps3recomp/commit/7f8ee01fca4bd6a5a048b24695eb0f1f1e335bf6) | 2026-11-25 | Harden mutex table initialization and retain spurious/targeted wake f… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`39f456c0`](https://github.com/Ariq139/ps3recomp/commit/39f456c0a90c5723aa9dd608f6b7609b0474b7bd) | 2026-11-25 | Release general SPU fingerprint cache snapshots on host thread exit | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`8dff678a`](https://github.com/Ariq139/ps3recomp/commit/8dff678aeda9f464d6d2f964d6af7accc92377e6) | 2026-11-25 | Unify guest callback execution and isolate callback context lifetimes | 3 | 2 renderer/runtime |
| 🆕 new | [`61d1147b`](https://github.com/Ariq139/ps3recomp/commit/61d1147b55966c48cd89267b901d0bef120b8b31) | 2026-11-25 | SPU: add opt-in Win32 async task worker reuse | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`c87b4813`](https://github.com/Ariq139/ps3recomp/commit/c87b48134f65b5e5ffd25fe4ce46974876fea1e0) | 2026-11-25 | SPURS: distinguish reserved, running and failed async task submissions | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`b6bbd97a`](https://github.com/Ariq139/ps3recomp/commit/b6bbd97a4d803873546c90fd5b68382360fb511c) | 2026-11-25 | PPU: exclusive thread reaping and recycle guest stack/TLS extents | 8 | 3 values a title reads |
| 🆕 new | [`362acd97`](https://github.com/Ariq139/ps3recomp/commit/362acd978691b4b904571635beea7f0479453721) | 2026-11-25 | Cover FIFO and guest-priority condition signal selection | 1 | 0 docs/tests/CI |
| 🆕 new | [`d298d711`](https://github.com/Ariq139/ps3recomp/commit/d298d7116e7e1c8b7ff9b935810032f3ec66e062) | 2026-11-25 | Harden AIO shutdown admission and initialize regression fixture | 4 | 2 renderer/runtime |
| 🆕 new | [`bcaa9e05`](https://github.com/Ariq139/ps3recomp/commit/bcaa9e055835e0a0859759e19877ccbd4f0764b0) | 2026-11-25 | FS AIO: opt-in staged FIFO on a registered guest PPU service thread | 8 | 3 values a title reads |
| 🆕 new | [`5d09dbfa`](https://github.com/Ariq139/ps3recomp/commit/5d09dbfaf70c746c885a61543bbacb86ce3e0ceb) | 2026-11-25 | LWCOND: exact HLE-only wait mode and pin mutex operation lifetimes | 7 | 3 values a title reads |
| 🆕 new | [`f6dc8ca6`](https://github.com/Ariq139/ps3recomp/commit/f6dc8ca646c8a3231b803cfffb1aca9611d204a5) | 2026-11-25 | D3D12: preserve far-plane border depth for shadow samplers | 4 | 2 renderer/runtime |
| 🆕 new | [`1d832515`](https://github.com/Ariq139/ps3recomp/commit/1d8325152398f88d6ada5cac5babbc281033a411) | 2026-11-25 | Document configure-only profile-runtime compatibility probe | 1 | 0 docs/tests/CI |
| 🆕 new | [`a30c6575`](https://github.com/Ariq139/ps3recomp/commit/a30c6575cf4d862e3306a74f699e7a8123dcc0f8) | 2026-11-25 | Exercise real experimental mutex-generation lifecycle with a retained… | 1 | 0 docs/tests/CI |
| 🆕 new | [`7421089f`](https://github.com/Ariq139/ps3recomp/commit/7421089f8aa1268f0a358c5cc4927588efbff7d3) | 2026-11-25 | Prevent experimental condition identifier wraparound | 1 | 2 renderer/runtime |
| 🆕 new | [`f1f87c7a`](https://github.com/Ariq139/ps3recomp/commit/f1f87c7a561ce6d6559991a3fed4b68950144124) | 2026-11-25 | Add differential stereo mixer fixture covering tails, gains and excep… | 1 | 0 docs/tests/CI |
| 🆕 new | [`ea1f9ffb`](https://github.com/Ariq139/ps3recomp/commit/ea1f9ffbc74dc827c0194d2887f2afeaaeda7011) | 2026-11-25 | Check discarded snapshot accounting in the original full-queue path | 1 | 0 docs/tests/CI |
| 🆕 new | [`6e7507cd`](https://github.com/Ariq139/ps3recomp/commit/6e7507cd0c8e3763ca5cfa79616a1496f0b58de8) | 2026-11-25 | Withdraw behavior-changing early rejection; measure wasted preparatio… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`9fd66ee7`](https://github.com/Ariq139/ps3recomp/commit/9fd66ee79d9903492ccef6050bbc09015e32a98c) | 2026-11-25 | Expose the optional stereo SSE2 mixer to the runtime build | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`bd85ec03`](https://github.com/Ariq139/ps3recomp/commit/bd85ec0352a2835c90d3c8fb46f90c35cda0aae5) | 2026-11-25 | Require explicit native mixer opt-in; retain original scalar behavior | 1 | 3 values a title reads |
| 🆕 new | [`7ec7c5c8`](https://github.com/Ariq139/ps3recomp/commit/7ec7c5c84b364058d9f62a2c49b6f135b60a2d81) | 2026-11-25 | Exercise the explicitly enabled VMX path and forced scalar reference | 1 | 0 docs/tests/CI |
| 🆕 new | [`21a0b688`](https://github.com/Ariq139/ps3recomp/commit/21a0b688b6a3175d319fbc3d85c5ebfe5095723f) | 2026-11-25 | Expose the VMX opt-in to runtime consumers and generated PPU targets | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`218ac700`](https://github.com/Ariq139/ps3recomp/commit/218ac700cefddd0657c5053c1dfc1a650f58a809) | 2026-11-25 | Keep original VMX path by default; opt in to native SSE2 | 1 | 2 renderer/runtime |
| 🆕 new | [`c7b2ed4e`](https://github.com/Ariq139/ps3recomp/commit/c7b2ed4e34f8bc8608851019776d207c85018d64) | 2026-11-25 | Validate matching Clang versions and link-probe target profiling runt… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`5ab6eb45`](https://github.com/Ariq139/ps3recomp/commit/5ab6eb45412be4083a5f469a3aa2163f8af9e379) | 2026-11-25 | Register Windows SRW-specific contention fixture independently of pro… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`2231ab46`](https://github.com/Ariq139/ps3recomp/commit/2231ab466126a05ce78f21c756a9d03620443a9f) | 2026-11-25 | Add actual Windows SRW coherency ownership/publication fixture | 1 | 0 docs/tests/CI |
| 🆕 new | [`d2821b88`](https://github.com/Ariq139/ps3recomp/commit/d2821b8803da340facbf37a917e7b94ad7f07584) | 2026-11-25 | Assert dense pending lifecycle invariants in debug builds | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`b856924b`](https://github.com/Ariq139/ps3recomp/commit/b856924bc3fb8713b1a2930330576014e933d150) | 2026-11-25 | Track logical HLE mutex generations and withdraw incomplete strict co… | 1 | 2 renderer/runtime |
| 🆕 new | [`b2acc600`](https://github.com/Ariq139/ps3recomp/commit/b2acc6001500c0abba3536aee0a06854aafb3370) | 2026-11-25 | Publish stable lwmutex slot addresses with release/acquire ordering | 1 | 2 renderer/runtime |
| 🆕 new | [`0190ac01`](https://github.com/Ariq139/ps3recomp/commit/0190ac01a131ca865a530fa3b88165eb65da836f) | 2026-11-25 | Add provenance, barrier and worker serialization regression fixture | 1 | 0 docs/tests/CI |
| 🆕 new | [`4549b047`](https://github.com/Ariq139/ps3recomp/commit/4549b047bad8940d0fad4bd3ff3be08a64287e0d) | 2026-11-25 | Attach SPU provenance to the actual emitted instruction | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`b032cb4e`](https://github.com/Ariq139/ps3recomp/commit/b032cb4e876848e52085c9c270e9458d5aefdfea) | 2026-11-25 | Attach PPU provenance to the actual emitted instruction | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`fc260233`](https://github.com/Ariq139/ps3recomp/commit/fc260233f81ba14170a4e2bda9aad3a476957d2f) | 2026-11-25 | Track per-occurrence decoded instruction provenance across conservati… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`3559b532`](https://github.com/Ariq139/ps3recomp/commit/3559b532df0d712f84f2d30cc2bd2908bc7a9e90) | 2026-11-25 | Make forced-scalar and non-SSE builds execute the original mixer loop | 1 | 3 values a title reads |
| 🆕 new | [`574b88fc`](https://github.com/Ariq139/ps3recomp/commit/574b88fcc0b962853b449a48ae3537c9867b2a72) | 2026-11-25 | Snapshot read diagnostic configuration once; preserve EOF injection a… | 1 | 2 renderer/runtime |
| 🆕 new | [`2924821d`](https://github.com/Ariq139/ps3recomp/commit/2924821da815689f12f70b3aaefb897af7e90fdb) | 2026-11-25 | Preserve positional LiftedFunction field order for SPU generator callers | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`a5ad613f`](https://github.com/Ariq139/ps3recomp/commit/a5ad613ff9db16b4d2410720a70022374f7e712c) | 2026-11-25 | Propagate profiling runtime link requirements to every SDK runtime co… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`c8852e0e`](https://github.com/Ariq139/ps3recomp/commit/c8852e0ed87020fb09102b8964573d803cfb9539) | 2026-11-25 | Separate AIO transfer and completion; remove unsafe host-thread callb… | 1 | 2 renderer/runtime |
| 🆕 new | [`4d473c50`](https://github.com/Ariq139/ps3recomp/commit/4d473c505354522f55e3d2b5191519569506e324) | 2026-11-25 | Document clang-cl profile runtime and training workflow | 1 | 0 docs/tests/CI |
| 🆕 new | [`2b799889`](https://github.com/Ariq139/ps3recomp/commit/2b79988929e23d8cc17a836c6b07380041f6b084) | 2026-11-25 | Support LLVM PGO with the recommended clang-cl toolchain | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`7040cfb6`](https://github.com/Ariq139/ps3recomp/commit/7040cfb6f385af275e097f47e056800b72ce80fd) | 2026-11-25 | Require SPU instruction eligibility in the emitter | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`ad27704d`](https://github.com/Ariq139/ps3recomp/commit/ad27704d0033b3cd4d6c67359e7d9457f616a620) | 2026-11-25 | Preserve PPU promotion eligibility across parallel lowering | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`05ec711e`](https://github.com/Ariq139/ps3recomp/commit/05ec711e816f2b2e6be8486f367467d012f8fe61) | 2026-11-25 | Require decoded instruction effects before register promotion | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`baa19ef8`](https://github.com/Ariq139/ps3recomp/commit/baa19ef89b10a5fdd273e5e779913b7d88866399) | 2026-11-25 | Keep legacy lwcond handlers intact and guard experimental paired-mute… | 1 | 2 renderer/runtime |
| 🆕 new | [`e3b3da0d`](https://github.com/Ariq139/ps3recomp/commit/e3b3da0d5e93b4cef5cb99cdcf4b071f8d3e41af) | 2026-11-25 | Use shared SPU job-prefix initializer | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`1a1daf72`](https://github.com/Ariq139/ps3recomp/commit/1a1daf7200a57172d2deca9a426e025da4eccaa3) | 2026-11-25 | Centralize full and partial SPU context initialization defaults | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`22cce5fb`](https://github.com/Ariq139/ps3recomp/commit/22cce5fb014c22394b4c16611822b783ee8f71d5) | 2026-11-25 | Add opt-in bounded asynchronous cellFs worker and fd lifetime checks | 1 | 2 renderer/runtime |
| 🆕 new | [`3c724519`](https://github.com/Ariq139/ps3recomp/commit/3c724519ce78b471cce21f636eaf648b7eb28d74) | 2026-11-25 | Document supported P5 profile-generation and profile-use workflows | 1 | 0 docs/tests/CI |
| 🆕 new | [`111aec26`](https://github.com/Ariq139/ps3recomp/commit/111aec2651a6ddda129b5adc08f31e1df3af7d05) | 2026-11-25 | Add opt-in P5 Release IPO and two-stage PGO settings | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`0c4be5f4`](https://github.com/Ariq139/ps3recomp/commit/0c4be5f41660e3bd265f73575895b73d4e544321) | 2026-11-25 | Reject already-full nonblocking job queues before binary snapshot all… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`15abf6c7`](https://github.com/Ariq139/ps3recomp/commit/15abf6c73491fb3ef09671eed46a62f8db76ea71) | 2026-11-25 | Expose Windows coherency parking-lock build option | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`3557926a`](https://github.com/Ariq139/ps3recomp/commit/3557926a68744d9bd674d4bca6921ff434169427) | 2026-11-25 | SPU dispatch: mix full address and image keys for lookup caches | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`5a21b7c2`](https://github.com/Ariq139/ps3recomp/commit/5a21b7c294fc47a3b7d9331e2bc6b840f71bebae) | 2026-11-25 | SPU coherency: offer a parking Windows lock without changing exclusion | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`019e62fe`](https://github.com/Ariq139/ps3recomp/commit/019e62fede30a91e1201b5a452934b175962f8f2) | 2026-11-25 | Add opt-in notification-driven lightweight condition wait path | 1 | 2 renderer/runtime |
| 🆕 new | [`15bdd1b9`](https://github.com/Ariq139/ps3recomp/commit/15bdd1b93223fcdb225c2959cbf47e86cc1f0a61) | 2026-11-25 | Resolve register pass after adding tools directory to import path | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`363d1ef8`](https://github.com/Ariq139/ps3recomp/commit/363d1ef80ebdf2e22da3669f8187c73ec86ba4df) | 2026-11-25 | Resolve register pass after adding tools directory to import path | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`763b4b69`](https://github.com/Ariq139/ps3recomp/commit/763b4b6982ce59cdbeae6d951f32adb406f61d26) | 2026-11-25 | Opt in to SPU straight-line register regions at emission | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`23e5dc86`](https://github.com/Ariq139/ps3recomp/commit/23e5dc86ae06eb1c88efa7dec5b9fa69687aaf61) | 2026-11-25 | Opt in to PPU straight-line register regions at emission | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`a0952425`](https://github.com/Ariq139/ps3recomp/commit/a0952425ce6b2ebc9fbab36bd1934a3d162959d7) | 2026-11-25 | Add conservative local-register region promotion pass | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`4191eee5`](https://github.com/Ariq139/ps3recomp/commit/4191eee5d5df3044991c9cb6bd109eed1e446b49) | 2026-11-25 | Skip zeroing SPURS local-store bytes immediately overwritten by the b… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`9cf120bc`](https://github.com/Ariq139/ps3recomp/commit/9cf120bcb74613c890fd567ba74802b8ded85458) | 2026-11-25 | Track oldest outstanding SPURS submission separately for each tag | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`3a4ee242`](https://github.com/Ariq139/ps3recomp/commit/3a4ee24283faa72cd74b6c6c7e593f3376ccf5c4) | 2026-11-25 | Mix constant-gain stereo PCM using packed SSE2 operations | 1 | 3 values a title reads |
| 🆕 new | [`8d5e06b7`](https://github.com/Ariq139/ps3recomp/commit/8d5e06b799f4d64a67f701eb8721197a11f30805) | 2026-11-25 | Avoid diagnostic file-position queries and allow disabling read summa… | 1 | 2 renderer/runtime |
| 🆕 new | [`729fd718`](https://github.com/Ariq139/ps3recomp/commit/729fd71831270497100d4ecd4dc39d4ad9753425) | 2026-11-25 | Cover relocated recent-image hits and changed snapshots | 1 | 0 docs/tests/CI |
| 🆕 new | [`7bc886b7`](https://github.com/Ariq139/ps3recomp/commit/7bc886b75b1dea4298382b3fa5b6e7897f41f76c) | 2026-11-25 | Fast-path recent SPU image fingerprints with full-byte validation | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`e9f60488`](https://github.com/Ariq139/ps3recomp/commit/e9f60488ce830d5c73ff067436e1cd50debc04ae) | 2026-11-25 | Compare fused and original emitted integer branch execution | 1 | 0 docs/tests/CI |
| 🆕 new | [`abccae33`](https://github.com/Ariq139/ps3recomp/commit/abccae3366ed957777521b89908683cc1740a882) | 2026-11-25 | Fuse current integer CR branch predicates without eliminating guest s… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`85185107`](https://github.com/Ariq139/ps3recomp/commit/85185107ccf8c82efa59cb3b711e0bb2153aab46) | 2026-11-25 | Test actual lwmutex slot lookup against stable-address fixture | 1 | 0 docs/tests/CI |
| 🆕 new | [`6ef796a0`](https://github.com/Ariq139/ps3recomp/commit/6ef796a00364c461b95ff6f45d629da281be6d1d) | 2026-11-25 | Differentially check SPURS runnable predicates against the original scan | 1 | 0 docs/tests/CI |
| 🆕 new | [`db0ad744`](https://github.com/Ariq139/ps3recomp/commit/db0ad744eb155578a6f38ad258d12d0d8756c2f3) | 2026-11-25 | Maintain ordered SPURS pending and barrier frontiers | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`bdea98c6`](https://github.com/Ariq139/ps3recomp/commit/bdea98c6cab2e37cef44cee815826ae618b25e99) | 2026-11-25 | Run export registry regression through standard tool tests | 1 | 0 docs/tests/CI |
| 🆕 new | [`06807539`](https://github.com/Ariq139/ps3recomp/commit/06807539c5974f05b155461739f244793a1e6ec5) | 2026-11-25 | Add synthetic PRX export registry regression | 1 | 0 docs/tests/CI |
| 🆕 new | [`4a589868`](https://github.com/Ariq139/ps3recomp/commit/4a58986804880ac4745d4edefcb87b9cbe147121) | 2026-11-25 | Index PRX exports on the HLE dispatch path | 1 | 2 renderer/runtime |
| 🆕 new | [`45445c91`](https://github.com/Ariq139/ps3recomp/commit/45445c91e2c3cfd2a43df1eece5433c3a5abe703) | 2026-11-25 | Test aligned PPU function lookup and replacement after caching | 1 | 0 docs/tests/CI |
| 🆕 new | [`49955fba`](https://github.com/Ariq139/ps3recomp/commit/49955fbaa7bab03b2e7a42628a80c2fd327621b1) | 2026-11-25 | Test packed VMX integer semantics across native and scalar paths | 1 | 0 docs/tests/CI |
| 🆕 new | [`29133abe`](https://github.com/Ariq139/ps3recomp/commit/29133abe58768b152b5be973bcf3a7fe1ac761c6) | 2026-11-25 | Use SSE2 for exact packed VMX comparisons and saturating arithmetic | 1 | 2 renderer/runtime |
| 🆕 new | [`f110bed0`](https://github.com/Ariq139/ps3recomp/commit/f110bed05a0413b824d60f0bd55f947995e71853) | 2026-11-25 | Test FIFO execution with and without diagnostic history | 1 | 0 docs/tests/CI |
| 🆕 new | [`984f89c5`](https://github.com/Ariq139/ps3recomp/commit/984f89c509ee32eba2a85e1df434f7db01706600) | 2026-11-25 | Test FIFO execution with and without diagnostic history | 1 | 0 docs/tests/CI |
| 🆕 new | [`20e24621`](https://github.com/Ariq139/ps3recomp/commit/20e24621dd9eeb2def51d0b4696d4704dbb5db83) | 2026-11-25 | Allow disabling per-word FIFO failure history for clean benchmarks | 1 | 3 values a title reads |
| 🆕 new | [`381d36b9`](https://github.com/Ariq139/ps3recomp/commit/381d36b9f6c157abf7a668f2207bacd11891f719) | 2026-11-25 | Cover workload index collisions, updates and capacity | 1 | 0 docs/tests/CI |
| 🆕 new | [`0a31bb71`](https://github.com/Ariq139/ps3recomp/commit/0a31bb7138de299dbe32c203c8ab75b114f5bdd6) | 2026-11-25 | Index exact SPU workload fingerprints without changing registration o… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`4346ef5a`](https://github.com/Ariq139/ps3recomp/commit/4346ef5a495d2a8ed91eafa61b9eff2ab93ee0db) | 2026-11-25 | Gate PPU consecutive-read diagnostics behind existing options | 1 | 2 renderer/runtime |
| 🆕 new | [`78ac5f6f`](https://github.com/Ariq139/ps3recomp/commit/78ac5f6fccb79c1cdc77b0ebc797b6d7e1275310) | 2026-11-25 | Cover out-of-order pending-job compaction and tag barriers | 1 | 0 docs/tests/CI |
| 🆕 new | [`151502e7`](https://github.com/Ariq139/ps3recomp/commit/151502e79c17bb5d8ab7f24a657d39df54fe637f) | 2026-11-25 | Use dense pending-job storage in SPURS queues | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`53a90644`](https://github.com/Ariq139/ps3recomp/commit/53a90644822ffd1e876110304236c3af5ed52bbf) | 2026-11-24 | Document Persona 5 fork in README | 1 | 0 docs/tests/CI |
| 🆕 new | [`bc33ace2`](https://github.com/Ariq139/ps3recomp/commit/bc33ace27d8f4ea9ddeb06b871ef8f63c5ccf303) | 2026-11-24 | Move quick start to README top | 1 | 0 docs/tests/CI |
| 🆕 new | [`638672d5`](https://github.com/Ariq139/ps3recomp/commit/638672d5ae9ef18bb23a7cce3acc27c87d578bc2) | 2026-11-24 | Track game projects and add per-title branding | 11 | 2 runtime (unmatched) |
| 🆕 new | [`63bd881f`](https://github.com/Ariq139/ps3recomp/commit/63bd881fb3a074db4aaf9c4ca2ebd0c21e1cca65) | 2026-11-24 | h | 14 | 3 values a title reads |
| 🆕 new | [`0af0aefb`](https://github.com/Ariq139/ps3recomp/commit/0af0aefb6fe9db3e84ae17bce2934e1dd8e46e08) | 2026-11-24 | Fix merge integration build errors | 4 | 4 SPU/SPURS/threads |
