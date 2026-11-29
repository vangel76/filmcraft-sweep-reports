# FilmCraft sweeps 141–145

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 141 | Program preview wheel settings | `99073f6e407140f9da3850a7d376de7d44d14a18` | `68ceb508246d45ec9b9f2ab8f291aa6674da31d6` | 1 | 1 | 0 | 0 |
| 142 | Remix trimming and navigation preferences | `99073f6e407140f9da3850a7d376de7d44d14a18` | `968aed9173d79868266019b91d69da831727a6f3` | 2 | 2 | 0 | 0 |
| 143 | Two CPU decode runs per source | `99073f6e407140f9da3850a7d376de7d44d14a18` | `cd431176b09aac2ff19178718a7a2c1f1c423635` | 1 | 1 | 0 | 0 |
| 144 | Project selection order and batch placement | `99073f6e407140f9da3850a7d376de7d44d14a18` | `2a51727248e6f03361c2ca45c988cb44fc0db05e` | 1 | 0 | 1 | 0 |
| 145 | Transport and export controls | `99073f6e407140f9da3850a7d376de7d44d14a18` | `84be8d6cf4239ddbc0b4c75b3064a49193100239` | 3 | 2 | 1 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#2465](https://github.com/storytold/filmcraft/pull/2465) | `0583f1a8ebb6c2a1443c5a1ffc228d79ac2fc759` | 142 | Works in batch | A remixed clip was extended, then its Out point was trimmed to 60 seconds. Main clamped it to the 32-second source. The batch kept the 60-second duration, the remix arrangement and seam levels, and identical sampled audio at the start and 59 seconds. Undo, Redo and the original beat-based length control passed. |
| [#2618](https://github.com/storytold/filmcraft/pull/2618) | `6ab56dab77e09834ba1eaa9e05116940d1f1c070` | 142 | Works in batch | Main rejected navigation.mouseScrolling as unknown. The batch loaded the old timeline value as horizontal, let the same preference command change it to zoom, and retained the unrelated 3-second still-image setting. New panel-wheel values also survived preference serialization and reload. |
| [#2620](https://github.com/storytold/filmcraft/pull/2620) | `48a6eafb15a2eb774770dbd354dbbcbbfb7f6333` | 141 | Works in batch | The pinned main rejected the preview-wheel preference and kept zooming the picture while the playhead stayed fixed. The batch accepted Step Frames, advanced the playhead when scrolling down and kept the picture zoom unset. The default picture zoom control passed on both. |
| [#3766](https://github.com/storytold/filmcraft/pull/3766) | `ab857d900d005e3fb7525cdc276ed12bcb956bb4` | 144 | Fails in batch | The required locked Release GUI target failed with E0425 in panels.rs. The exact PR adds a call to dragging(ctx), a helper main removed. The call is outside the resolved conflicts. Both CLIs still passed mixed placement, one Undo and incompatible-stream rejection. Main displayed both generated Project rows without order badges. |
| [#4175](https://github.com/storytold/filmcraft/pull/4175) | `0219704981ec263f73a38cacbadfc873624a2dd9` | 145 | Works in batch | Main kept only the currently encoding export. The batch added a second job with its own range and path while the first kept encoding. A direct Export still waited for the queue and an active standalone Export still blocked new queue entries. |
| [#4629](https://github.com/storytold/filmcraft/pull/4629) | `09e4cd92e4a8348509d085b78c707d15d1f9ee60` | 143 | Works in batch | The same 400 requests returned exact frame indices. Main restarted 200 times and the combined cache met the cap of eight restarts and fewer than 2,000 submitted samples. Both kept one decoder for forward-only seeks. Returning to the previous GOP left one decoder in main and activated two in the combined cache; both combined runs then advanced without restarting. Eviction and nearest-frame fallback controls passed on both. |
| [#4766](https://github.com/storytold/filmcraft/pull/4766) | `793f697e7102068372d960dfd92d4b637b2c90e7` | 145 | Fails in batch | The submitted tabbed-monitor test imported removed SplitAxis/SplitSize and private Layout/Node types, which blocked the locked Release UI integration target. With a test-only update, main lost Source transport when keyboard focus moved to Project. The batch kept Space on the visible Source at that step, but Source playback was still running after returning to the Timeline, bringing the Program tab forward and pressing Space. Existing export-preview transport passed in both roles. |
| [#4991](https://github.com/storytold/filmcraft/pull/4991) | `1c9b56bb1db64eaa32e0ed776e86b7f922f1b406` | 145 | Works in batch | The live headless Export view displayed a French file-size estimate of 34 MB on main. The same view and fixture displayed the localized 34 Mo in the batch. |

## Local merge notes

- **Batch 141.** The Bosnian catalog keeps main’s existing keys and adds unique PR keys. The two code conflicts are imports in timeline/interact.rs and timeline_scroll_ui.rs, with both sides preserved.
- **Batch 141.** A focused headless Release integration test uses the PR’s wheel scenario and the current framework bootstrap. Both roles use the same pointer over the actual Program picture. Setup records whether the preference is accepted and continues through the wheel action.
- **Batch 142.** The local remix merge retained both documentation additions and used main’s current headless UI test harness. The Bosnian catalog conflict in the Navigation change kept both sets of distinct keys.
- **Batch 142.** Both locked Release engine test targets ran isolated command-driven fixtures. Main’s remix test-only overlay verified serialized effects with the shared API because the new output-duration accessor exists in the batch only.
- **Batch 142.** The Navigation verdict covers preference registration, migration and persistence. Later wiring of the other panel controls belongs to the later parts of the PR stack.
- **Batch 143.** The local gop.rs conflict retained the current single-run interior eviction and nearest-output fallback while integrating the submitted second decoder and budget handling.
- **Batch 143.** The test-only main overlay keeps the frame/count assertions and omits access to the parked-run field introduced by #4629. The paired results use a controlled decoder; decode speed on a hardware or FFmpeg source was outside the tested scope.
- **Batch 144.** The local conflicts preserve both attribution entries and main’s Project reveal scroll, pointer calculation and narrowed-panel test. The merge keeps the PR’s selection badge geometry, multi-item presence check and document check before visible dock panel input. The dock sizing pass remains side-effect free.
- **Batch 144.** The scoped Linux check observes order badge labels in actual Project list rows after an explicit selection. Independent normal CLI scenarios compare compatible mixed placement, one-step undo and rejection of a stream-incompatible new-track request.
- **Batch 145.** Source transport selection was integrated with main’s separate export-mode routing and its Script cue focus handling. The export view retained main’s scroll area and preview controls while integrating localized units and queued export settings.
- **Batch 145.** The original candidate UI integration target failed with E0432/E0603 in #4766’s submitted fixture. The identical paired test-only adaptation rebuilt its dock using the current public craft_behavior constructors. Both adapted roles used locked Release binaries and isolated data.
- **Batch 145.** The queue probe used a synthetic live job to hold the first item in the Encoding state. File rendering speed was outside the probe.
