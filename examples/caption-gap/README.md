# Reproduce a FilmCraft sweep check

This is the CLI case for closing a gap with captions from Batch 13. It uses the same two scenarios and expected outcomes as the sweep. The fixture is created from FilmCraft's built-in demo, with a fresh data directory for each build. [PR #4967](https://github.com/storytold/filmcraft/pull/4967) · [Batch 13 results](../../batches-11-15.md)

## What it checks

The script creates a 30 fps sequence with linked video and audio clips at frames 0 and 25. Each clip lasts 10 frames. It calls `sequence.closeGap` at frame 15, then reads the clip and caption positions with `sequence.inspect` and `captions.list`.

| Check | Baseline `main` | Combined Release build |
| --- | --- | --- |
| Close the 15-frame gap | The second video and audio clips move to frame 10 | The second video and audio clips move to frame 10 |
| Move an unlocked, sync-locked caption after the gap | The caption stays at frame 26 | The caption moves to frame 11 |
| Keep locked and unsynced captions in place | Both captions stay at frame 26 | Both captions stay at frame 26 |
| Close a gap containing a sync-locked caption in a fresh sequence | The command succeeds and moves the video clip to frame 10 | The command reports a conflict on `C1` and leaves the video clip at frame 25 |

## Run with the tested builds

Run from the root of this reports repository. The script uses Python 3 and two FilmCraft CLI executables.

```sh
python3 examples/caption-gap/check.py /path/to/main/filmcraft-cli /path/to/batch/filmcraft-cli
```

The script prints the observations for both builds as JSON and exits successfully when both match the table. Add `--trace` to see the JSONL requests, replies and CLI diagnostics. As a negative control, pass the baseline executable twice. The candidate check will fail and the script will exit with status 1.

## Build the two versions

Use the FilmCraft Linux build prerequisites and run these commands from the reports repository. The batch uses the four tested PR commits in their original merge order.

```sh
git clone https://github.com/storytold/filmcraft.git filmcraft-example-source
base=d409bd8a87f7addd21afa0df33a54ac117bcd71d
git -C filmcraft-example-source worktree add --detach ../filmcraft-example-main "$base"
git -C filmcraft-example-source worktree add --detach ../filmcraft-example-batch "$base"

for head in \
    a142461e70e9daf9a7bb727c8754299c4278f060 \
    d39d7c2bb9c47ed236aa1b70529b0d7d900057cc \
    07cfa0607e5f5cd79fc8bc420160b56b01185467 \
    544197032da91671ed1533916d2266d93aba7143
do
    git -C filmcraft-example-source fetch origin "$head" || exit 1
    git -C filmcraft-example-batch merge --no-ff --no-edit "$head" || exit 1
done

(cd filmcraft-example-main && cargo build --release --locked -p filmcraft-cli)
(cd filmcraft-example-batch && cargo build --release --locked -p filmcraft-cli)
python3 examples/caption-gap/check.py \
    filmcraft-example-main/target/release/filmcraft-cli \
    filmcraft-example-batch/target/release/filmcraft-cli
```
