# FilmCraft sweeps 11–15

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
| 11 | Project files and interchange | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `6bb1c2a935b4e2d357d586d06a23277e7ef8be22` | 2 | 2 | 0 | 0 |
| 12 | Graphics, audio gain and monitor guides | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `be6f9bfa15dbafbf7dcbd9205d9031c4998e861b` | 3 | 3 | 0 | 0 |
| 13 | Timeline edits and CLI media | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `2a70b71ce8d5916ae47c38d8cd2f1cac517062bc` | 4 | 4 | 0 | 0 |
| 14 | Timeline and Color Matte interactions | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `ea3b15ea9013d1c4e4e2910289f0b3dbaa482d80` | 3 | 3 | 0 | 0 |
| 15 | Edit boundaries and default title placement | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `151907591513574d781d9b83fa0fac34a85f634e` | 3 | 3 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4824](https://github.com/storytold/filmcraft/pull/4824) | `544197032da91671ed1533916d2266d93aba7143` | 13 | Works in batch | FilmCraft CLI exec and run both discarded an unsaved edit silently on main. The batch warned on stderr in both modes and preserved the original file bytes. A read-only command and an edit saved in place remained quiet. |
| [#4912](https://github.com/storytold/filmcraft/pull/4912) | `cac86dcb75cc39b1443344c518646dc2710fb5ab` | 15 | Works in batch | Focused engine test: main returned only the video ID for a linked insert move at the same time. The batch moved both IDs, preserved the audio crossfade, and kept a J-cut's lead while opening the picture-length gap. |
| [#4914](https://github.com/storytold/filmcraft/pull/4914) | `277ca3c1cf611139a5175a384f596390e3c9c98b` | 15 | Works in batch | Focused edit test: at 50% reverse speed on main, the picture's source-out boundary was frame 105 and the audio's was frame 110. The batch preserved source frame 110 for both at all three tested speeds and retained the forward-speed behavior. |
| [#4967](https://github.com/storytold/filmcraft/pull/4967) | `d39d7c2bb9c47ed236aa1b70529b0d7d900057cc` | 13 | Works in batch | FilmCraft CLI: closing a 15-frame gap on main left the sync-locked caption at frame 26. The batch moved it to frame 11 and kept locked and unsynced captions at 26. With a sync-locked caption inside the gap, main closed it and the batch refused with a C1 conflict. |
| [#4969](https://github.com/storytold/filmcraft/pull/4969) | `4e2e3ac164e6a6ab1e196c32918371c0a9e9dfd9` | 15 | Works in batch | Focused graphics layout test: a title created without a position had left alignment on main. The batch centered it horizontally and vertically to within one pixel. A title supplied with a position kept its original anchor and left alignment. |
| [#4999](https://github.com/storytold/filmcraft/pull/4999) | `3fd082251b1a4a99bb5ca21ee0664f54bd7f974a` | 14 | Works in batch | Headless timeline drop: main showed drop previews on V1 and untargeted A1. The batch showed only the V1 preview and placed the video without adding audio on A1. |
| [#5035](https://github.com/storytold/filmcraft/pull/5035) | `8ea67272422e0a28476bba095629a063c507c35f` | 14 | Works in batch | Headless timeline geometry: the clip name's clipping rectangle extended into the fx badge on main. In the batch, the rectangle ended before the badge. |
| [#5055](https://github.com/storytold/filmcraft/pull/5055) | `07cfa0607e5f5cd79fc8bc420160b56b01185467` | 13 | Works in batch | FilmCraft CLI probed both intact and truncated ADTS/AAC as valid audio on main. The batch accepted the complete stream and returned a truncated-or-damaged-stream error for the file with its final five bytes removed. |
| [#5088](https://github.com/storytold/filmcraft/pull/5088) | `27edcbcb40a335383f462e4d0befe6b854c28fa9` | 12 | Works in batch | Headless monitor test. Main returned no color for the guide. In the batch, the guide accepted color and opacity changes, restored both from a template, rejected an out-of-range opacity, and honored the guide lock. |
| [#5089](https://github.com/storytold/filmcraft/pull/5089) | `a142461e70e9daf9a7bb727c8754299c4278f060` | 13 | Works in batch | FilmCraft CLI: main rejected Clear after a single linked cut was selected and kept eight video and eight audio clips. The batch joined the two edit points, leaving seven of each and preserving the other cut. One undo restored both tracks. |
| [#5093](https://github.com/storytold/filmcraft/pull/5093) | `6bdc232221550418de60ad0174cef643b406a65f` | 14 | Works in batch | Headless UI: main had no hex field in the Color Matte dialog. The batch accepted a pasted hex color and a typed replacement, kept the dialog open for an incomplete value, and preserved the prior color after Cancel. |
| [#5096](https://github.com/storytold/filmcraft/pull/5096) | `568871cee67eb97e29edbcc4b381c35fe0ca4b5e` | 12 | Works in batch | Headless Audio Gain test. Typing after the shortcut and pressing Enter left the dialog open on main. In the batch, Enter applied the changes and closed the dialog on both opens, producing the expected +3 dB and cumulative +1 dB readings. |
| [#5125](https://github.com/storytold/filmcraft/pull/5125) | `9888f45988ac13a60c3c8ffa335be857ae02243e` | 12 | Works in batch | Three engine runtime checks. On main, a renamed layer left its graphic clip named Shape or Label, and an edited template instance kept Rename Template. In the batch, clip labels followed the rename, reset restored the text-derived label, and source graphic instances shared the updated name. |
| [#5252](https://github.com/storytold/filmcraft/pull/5252) | `9fd7bb7023ddce1cc962b49451429f3041055a2a` | 11 | Works in batch | Main has no project_folder build target. The batch packed a legacy project into records, unpacked it, and FilmCraft CLI opened the restored project. Focused checks matched the standard migration across six legacy fixtures and preserved camera RAW settings through pack and unpack. |
| [#5278](https://github.com/storytold/filmcraft/pull/5278) | `f98984fdc97d08829ac85a1d8618d7d81e41f745` | 11 | Works in batch | Focused FCPXML lane scanner benchmark, median of seven runs on each build. With 16,000 synthetic comment tokens, main took 57.90 ms and the batch took 0.168 ms. Quadrupling tokens increased scan time by 15.5× on main and 4.0× in the batch. Both emitted exactly the expected invalid-lane warning. |
