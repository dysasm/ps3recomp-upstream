# Upstream inbox

What `sp00nznet/ps3recomp, soyjxck/ps3recomp` have that `dysasm/ps3recomp-ce` (at `c8ca441c`) has neither taken nor triaged. Generated daily by `scripts/inbox.py`; do not edit. Verdicts live in the trunk's `docs/upstream/triage.jsonl`, open work in its `docs/upstream/QUEUE.md`. Triage rules: [AGENTS.md](AGENTS.md).

🆕 new · 🔁 updated since its verdict. Tier: a hint from the files touched (0 docs/tests … 4 SPU/SPURS/threads; the trunk's `.agents/skills/pr-review` has the real tiers).

## sp00nznet/ps3recomp

### Pull requests: 0 to look at

Not listed: 620 in trunk, 142 closed upstream, untriaged, 39 triaged: evaluate, 25 triaged: merged, 20 triaged: covered, 4 triaged: watching, 3 triaged: rejected.

### Releases: 0 to look at

Not listed: 11 in trunk.

### Commits on `master` not in the trunk: 0 to look at

Not listed: none; 0 merge commits.

## soyjxck/ps3recomp

### Pull requests: 0 to look at

Not listed: 7 closed upstream, untriaged, 1 in trunk.

### Releases: 0 to look at

Not listed: none.

### Commits on `master` not in the trunk: 95 to look at

Not listed: none; 17 merge commits.

| | Commit | Date | Title | Files | Tier |
|---|---|---|---|---|---|
| 🆕 new | [`b51f8b43`](https://github.com/soyjxck/ps3recomp/commit/b51f8b43a3ab3be1bba02374cd5b021d766f9382) | 2026-12-05 | ppu_vmx.h: vector forms with SSE4.1 alone, for the x86-64-v2 (NoAVX2)… | 2 | 2 renderer/runtime |
| 🆕 new | [`5d553d69`](https://github.com/soyjxck/ps3recomp/commit/5d553d691b3b06bf1a367d7f048436bf1d782064) | 2026-12-05 | cellAtrac: the LGPL ATRAC3plus decoder is off by default | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`947286a6`](https://github.com/soyjxck/ps3recomp/commit/947286a6b633d3df4f870457c076a28f7a67871d) | 2026-12-04 | macOS tests: built and passing with Xcode 27; the record cap test on … | 5 | 0 docs/tests/CI |
| 🆕 new | [`c2348979`](https://github.com/soyjxck/ps3recomp/commit/c234897920512c5c806196741c62fc61b1903e78) | 2026-12-04 | SPU contexts: a wake makes no wait objects for a context that never w… | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`38c63429`](https://github.com/soyjxck/ps3recomp/commit/38c63429364050b3bde827e685ef4f2fa0893ea4) | 2026-12-04 | SPU regions: a transfer's tag status is read in line | 4 | 4 SPU/SPURS/threads |
| 🆕 new | [`ede6cef8`](https://github.com/soyjxck/ps3recomp/commit/ede6cef801a01974570690c8113cb1b39d37929f) | 2026-12-04 | SPU regions: two ways the C compiler could take the code for somethin… | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`34b7ed64`](https://github.com/soyjxck/ps3recomp/commit/34b7ed64730f11a366951fb2c435e1df5b1421bf) | 2026-12-03 | SPU regions: a register handed back as it came is a result too; an em… | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`930ee7e6`](https://github.com/soyjxck/ps3recomp/commit/930ee7e6e5e14ab3dadd112b59c91bd3c067ff0d) | 2026-12-03 | SPU regions: byte and halfword loads without a detour | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`64bda9a2`](https://github.com/soyjxck/ps3recomp/commit/64bda9a264a5b6a0ff523036139b4f6faf9d7df6) | 2026-12-03 | SPU regions: a cheaper exact path, compares take FLT_MAX | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`3a40c25c`](https://github.com/soyjxck/ps3recomp/commit/3a40c25c157c7d198ed713684ad30e9caa7cba22) | 2026-12-03 | SPU regions: results and jumps through pointers under the calling rules | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`9fae80d2`](https://github.com/soyjxck/ps3recomp/commit/9fae80d2770cd9f09d1aa967f575f2fb68c514d8) | 2026-12-03 | SPU regions: insert masks followed across blocks; the exact forms red… | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`965a19f7`](https://github.com/soyjxck/ps3recomp/commit/965a19f72a2e99f2f704a5c987b42f3dc40ee4b4) | 2026-12-03 | Draw engine: of a texture with open pages, only those are looked at | 5 | 2 renderer/runtime |
| 🆕 new | [`8b4c3b4c`](https://github.com/soyjxck/ps3recomp/commit/8b4c3b4c6d42f98f4ba835eb85b8fd0299b02001) | 2026-12-03 | SPU regions: the processor check asks CPUID itself | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`999624ef`](https://github.com/soyjxck/ps3recomp/commit/999624ef92d940cf78fe5cef39cef2acd892f825) | 2026-12-03 | SPU regions: the lift script's switch takes :abi, processor check | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`0466f1d8`](https://github.com/soyjxck/ps3recomp/commit/0466f1d8624475fc8420b78fb2913d25f551dbdc) | 2026-12-03 | SPU regions: the calling rules (--abi), fewer rounding mode changes; … | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`b041566d`](https://github.com/soyjxck/ps3recomp/commit/b041566d8662ecb81c26ea1bbb47dda5aef45139) | 2026-12-03 | SPU tasks: a task with a thread of its own wakes the pool when it fre… | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`71b86d3f`](https://github.com/soyjxck/ps3recomp/commit/71b86d3f0e59fd89a856f43ef4da04cc8b7841b5) | 2026-12-03 | SPU: whole functions compiled with registers in locals (spu_regions.p… | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`c30b0e6c`](https://github.com/soyjxck/ps3recomp/commit/c30b0e6cf5bae16b733ebd81ca22ca62f379f348) | 2026-12-03 | SPU GETLLAR polls: quick looks first, then the sleep | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`bc82202e`](https://github.com/soyjxck/ps3recomp/commit/bc82202e7c436954fda74487fb48d3a7507731c9) | 2026-12-03 | SPU tasks: one queue, taken by whichever thread is awake | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`e63bd781`](https://github.com/soyjxck/ps3recomp/commit/e63bd781c897eaccd930b69938228d36841351a9) | 2026-12-03 | D3D12: with MSAA, a depth clear reaches the plain target when it is used | 1 | 2 renderer/runtime |
| 🆕 new | [`7052896a`](https://github.com/soyjxck/ps3recomp/commit/7052896a90cf9b302904e507eea81bacd04a3f3f) | 2026-12-03 | D3D12: an MSAA target is resolved when it is read, not at every list'… | 1 | 2 renderer/runtime |
| 🆕 new | [`12254fbd`](https://github.com/soyjxck/ps3recomp/commit/12254fbdc84ae627a532c1321b1f4524cc33c886) | 2026-12-03 | D3D12: RSX_SUBMIT_TRACE, a slow frame's submits on one clock | 1 | 2 renderer/runtime |
| 🆕 new | [`f1500680`](https://github.com/soyjxck/ps3recomp/commit/f15006805f51c03e42c09ef9186990944124768f) | 2026-12-03 | Draw engine: a copy read for its alpha alone is not taken again | 4 | 2 renderer/runtime |
| 🆕 new | [`6e9075c1`](https://github.com/soyjxck/ps3recomp/commit/6e9075c1b0d88f71a684c468eddd2dc2ccf69915) | 2026-12-03 | Lifted SPU code: channel latches, tag status and the call bracket in … | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`21fd32ed`](https://github.com/soyjxck/ps3recomp/commit/21fd32edace9d214b4ea47782f377dee80e4bc07) | 2026-12-03 | Draw engine, Vulkan: own-target snapshots are copied whole on a conso… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`1c239fb3`](https://github.com/soyjxck/ps3recomp/commit/1c239fb3e71979f6b82537c92ae0f0dd3efdddbb) | 2026-12-03 | Consoles' profiler: the signal's frame found by its selectors and fla… | 1 | 2 renderer/runtime |
| 🆕 new | [`3499e5f6`](https://github.com/soyjxck/ps3recomp/commit/3499e5f618c50893ba2b298b8cc8f0ca88e3b432) | 2026-12-03 | SPU GETLLAR polls are woken by the write | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`497ce04c`](https://github.com/soyjxck/ps3recomp/commit/497ce04c0832ddd9cd5399954ba0f9db9cc9f99d) | 2026-12-03 | SPU DMA: a short path for plain transfers | 5 | 4 SPU/SPURS/threads |
| 🆕 new | [`0494cfc3`](https://github.com/soyjxck/ps3recomp/commit/0494cfc3bd42ec6f2ef448137711e9b01c8867bc) | 2026-12-03 | Timeline: a SPURS task's life and the lines SPUs commit | 3 | 4 SPU/SPURS/threads |
| 🆕 new | [`f489cfbc`](https://github.com/soyjxck/ps3recomp/commit/f489cfbc119a7377fdca2ddb6b89a8b0cedcaf8d) | 2026-12-03 | Draw engine, Vulkan: own-target snapshots without copying the target | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`d354650f`](https://github.com/soyjxck/ps3recomp/commit/d354650f7490927db75da6db3195a1d1a3c22c13) | 2026-12-03 | Draw engine, Vulkan: a view is made of the image its surface has when… | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`475c8aef`](https://github.com/soyjxck/ps3recomp/commit/475c8aefae6fb9bc7e65d5fd440f83c2804560da) | 2026-12-03 | Draw engine, Vulkan: a draw's buffers and its pass's targets by funct… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`99ffbca5`](https://github.com/soyjxck/ps3recomp/commit/99ffbca5c4e3dd80d2bc57ce5558edddc2bc3a32) | 2026-12-03 | Draw engine, Vulkan: a copy's source is written before the copy can b… | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`a41e445a`](https://github.com/soyjxck/ps3recomp/commit/a41e445a522287dcd362722eadf699f9718b87c9) | 2026-12-03 | Draw engine, Vulkan: memory the CPU writes is not taken from a block … | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`2659a2f4`](https://github.com/soyjxck/ps3recomp/commit/2659a2f4a499d578f2ae5e87ce12eb5f227d39f4) | 2026-12-03 | Draw engine, Vulkan: the stage back in the PC's memory, the encoder t… | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`0329bb39`](https://github.com/soyjxck/ps3recomp/commit/0329bb3942d803d8e614fe2c73996e898502073e) | 2026-12-03 | Draw engine, Vulkan: the stage in the card's memory too, where it is … | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`e72e588a`](https://github.com/soyjxck/ps3recomp/commit/e72e588a0885407cb1dfb047a54e033c456d883c) | 2026-12-03 | Draw engine, Vulkan: kept vertex buffers in the card's memory | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`bd1d25f9`](https://github.com/soyjxck/ps3recomp/commit/bd1d25f9eaeef7273f6e58493fc8ac7d1dabba44) | 2026-12-03 | D3D12: what staging in the card's memory costs, measured again | 1 | 2 renderer/runtime |
| 🆕 new | [`4b55c26b`](https://github.com/soyjxck/ps3recomp/commit/4b55c26b176b6f15af53475927660cd9de1afc51) | 2026-12-03 | rsx_replay: RSX_REPLAY_AB=1, the walker's packets on and off in one b… | 1 | 2 renderer/runtime |
| 🆕 new | [`f1104bbc`](https://github.com/soyjxck/ps3recomp/commit/f1104bbc10a85ccce124243dd31cb5e31773c19c) | 2026-12-03 | D3D12: a wait for a batch the encoder still has does not give up | 1 | 2 renderer/runtime |
| 🆕 new | [`1ccf313a`](https://github.com/soyjxck/ps3recomp/commit/1ccf313acacd288897d554abf67f15429d3dae26) | 2026-12-03 | GCM: the ring-full wait is woken off Windows too | 1 | 3 values a title reads |
| 🆕 new | [`bc76e8a7`](https://github.com/soyjxck/ps3recomp/commit/bc76e8a79ee823478d90fc0c5322936b90a9b891) | 2026-12-03 | Conditions and event queues wake a thread after letting go of the lock | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`27e9f895`](https://github.com/soyjxck/ps3recomp/commit/27e9f895c634d7e1641fae850b4f5764663e2362) | 2026-12-03 | Imports: the fast call without the full call's frame, the lock words … | 2 | 3 values a title reads |
| 🆕 new | [`812c6af0`](https://github.com/soyjxck/ps3recomp/commit/812c6af0128e3b716e12308c87a617fd6a7953a2) | 2026-12-03 | Job chains: a synchronous walk does not rename the title's thread | 1 | 4 SPU/SPURS/threads |
| 🆕 new | [`9e77a2da`](https://github.com/soyjxck/ps3recomp/commit/9e77a2da07999c130d3449a5616785b89ece88de) | 2026-12-03 | SPU tasks: no copy of the local store, cleared after the task | 2 | 4 SPU/SPURS/threads |
| 🆕 new | [`f62ee780`](https://github.com/soyjxck/ps3recomp/commit/f62ee780074007ffd49b15d4bfdf28a5ffbad448) | 2026-12-03 | Indirect calls find their function in a small table of recent targets | 3 | 2 renderer/runtime |
| 🆕 new | [`581b8a76`](https://github.com/soyjxck/ps3recomp/commit/581b8a7687664ba4fcaef1d983c919eb9503b8a1) | 2026-12-03 | D3D12: what a submit stages stays in the PC's memory | 1 | 2 renderer/runtime |
| 🆕 new | [`e1308a97`](https://github.com/soyjxck/ps3recomp/commit/e1308a97f2c435aef79ed7f8abd71a4b1d9f558e) | 2026-12-03 | Vertex cache: a new scene's meshes are kept at once | 1 | 2 renderer/runtime |
| 🆕 new | [`41bb5468`](https://github.com/soyjxck/ps3recomp/commit/41bb5468350a203bd280440eccd5f0b98c9a7752) | 2026-12-03 | Draw engine: a texture that names no target is not looked for among them | 1 | 2 renderer/runtime |
| 🆕 new | [`25d9fd89`](https://github.com/soyjxck/ps3recomp/commit/25d9fd89e84100357a3ab04bb7daf1a9d37223b0) | 2026-12-03 | Draw engine, Vulkan: the encoder's late copies default off on Windows | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`5d985a5f`](https://github.com/soyjxck/ps3recomp/commit/5d985a5f504d14c0703dc957cf7c1193168394fb) | 2026-12-03 | Draw engine, Vulkan: the encoder writes the large constant blocks to … | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`11db46db`](https://github.com/soyjxck/ps3recomp/commit/11db46db071b9ad298873928b8225dadd2663942) | 2026-12-03 | Draw engine, Vulkan: the encoder's counts read as such, its priority,… | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`422a9c17`](https://github.com/soyjxck/ps3recomp/commit/422a9c171ec56db026b1200182599f974cff425f) | 2026-12-03 | Draw engine, Vulkan: early submits by the encoder, a console's fence … | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`33e34c64`](https://github.com/soyjxck/ps3recomp/commit/33e34c643519984f0d7a64e904699e5c10600084) | 2026-12-03 | D3D12: the encoder thread is given nothing once an upscaler is on | 1 | 2 renderer/runtime |
| 🆕 new | [`250f8b4c`](https://github.com/soyjxck/ps3recomp/commit/250f8b4c8e28e232a41ff0121259c464301c5061) | 2026-12-03 | D3D12: what the card reads every draw is kept in its own memory | 1 | 2 renderer/runtime |
| 🆕 new | [`02d9e009`](https://github.com/soyjxck/ps3recomp/commit/02d9e009a23b968bf55f28ddba0c6c8a83205427) | 2026-12-03 | Tests: programs a title rewrites in place are never taken for the old… | 2 | 0 docs/tests/CI |
| 🆕 new | [`af75e610`](https://github.com/soyjxck/ps3recomp/commit/af75e610b25fc265038641fd9c80d4d4a2875e42) | 2026-12-03 | Vertex fetch: a loop for each usual format and size | 1 | 2 renderer/runtime |
| 🆕 new | [`2be48dbc`](https://github.com/soyjxck/ps3recomp/commit/2be48dbc8e29915d636160e85349ea4aa7cfb42a) | 2026-12-03 | Draw engine: a shorter vertex cache key and entries that start on a c… | 1 | 2 renderer/runtime |
| 🆕 new | [`811c0ae0`](https://github.com/soyjxck/ps3recomp/commit/811c0ae0f4c517106e584d8c656f4a32c8924431) | 2026-12-03 | Draw engine: what a draw found is kept while its registers stay the same | 1 | 2 renderer/runtime |
| 🆕 new | [`85f8c6ac`](https://github.com/soyjxck/ps3recomp/commit/85f8c6ac8911a7dbbc60c9a943d78f64046200b8) | 2026-12-03 | Draw engine, Vulkan: records are encoded on a thread of their own | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`e3935eff`](https://github.com/soyjxck/ps3recomp/commit/e3935eff2b11ead6443764a5818d184c6a504923) | 2026-12-03 | Draw engine: the fragment constants go to the backend without a copy … | 1 | 2 renderer/runtime |
| 🆕 new | [`1a809463`](https://github.com/soyjxck/ps3recomp/commit/1a809463fc5905caf5d2947f9d5dcb3a1b2495ea) | 2026-12-03 | Draw engine: programs seen before are known again by their words | 3 | 2 renderer/runtime |
| 🆕 new | [`4bd36f21`](https://github.com/soyjxck/ps3recomp/commit/4bd36f218dab8c4d129c1f42b3deac99f811d07a) | 2026-12-03 | D3D12: less per draw on the walker | 1 | 2 renderer/runtime |
| 🆕 new | [`d8665b2b`](https://github.com/soyjxck/ps3recomp/commit/d8665b2bf02e2786cca70185eb10ff21945bebdd) | 2026-12-03 | D3D12: RSX_ENCODE_THREAD, command lists encoded and submitted on a th… | 1 | 2 renderer/runtime |
| 🆕 new | [`06dede5f`](https://github.com/soyjxck/ps3recomp/commit/06dede5fa3f90500227994693dccc8f9b5795e5c) | 2026-12-03 | D3D12: draws and snapshot-copy draws share what is bound, tables are … | 1 | 2 renderer/runtime |
| 🆕 new | [`bbfa0680`](https://github.com/soyjxck/ps3recomp/commit/bbfa06800295668766ff08915140e2d87d51406b) | 2026-12-03 | Draw engine, Vulkan: a draw sets only what differs, sets are kept bet… | 2 | 1 other platforms, tools or lifter |
| 🆕 new | [`cc777f5a`](https://github.com/soyjxck/ps3recomp/commit/cc777f5aa20d3686bffdc4071d9e11d9c8bd12bc) | 2026-12-03 | Draw engine: the vertex constants go to the backend without a copy first | 2 | 2 renderer/runtime |
| 🆕 new | [`f9d22b90`](https://github.com/soyjxck/ps3recomp/commit/f9d22b90758d718856ae9529a45fbf2c0d0b2b50) | 2026-12-03 | Draw engine: a small vertex conversion is kept the second time it is … | 1 | 2 renderer/runtime |
| 🆕 new | [`7cbe62d7`](https://github.com/soyjxck/ps3recomp/commit/7cbe62d795db41fa7a59d4ec6329a7bb76c10c8f) | 2026-12-03 | Draw engine: a draw is timed only when a log prints the time | 1 | 2 renderer/runtime |
| 🆕 new | [`72f77c9a`](https://github.com/soyjxck/ps3recomp/commit/72f77c9a07b706c521d7bea09b6a745dbef65625) | 2026-12-03 | Tests: test_rsx_upload_runs in the build | 1 | 1 other platforms, tools or lifter |
| 🆕 new | [`95ffb7d3`](https://github.com/soyjxck/ps3recomp/commit/95ffb7d3754196e59b39309e659e420eb7472ad9) | 2026-12-03 | Tests: whole packets and upload runs against the word by word way | 2 | 0 docs/tests/CI |
| 🆕 new | [`439377e5`](https://github.com/soyjxck/ps3recomp/commit/439377e5fcdf134fe8eb5146281328a97cc7b739) | 2026-12-03 | Draw engine: a plain register's store first; the walker's packets as … | 2 | 3 values a title reads |
| 🆕 new | [`90728a97`](https://github.com/soyjxck/ps3recomp/commit/90728a97509eeab5ba125a46798bb91228011f35) | 2026-12-03 | FIFO walker: plain registers stored without leaving the walker | 4 | 3 values a title reads |
| 🆕 new | [`eef1f608`](https://github.com/soyjxck/ps3recomp/commit/eef1f60807fcf3a999361d43ccca2f44d1e31300) | 2026-12-03 | Draw engine: builds without background pipeline builds again | 1 | 2 renderer/runtime |
| 🆕 new | [`5884291a`](https://github.com/soyjxck/ps3recomp/commit/5884291ac38c4581eb42df5f254fd1fee376ee22) | 2026-12-03 | rsx_replay: RSX_REPLAY_PROF_LINES, a function's own samples by source… | 1 | 2 renderer/runtime |
| 🆕 new | [`27075de6`](https://github.com/soyjxck/ps3recomp/commit/27075de63fcdb69c448274fda84099d6379c09e9) | 2026-12-03 | Draw engine, Vulkan: RSX_VK_STATS counts the driver calls of a frame | 3 | 1 other platforms, tools or lifter |
| 🆕 new | [`fd235b45`](https://github.com/soyjxck/ps3recomp/commit/fd235b45925c33bd54c8ac69879d7ff816f5ea92) | 2026-12-03 | FIFO walker: plain packets handed to the draw engine whole | 1 | 3 values a title reads |
| 🆕 new | [`52565105`](https://github.com/soyjxck/ps3recomp/commit/5256510531a376c89be2b58828b90e9fe7164426) | 2026-12-03 | Draw engine: a packet's words taken in one call | 3 | 2 renderer/runtime |
| 🆕 new | [`27f172ad`](https://github.com/soyjxck/ps3recomp/commit/27f172adee5d9c3bc9913361de924434e6ad3634) | 2026-12-03 | RSX dispatcher: an upload run's words stored at once, its generation … | 2 | 2 renderer/runtime |
| 🆕 new | [`232e2230`](https://github.com/soyjxck/ps3recomp/commit/232e2230347a72d37089754a1cfb452f68727c0a) | 2026-12-03 | rsx_replay: --fifo, the capture through the real FIFO walker | 1 | 2 renderer/runtime |
| 🆕 new | [`5919c5b7`](https://github.com/soyjxck/ps3recomp/commit/5919c5b735477cd13c7dfb2728c3271d422198ab) | 2026-12-03 | Consoles: a pending tail call lives in the guest context, not in a th… | 7 | 4 SPU/SPURS/threads |
| 🆕 new | [`7681a9b3`](https://github.com/soyjxck/ps3recomp/commit/7681a9b3a893e91d90122455427596249577f54f) | 2026-12-03 | Consoles: a sampling profiler, the heap's budget, listed programs kep… | 6 | 2 renderer/runtime |
| 🆕 new | [`caafba28`](https://github.com/soyjxck/ps3recomp/commit/caafba2851743bd8f690de1bb48af05c1025bc19) | 2026-12-03 | Draw engine, Vulkan: background pipeline builds on consoles, side by … | 3 | 2 renderer/runtime |
| 🆕 new | [`d40d501d`](https://github.com/soyjxck/ps3recomp/commit/d40d501d41980c08ee54d487189128672049c243) | 2026-12-02 | docs/PS5.md: a title as one file | 1 | 0 docs/tests/CI |
| 🆕 new | [`7589eb1d`](https://github.com/soyjxck/ps3recomp/commit/7589eb1d226190d1685e832c5ba057d32c2bdf8c) | 2026-12-02 | Console hosts: a content folder a title only reads, beside the data f… | 8 | 3 values a title reads |
| 🆕 new | [`498f0974`](https://github.com/soyjxck/ps3recomp/commit/498f0974c2d4043ec1d371fd324c6fa5bd4e48e9) | 2026-12-02 | PlayStation 5: a game links; the C library names it reached for that … | 9 | 4 SPU/SPURS/threads |
| 🆕 new | [`4efa79e3`](https://github.com/soyjxck/ps3recomp/commit/4efa79e35258cdf00aec9abf01798959b3a51d38) | 2026-12-02 | Console threads: a sized request is cut and placed under glibc too | 2 | 2 renderer/runtime |
| 🆕 new | [`f0d092ce`](https://github.com/soyjxck/ps3recomp/commit/f0d092ce6bf7eb76c4a239a4ec09c0c7a627c85a) | 2026-12-02 | PlayStation 5 host: memory is zero before it can be reached at a gues… | 4 | 2 renderer/runtime |
| 🆕 new | [`dd27ae69`](https://github.com/soyjxck/ps3recomp/commit/dd27ae692576bfb1c24f06c8d7fac9cfede507b7) | 2026-12-02 | Console hosts: what a game needs of the layer besides the self-test | 7 | 3 values a title reads |
| 🆕 new | [`1d197eaa`](https://github.com/soyjxck/ps3recomp/commit/1d197eaa016f96843baab4ebaa1634ec73edac81) | 2026-12-02 | Console hosts: thread stacks, a self-test, a Linux stand-in, PS5 titles | 13 | 2 renderer/runtime |
| 🆕 new | [`efd96c95`](https://github.com/soyjxck/ps3recomp/commit/efd96c95a25b91a9e31f17acd0ee73d50a697ef7) | 2026-12-02 | Console hosts: a shared layer, and the PlayStation 5 behind it | 21 | 4 SPU/SPURS/threads |
| 🆕 new | [`403ad173`](https://github.com/soyjxck/ps3recomp/commit/403ad1731ad31584cbc88a6076213caaf2b671ae) | 2026-11-29 | D3D12: the temporal upscalers and frame generation with an HDR back b… | 4 | 2 renderer/runtime |
| 🆕 new | [`d71dbb37`](https://github.com/soyjxck/ps3recomp/commit/d71dbb37d9bc04cf8fe283a64f8bf3d4c8f0bb4e) | 2026-11-29 | D3D12: each surface's own motion, and frame generation (RSX_FRAMEGEN=… | 6 | 2 renderer/runtime |
| 🆕 new | [`04d42630`](https://github.com/soyjxck/ps3recomp/commit/04d42630894757283c329cbe0d52918bffee36ef) | 2026-11-29 | D3D12: the scene smaller than the frame, and temporal upscalers (FSR,… | 22 | 2 renderer/runtime |
| 🆕 new | [`d30ea957`](https://github.com/soyjxck/ps3recomp/commit/d30ea957b7175eb332f2deacaf29be4b425b8002) | 2026-11-28 | D3D12: FSR 1.0 for a frame smaller than the window (RSX_UPSCALE=fsr) | 8 | 2 renderer/runtime |
