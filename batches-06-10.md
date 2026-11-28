# FilmCraft sweeps 06–10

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
| 06 | Sequence commands and undo | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `d8e1e50b357e485c4917bfe23521b4174f855203` | 5 | 5 | 0 | 0 |
| 07 | Trim and sync offsets | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `baf7ec583c31bd7af28b2a7364942c0cb5913e21` | 3 | 3 | 0 | 0 |
| 08 | Automation and edit boundaries | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `15cfaabfd35f59197ca28591da38ee46d293a514` | 3 | 3 | 0 | 0 |
| 09 | Monitor, timeline and export UI | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `c26a26986fc811af7810282a9a81e1b68f19877e` | 4 | 4 | 0 | 0 |
| 10 | CLI input and save reporting | `a9429d82d2e5b87539eb38926d5fc0f2ddcd7724` | `0c19c2a66cd66cbfeb38ce9460e64579913b6500` | 3 | 3 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4812](https://github.com/storytold/filmcraft/pull/4812) | `faee4c655cf6d3e6fd0359661d70bc93aab9a192` | 07 | Works in batch | Three focused Release tests reproduced off-frame endpoint behavior on main. One trim added 637,156,800,000 ticks instead of the 60-frame boundary of 635,040,000,000 ticks. All three endpoint assertions passed in the batch. |
| [#4908](https://github.com/storytold/filmcraft/pull/4908) | `7b5380cf591527cae9ba899581540a56118e3b2b` | 06 | Works in batch | FilmCraft CLI: after undoing a real cut and attempting a razor cut in a gap, main reported nothing to redo. The batch replayed the original cut and restored the expected timeline. |
| [#4910](https://github.com/storytold/filmcraft/pull/4910) | `6281de05c7b4947e17460ec91f36f36f8d25d8a3` | 08 | Works in batch | A focused edit test found a source endpoint one tick early after an In trim at roughly 1.091× on main. In the batch, all tested trims, ripples, and linked rolls preserved the source-out boundary across the tested speeds. |
| [#4941](https://github.com/storytold/filmcraft/pull/4941) | `79544ba8e7d63a828fd8bf150f464eb3a8e1b286` | 07 | Works in batch | FilmCraft CLI: main returned no sync offset after a one-sided three-frame move. The batch reported reciprocal +3 and −3 frame offsets and cleared both to zero when the clip moved back. |
| [#5001](https://github.com/storytold/filmcraft/pull/5001) | `6451f546200abb49d1f931e87e42dd9585515a3e` | 06 | Works in batch | FilmCraft CLI with a full undo history: the transition command increased the count from four to seven. One undo left six transitions on main and restored the original four in the batch. |
| [#5008](https://github.com/storytold/filmcraft/pull/5008) | `5316f18282360874b5b37c02ca356b3bc6aace6a` | 08 | Works in batch | MCP on main rejected the item argument with JSON-RPC error −32602. The batch inspected sequence 900017 while sequence 21 stayed active. |
| [#5010](https://github.com/storytold/filmcraft/pull/5010) | `c5ae561543f7875dfbe18bb36fb151b7a31a88af` | 06 | Works in batch | FilmCraft CLI sequence.inspect with a time window: main returned all seven video clips. The batch returned exactly the two clips overlapping the requested window. |
| [#5078](https://github.com/storytold/filmcraft/pull/5078) | `191869e04303e14e512ada4ede6da0a938e63ee9` | 07 | Works in batch | FilmCraft CLI: the two aligned clips ended at frames 38 and 48 on main. The batch trimmed both to 38; one undo restored both to 48. |
| [#5092](https://github.com/storytold/filmcraft/pull/5092) | `2ccb40c72b8778fa0b4ef27c7287424851273038` | 06 | Works in batch | FilmCraft CLI: both clips began at source tick zero on main. The batch preserved the specified frame-10 start and 50-frame duration for both video and audio. |
| [#5094](https://github.com/storytold/filmcraft/pull/5094) | `582832e66c73d3adde5d0a19a7a0060eef7d4bf2` | 06 | Works in batch | FilmCraft CLI: creating a sequence from Interview.take 2.MP4 yielded Sequence 03 on main and Interview.take 2 in the batch. |
| [#5145](https://github.com/storytold/filmcraft/pull/5145) | `8dcf94990fec8e23796d481b16613a4dde1dee43` | 10 | Works in batch | When the destination could not be saved, main emitted a success result on stdout before reporting the save error for both exec and import. The batch returned the same error with empty stdout. Both commands emitted results when saving succeeded. |
| [#5148](https://github.com/storytold/filmcraft/pull/5148) | `3d83ca4ccec8a283f358a2b1d5e438ac3e2b69cc` | 10 | Works in batch | For six invalid or missing --frames values, main tried to open the nonexistent media (exit 1). The batch rejected the option before opening media (exit 2). A valid value and an omitted option still reached media opening. |
| [#5151](https://github.com/storytold/filmcraft/pull/5151) | `32eaeead5423c47f1bb6be8f2d125ab2ea899cb8` | 10 | Works in batch | With a UTF-8 BOM before a comment, main stopped with a line-1 parse error (exit 2) for both a script file and stdin. The batch ran project.inspect on line 2 in both modes. The same script without a BOM passed on both builds. |
| [#5176](https://github.com/storytold/filmcraft/pull/5176) | `198c25002960be89e52f33c061528a9055fab58b` | 09 | Works in batch | Headless UI: main displayed zero notes at the parked marker. The batch displayed the marker's name and comment over the Program picture, handled point and range boundaries, stacked four overlapping markers, and let the wrench menu turn notes off. |
| [#5197](https://github.com/storytold/filmcraft/pull/5197) | `e7e06931d13c8b142978af3527661b82081fceb6` | 08 | Works in batch | With array parameters, main accepted graphics.newText and raised the clip count from 7 to 8. The batch rejected that request and held the count at 7. A null-parameter control added one clip on both builds. |
| [#5203](https://github.com/storytold/filmcraft/pull/5203) | `4e1a4a4e2d879221fb5adc09bd938cd6fd4856b2` | 09 | Works in batch | Headless UI: with a synthetic export advancing at 50 frames per second, main reported only 25% progress and 15 seconds left. The batch included 50.0 fps in both the status element and the accessibility tree. |
| [#5243](https://github.com/storytold/filmcraft/pull/5243) | `71074986a99ae216edc66b40e3a73593e8bbda09` | 09 | Works in batch | Headless UI: the same wheel event moved the timeline sideways by 2 seconds at both requested speeds on main. In the batch, 2× doubled horizontal and vertical travel and 0.5× halved horizontal travel, while zoom stayed constant. |
| [#5249](https://github.com/storytold/filmcraft/pull/5249) | `6d2124d6dabacd3f11f05d091e8a31ee1903ef7d` | 09 | Works in batch | Headless UI: Alt-dragging the end of a transition on main moved only the end, yielding frames 33–69 around the cut at 48. In the batch the same drag gave frames 27–69, and dragging either edge preserved symmetry. |

## Local merge notes

- **Batch 06.** #4941 conflicted with #5010 in the sequence inspection command. #4941 moved to Batch 07 and the conflicting combination was dropped.
- **Batch 07.** #4910 conflicted with #4812 in the edit source. #4910 moved to Batch 08 and the conflicting combination was dropped.
