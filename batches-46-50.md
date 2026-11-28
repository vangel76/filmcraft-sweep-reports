# FilmCraft sweeps 46–50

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
| 46 | Glyph positioning and curve rasterization | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `a75f21f34db557e094b299bc1ca59dccd7c0a054` | 2 | 2 | 0 | 0 |
| 47 | Properties position for multiple selected clips | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `5edb238023138a9a93d489d8adb5d7f393704259` | 1 | 1 | 0 | 0 |
| 48 | Alternative quarter-pixel glyph motion fix | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `b0cf99cb7c77e976cb2a306d8111e8cc1a759519` | 1 | 1 | 0 | 0 |
| 49 | Partial-opacity export text burn-in | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `6361792668a563da6269cd2ad74bc68ffca74a73` | 1 | 1 | 0 | 0 |
| 50 | Search field styling and supported speech defaults | `d409bd8a87f7addd21afa0df33a54ac117bcd71d` | `30b19a5ac19133d55693dcc6860dbc378f7a14ff` | 2 | 2 | 0 | 0 |

## PR verdicts

| PR | Tested head | Batch | Verdict | Baseline and batch observations |
| --- | --- | --- | --- | --- |
| [#4723](https://github.com/storytold/filmcraft/pull/4723) | `f3721b11f37bc9acdb3e165207399e7905d4c76e` | 49 | Works in batch | Paired Release calls to the export burn-in path produced the same full-frame pixel digest for centered and edge-clipped overlays at 37.5% opacity. Across three interleaved 4K runs per build at fixed CPU affinity, the median overlay time fell from 12.091 to 0.258 ms for this fixture. |
| [#4817](https://github.com/storytold/filmcraft/pull/4817) | `b490779b1ebb15dc45139db15a840bbfbb4a63db` | 47 | Works in batch | Dragging Position in Properties moved only the first of three selected clips on main. The combined headless UI applied the same X movement to all three and preserved their Y positions. |
| [#4823](https://github.com/storytold/filmcraft/pull/4823) | `d148b15fb20d5177561375632e5f89c5b76e282a` | 46 | Works in batch | Main missed the reference ellipse coverage by up to 0.173 and the sampled quadratic by 0.125 pixels. The combined build kept coverage error below 0.06 and the sampled quadratic and cubic within approximately 1/32 pixel. |
| [#4937](https://github.com/storytold/filmcraft/pull/4937) | `b65f7ace148d2065482b7512a9fe917f6877e88b` | 48 | Works in batch | Main moved the glyph by zero pixels at the tested 10.875-pixel pen position where one pixel was expected. This build passed the eighth-pixel motion sweep and the positive and negative wrap checks used for #5103 in Batch 46. The alternative PRs ran in separate builds. |
| [#4980](https://github.com/storytold/filmcraft/pull/4980) | `16c73ed10a5c66544f9ffe3e63cad55de28466dd` | 50 | Works in batch | With an isolated voice package fixture present and the neural feature disabled, main selected kokoro-heart. The combined editor draft selected the supported basic-female voice. The check exercised default selection with sparse fixture files. |
| [#5100](https://github.com/storytold/filmcraft/pull/5100) | `ca4cf9962af111d7c844f465ea2f45fc6668e748` | 50 | Works in batch | The headless search field on main used an 11-point outline radius. The combined widget used a 3-point radius and showed the expected hover and focus outline colors. |
| [#5103](https://github.com/storytold/filmcraft/pull/5103) | `4145bc56211c19de4127d1f964653a77289e1419` | 46 | Works in batch | Main placed the rounded glyph one pixel off at the tested negative boundary. The combined rasterizer kept the glyph centroid consistent at the wrap and the whole-pixel position on both sides of zero. |
