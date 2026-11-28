# FilmCraft sweeps 36–40

## How we test

A **batch** is one test build of FilmCraft with a group of pull requests merged locally into a fixed `main` commit. The **baseline** is that same `main` commit. Both builds use Cargo's Release profile with `--locked` on Linux. Each PR row names its exact tested commit and the batch that contains it.

Once the required test target builds, each PR gets a targeted runtime check for the behavior it changes. We run FilmCraft CLI commands against controlled projects and media, then check the resulting edits, output files or errors. Where needed, headless UI tests drive controls or focused Rust tests check behavior such as caption placement. The last column shows what happened on each build.

- **Works in batch** means the baseline showed the expected old behavior and the combined build showed the intended behavior in the listed checks.
- **Fails in batch** means a required test target failed to build or a valid runtime check showed that the intended behavior failed in the combined build.
- **Inconclusive** means the check could not establish a reliable verdict.

The three verdict counts add up to **PRs tested**. Each tested PR counts once per batch. Use the verdicts to prioritize merge review for the tested commits. Their scope is the listed scenarios on Linux with those PRs combined. Standalone PR behavior, other platforms and release packaging require separate evidence.

## Tested builds

| Batch | Area | Baseline commit | Combined commit | PRs tested | Works | Fails | Inconclusive |
| --- | --- | --- | --- | ---: | ---: | ---: | ---: |
| 36 | Speed/Duration and linked Rate Stretch | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `6e26c6254f50703a3344f1eeaaaa4ccb9b27fc38` | 2 | 2 | 0 | 0 |
| 37 | Caption segmentation and transcript language | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `284930fb7cc5a98a73afc0ca4bb105483ddaf3a6` | 1 | 1 | 0 | 0 |
| 38 | Playhead scissors and linked-clip drift | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `f0f3a4e8a0eab375e8f62944ac2004206e203e29` | 2 | 2 | 0 | 0 |
| 39 | HEIC still and AAC import coverage | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `b0819ab797f145a1486f773a4c272da02e1521d0` | 2 | 2 | 0 | 0 |
| 40 | Text layout speed and caption glyph bounds | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `d4004fcb981dde319ee5a2f94e9be773a4fa5ac9` | 2 | 2 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4540](https://github.com/storytold/filmcraft/pull/4540) | `34ba30b2790ed21ed77908527890721f1ef5fe2a` | 38 | Works in batch | The headless UI could not find the playhead scissors on main. In the combined build the control split selected audio or video at the playhead, split linked audio and video together with one undo, and left adjacent clips and volume keyframes clickable. |
| [#4708](https://github.com/storytold/filmcraft/pull/4708) | `651bf10cc9276bd6fad3f948f5ab91ec5381cab5` | 36 | Works in batch | Main returned different clip edges from the expected whole-frame lengths in both edit checks. The combined build matched the clip-edge and duration assertions in the default and 37 fps cases. |
| [#4714](https://github.com/storytold/filmcraft/pull/4714) | `39991f1cf34c6cebdc8bdbfde055bb316ecad17f` | 36 | Works in batch | Main missed the expected common 1.2× speed for both drag directions and left the clamped video edge at frame 70 instead of 65. The combined build passed all three split-edit checks. |
| [#4942](https://github.com/storytold/filmcraft/pull/4942) | `be145b1c6e0099ec7f5052c89ea23ef5bd5582a1` | 38 | Works in batch | After a one-sided three-frame move, main displayed no sync badges. The combined headless timeline showed +3 and -3 on the linked clips, then cleared both on undo. |
| [#4953](https://github.com/storytold/filmcraft/pull/4953) | `fb4f9b107fd9da51711ee687f75a01d1f8a750bb` | 39 | Works in batch | The CLI on main treated a generated HEIC photo as an MP4 and failed with no moov box. The combined CLI imported it once and probed it as a 32 × 24 HEIC still. A PNG control imported in both builds. |
| [#4956](https://github.com/storytold/filmcraft/pull/4956) | `e03fd0469075b07c3bdee6a4c773db0eafdebf35` | 37 | Works in batch | The baseline split the French fixture across sentence boundaries and labeled its caption track en. The combined build aligned caption breaks to the expected sentence or clause boundaries, set the caption track to fr and kept the default for a malformed language tag. |
| [#5036](https://github.com/storytold/filmcraft/pull/5036) | `06b17b7edc764bcb364233d3fa9fac00d9629bed` | 40 | Works in batch | Main retained 11,684.015 of 13,771.111 units of reference glyph coverage for a large caption with accents and descenders. The combined overlay matched the full-frame glyph coverage within the test tolerance of 0.05. |
| [#5056](https://github.com/storytold/filmcraft/pull/5056) | `487986f2c2d4ecd9dae87b2e1eae2f470f70fc51` | 39 | Works in batch | Both CLIs imported and recognized generated ADTS AAC and MP4 with an .aac extension as audio. The PR adds coverage, and its Release test successfully opened and decoded all three of its FFmpeg-generated cases. |
| [#5279](https://github.com/storytold/filmcraft/pull/5279) | `1fda3b04ae71e6c1bb6bddfba93e6f982adfcb12` | 40 | Works in batch | The same wide single-line layout fixture with 300,000 break opportunities took 55.90 seconds on main and exceeded its 30-second limit. The combined build produced one line and finished the check in 0.17 seconds. These are timings for this fixture. |
