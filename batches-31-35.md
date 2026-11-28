# FilmCraft sweeps 31–35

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
| 31 | XML text and FCP7 export warnings | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `2ffbcdb53f5f6e89088db17c47a1075b30999e70` | 2 | 1 | 1 | 0 |
| 32 | XML noncharacter filtering | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `95eff168dcc9244744bb5a7ed1bc3fa888cf79e0` | 1 | 1 | 0 | 0 |
| 33 | Audio packet cache and stream decode budgets | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `24306befb906762ae566e0f0422bbf840311e539` | 3 | 3 | 0 | 0 |
| 34 | CLI preference persistence | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `b52ecd8314eb0409370d533030320ccadc3ab62e` | 1 | 1 | 0 | 0 |
| 35 | Timeline hatching, track controls and transition menu | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `3f8767a7de5d3e36994c71a84a9391caf6200056` | 3 | 3 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4443](https://github.com/storytold/filmcraft/pull/4443) | `98bbb916388e6e6761841deb160780a89249551c` | 31 | Works in batch | The focused XML test failed on main because the serialized text omitted carriage-return entities. The combined build emitted those entities and round-tripped both CRLF and lone CR. |
| [#4445](https://github.com/storytold/filmcraft/pull/4445) | `4593294760af5bf68295b08447e2f3d3fbf2c532` | 31 | Fails in batch | Both Release export checks passed their XML equality assertions. On main and in the combined build, the export returned zero warnings where the checks expected one for active multicam selection loss or a populated nested caption track. |
| [#4475](https://github.com/storytold/filmcraft/pull/4475) | `694f1f64039fa2aee0ab47857947ed9e38d026bb` | 32 | Works in batch | The parser rejected the produced XML on main because the text still contained U+FFFE. The combined writer removed the tested noncharacters and the generated document parsed while preserving the surrounding text. |
| [#4693](https://github.com/storytold/filmcraft/pull/4693) | `d622745823651752413dfe34ed28deb00483b30e` | 35 | Works in batch | The headless timeline on main had no Clear action for the right-clicked transition. The combined build cleared the intended selection without deleting clips, restored the transition on undo, and preserved or replaced group selection according to which transition was clicked. |
| [#5070](https://github.com/storytold/filmcraft/pull/5070) | `84e9c3553efd93b11932dba34821b3af3cb7f7b6` | 35 | Works in batch | Main emitted drawing shapes for a fully hidden track control when the header passed an intersected icon rectangle. The combined widget emitted no shapes when hidden and preserved icon size and paint clipping for partially visible controls. |
| [#5109](https://github.com/storytold/filmcraft/pull/5109) | `ab16c0af36ef5b1cdb4ab9247c2b4de815e7feca` | 35 | Works in batch | Headless painting on main submitted 2,014 hatch lines for a 160-point viewport. The combined build submitted at most 60 under the same test. Additional checks kept the stripe grid stable and limited work on a deeply zoomed three-hour span. |
| [#5231](https://github.com/storytold/filmcraft/pull/5231) | `763f12bb8f9d92709007d9ad841814c79dd0aa81` | 34 | Works in batch | Fresh CLI processes on main ignored the saved setting and left the file unchanged after a preference write. The combined build loaded the setting, applied it to decoder configuration, persisted a change, and returned exit 1 when the destination was a directory. The same paired CLI script replayed against both Release binaries. |
| [#5275](https://github.com/storytold/filmcraft/pull/5275) | `3ca35317566b6f16c865b1b1b7a8dc6ab70cd36b` | 33 | Works in batch | A real Ogg Opus audio read on main left 276,483,840 logical decoded bytes in a preseeded cache. The combined build stayed within 256 MiB, evicted the oldest packet and kept the newly decoded packet. |
| [#5277](https://github.com/storytold/filmcraft/pull/5277) | `ef35121c578636eb5928ed4ac19547b886e1bba3` | 33 | Works in batch | The baseline raw MPEG Layer II decoder returned all 3,456 samples from the short fixture. The combined decoder accepted the same fixture with a 3,456-sample test budget and returned an unsupported-input error at 2,304 samples. The focused check exercised a reduced budget. |
| [#5280](https://github.com/storytold/filmcraft/pull/5280) | `32459bc627ceef8934c44cd4904c2e362c9362d9` | 33 | Works in batch | A real MPEG-TS audio read on main left 276,489,216 logical decoded bytes in a preseeded cache. The combined build stayed within the 256 MiB limit, evicted the oldest packet and kept the newly decoded packet. |

## Local merge notes

- **Batch 32.** #4475 conflicted with #4443 in `crates/interchange/src/xml.rs` during batch assembly. #4475 ran separately in Batch 32.
- **Batch 35.** #4693 conflicted in `crates/ui-egui/README.md`. The resolution kept the current documentation and added the PR’s transition context menu section.
