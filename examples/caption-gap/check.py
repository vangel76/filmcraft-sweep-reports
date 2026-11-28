#!/usr/bin/env python3
"""Reproduce the FilmCraft CLI checks for PR #4967 from sweep 13."""

import argparse
import json
import os
import subprocess
import sys
import tempfile
from pathlib import Path

FRAME_TICKS = 254_016_000_000 // 30


def command(command_id, **params):
    return {"id": command_id, "params": params}


def execute(cli, profile, requests, trace=False):
    payload = "".join(json.dumps(request) + "\n" for request in requests)
    result = subprocess.run(
        [str(cli), "--demo", "--keep-going", "run", "-"],
        input=payload,
        text=True,
        capture_output=True,
        env={**os.environ, "FILMCRAFT_DATA_DIR": str(profile)},
        timeout=120,
    )
    if trace:
        print(f"{cli}\nINPUT\n{payload}STDOUT\n{result.stdout}STDERR\n{result.stderr}", file=sys.stderr)
    replies = [json.loads(line) for line in result.stdout.splitlines()]
    complete = [reply["id"] for reply in replies] == [request["id"] for request in requests]
    if not complete or result.returncode != int(any(not reply["ok"] for reply in replies)):
        raise ValueError(f"Unexpected reply or exit status from {cli}: {result.stderr}")
    return replies


def require_success(replies):
    for reply in replies:
        if not reply["ok"]:
            raise ValueError(f"Fixture command failed: {reply}")


def frame(ticks):
    number, remainder = divmod(ticks, FRAME_TICKS)
    if remainder:
        raise ValueError(f"Expected a frame boundary at {ticks} ticks")
    return number


def observe(cli, profile, trace):
    asset = execute(cli, profile, [command("sequence.inspect")], trace)
    require_success(asset)
    item = asset[0]["result"]["video"][0]["items"][0]["item"]
    clips = [command("file.newSequence", name="Caption gap", video=1, audio=1, fps=30)]
    for start in (0, 25):
        clips.append(command("timeline.place", item=item, track="V1", frame=start, duration=10 * FRAME_TICKS, audio=True))

    def caption_track(name, start, *, locked, sync_lock):
        return [
            command("captions.newTrack", name=name),
            command("captions.add", track="C1", time=start * FRAME_TICKS, text=name, durationSeconds=4 / 30),
            command("captions.setTrack", track="C1", locked=locked, syncLock=sync_lock),
        ]

    close_gap = command("sequence.closeGap", track="V1", time=15 * FRAME_TICKS)
    after_gap = clips + caption_track("sync", 26, locked=False, sync_lock=True)
    after_gap += caption_track("locked", 26, locked=True, sync_lock=True)
    after_gap += caption_track("unsynced", 26, locked=False, sync_lock=False)
    rows = execute(cli, profile, after_gap + [close_gap, command("sequence.inspect"), command("captions.list")], trace)
    require_success(rows)

    sequence = rows[-2]["result"]
    track_starts = {kind: [frame(clip["start"]) for clip in sequence[kind][0]["items"]] for kind in ("video", "audio")}
    caption_starts = {track["name"]: [frame(cue["start"]) for cue in track["captions"]] for track in rows[-1]["result"]["tracks"]}

    within_gap = clips + caption_track("Inside the gap", 12, locked=False, sync_lock=True)
    rows = execute(cli, profile, within_gap + [close_gap, command("sequence.inspect")], trace)
    require_success(rows[:-2] + rows[-1:])
    clips_in_second_case = rows[-1]["result"]["video"][0]["items"]
    return {
        "clip_start_frames": track_starts,
        "caption_start_frames": caption_starts,
        "gap_with_caption": rows[-2],
        "gap_clip_start_frames": [frame(clip["start"]) for clip in clips_in_second_case],
    }


def expected_result(role, observed):
    fixed = role == "batch"
    return (
        observed["clip_start_frames"] == {"video": [0, 10], "audio": [0, 10]}
        and observed["caption_start_frames"] == {"sync": [11 if fixed else 26], "locked": [26], "unsynced": [26]}
        and observed["gap_with_caption"]["ok"] == (not fixed)
        and (not fixed or "C1" in observed["gap_with_caption"]["error"])
        and observed["gap_clip_start_frames"] == [0, 25 if fixed else 10]
    )


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("main", type=Path, help="path to the baseline FilmCraft CLI executable")
    parser.add_argument("batch", type=Path, help="path to the combined FilmCraft CLI executable")
    parser.add_argument("--trace", action="store_true", help="print the JSONL requests and replies to stderr")
    args = parser.parse_args()

    results = {}
    with tempfile.TemporaryDirectory(prefix="filmcraft-caption-gap-") as directory:
        for role, cli in (("main", args.main), ("batch", args.batch)):
            profile = Path(directory) / role
            profile.mkdir()
            observed = observe(cli.resolve(strict=True), profile, args.trace)
            results[role] = {"matched_expected": expected_result(role, observed), "observed": observed}
    print(json.dumps(results, indent=2))
    return 0 if all(result["matched_expected"] for result in results.values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
