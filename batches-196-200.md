# FilmCraft sweeps 196–200

- **Works in batch** means the paired checks confirmed the intended behavior.
- **Fails in batch** means the combined build failed to compile or failed a targeted runtime check.
- **Inconclusive** means the available evidence did not establish a verdict.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 196 | Folder LUT discovery and project import | `99073f6e407140f9da3850a7d376de7d44d14a18` | `4fae2dd4310199f259c323a63feef39cd3375866` | 1 | 1 | 0 | 0 |
| 197 | Graphics edits on Frame Hold clips | `99073f6e407140f9da3850a7d376de7d44d14a18` | `eaa727bf180c48a3be0fa6414efeccf4d59c83a9` | 1 | 1 | 0 | 0 |
| 198 | CPU Remove Silence and undo | `99073f6e407140f9da3850a7d376de7d44d14a18` | `f52e319e19e0e4ec2a423f6cdd91334e8bacb0c0` | 1 | 1 | 0 | 0 |
| 199 | SCC and MCC sequence start timecodes | `99073f6e407140f9da3850a7d376de7d44d14a18` | `49627592a210af020704ffc7cecde1748bb398ca` | 1 | 1 | 0 | 0 |
| 200 | Export container mismatch notices | `99073f6e407140f9da3850a7d376de7d44d14a18` | `a44c8c0de0cb02a1daeb68c053c0398878e3bedc` | 1 | 1 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#1940](https://github.com/storytold/filmcraft/pull/1940) | `1e9ca9c3dd70f62d663614eb2907dac1b03bdbf4` | 198 | Works in batch | Main had neither Remove Silence command. The batch removed one interval from the same WAV through each command, shortening the sequence from 3.003 s to 2.044 s. One undo restored the complete original sequence for both selection modes. |
| [#2671](https://github.com/storytold/filmcraft/pull/2671) | `e080e4fab830dc814263ebe1b52dc5d7aee04f05` | 197 | Works in batch | On a held frame with Hold Filters off, main applied clip nudge, text-layer nudge and Graphics position to the held-frame key. The candidate wrote each edit at the current playhead and kept both endpoint keys. Existing mask-feather behavior matched on both sides. With Hold Filters on, all four edits remained at the held frame in both builds. The probe covered engine commands and stored keyframes. |
| [#2766](https://github.com/storytold/filmcraft/pull/2766) | `d7ec7cdc928e4e4e16ec43f38406654d8773e5c6` | 200 | Works in batch | Both revisions wrote sound.mxf.wav, queued.mxf.wav, and video.mxf.mp4 with the same stream types. Main returned no notice. The batch named the actual file in all three notes and suggested mxf-op1a for the H.264 request. Both revisions left the matching .wav and ordinary .v2 requests without a note. Existing warnings remained an empty list in all five cases on both revisions. |
| [#3063](https://github.com/storytold/filmcraft/pull/3063) | `9bb351a85ff149b9fe1e966da21de8c118e40830` | 196 | Works in batch | Main reported lut.folders as unknown. Combined listed the generated .cube and .3dl files under their subfolders and returned each file once. Selecting a separate copy of a library LUT kept its exact source path and the expected single undo edit. |
| [#4131](https://github.com/storytold/filmcraft/pull/4131) | `ea93dea9d92f1cb11a6612aef7eabd6660002e95` | 199 | Works in batch | Main wrote a first timing line of 00:00:01:19 for both SCC and MCC despite the master starting at one hour. Combined included the one-hour origin, preserved the 25 fps label at 29.97 drop/non-drop rates and placed imported cues back at their original timeline positions. The ranged SCC sidecar agreed with direct export. |

## Local merge notes

- **Batch 196.** #3063’s conflicts kept the current Color Grading menu and the Export .cube action. The folder entries were carried into the shared LUT picker and routed through current library import and effect parameter commands.
- **Batch 196.** A test-only tuple adjustment adapts the submitted undo-label assertion to the current three-field history entry. Both the initial compile diagnostic and passing test overlay are retained.
- **Batch 196.** The command and import path are verified. No desktop folder-picker or monitor color-output measurement was performed.
- **Batch 197.** Locally integrated exact PR #2671. In crates/engine/src/graphics.rs, kept the current multi-target graphics edits and pinned-layer offsets while applying the PR's time-source change. In the already-split graphics UI, moved the PR's associated calls into canvas.rs and overlay.rs. Main already used effect time for the Properties panel.
- **Batch 197.** Both sides drove ordinary engine commands in a locked Linux Release test. The fixture seeded identical two-point animations on the demo asset and a generated text layer. It checked actual written key times and the existing on/off Hold Filters behavior.
- **Batch 198.** The local merge kept the current split timeline and existing dialog validation while inserting the PR's preview at the new clip-drawing entry point. Language keys and contributor records were retained from both sides.
- **Batch 198.** The first baseline fixture used both track options for its audio clip and stopped at placement. Both measured roles passed only the normal A1 option. The original setup failure and corrected CLI smoke check are retained.
- **Batch 198.** The paired CPU fixture imported an ordinary stereo WAV with an audible second on each side of one silent second. It measured the actual editing commands and one-step undo. Live preview latency and long-timeline preview scope were outside this probe.
- **Batch 199.** #4131’s local merge retained the shared SCC and MCC implementation in pinned craft-captions, which already implements timecode origin and import conversion. Its engine callers were integrated using the current explicit Tick and FrameRate conversions. The deleted duplicate codecs stayed deleted.
- **Batch 199.** The export_tools.rs resolution kept the current caption writer options and clipped sidecar cues at both bounds while allowing SCC and MCC to retain sequence time. The visible change is the exported label and the imported timeline position.
- **Batch 200.** Two local conflict files. In crates/engine/src/export_tools.rs the direct and queued result construction retained main’s warnings and output fields and added the PR’s conditional note. In crates/engine/src/export_tests.rs both independent test functions were retained.
- **Batch 200.** The verified retained Release CLI from Batch 103 ran the exact main revision. The candidate was built with cargo build --release --locked -p filmcraft-cli. Both used isolated profiles and the same demo project and command parameters.
- **Batch 200.** The Nov 1 source review describes the change and its reviewer’s missing runtime receipt without asking the author for a change. The waiting_author status on that review has no accompanying unresolved action.
