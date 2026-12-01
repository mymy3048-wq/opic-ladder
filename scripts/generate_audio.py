"""Generate high-quality Neural TTS MP3 files for all sentences in data.js.

Uses the same Microsoft Edge Neural voices from Youtube_Project/video_builder.py:
  - Korean:  ko-KR-HyunsuMultilingualNeural (rate +4%, pitch -8Hz)
  - English: en-US-ChristopherNeural        (rate -2%, pitch +0Hz)

Usage:
  python scripts/generate_audio.py          # generate missing files only
  python scripts/generate_audio.py --force  # regenerate all files
"""

import argparse
import asyncio
import json
import subprocess
import sys
from pathlib import Path

import edge_tts

ROOT = Path(__file__).resolve().parent.parent
AUDIO_DIR = ROOT / "audio"

KO_VOICE = "ko-KR-HyunsuMultilingualNeural"
KO_RATE = "+14%"
KO_PITCH = "-8Hz"

EN_VOICE = "en-US-AvaMultilingualNeural"
EN_RATE = "+4%"
EN_PITCH = "+0Hz"

CONCURRENCY = 4
MAX_RETRIES = 4


def load_data():
    cmd = [
        "node",
        "-e",
        "global.window={};require('./data.js');console.log(JSON.stringify(window.SPEAKING_LADDER_DATA));",
    ]
    out = subprocess.check_output(cmd, cwd=str(ROOT), text=True, encoding="utf-8")
    return json.loads(out)


async def synth_one(sem, text, voice, rate, pitch, out_path, force=False):
    if out_path.exists() and out_path.stat().st_size > 1000 and not force:
        return "skip"
    async with sem:
        for attempt in range(1, MAX_RETRIES + 1):
            try:
                comm = edge_tts.Communicate(text=text, voice=voice, rate=rate, pitch=pitch)
                await asyncio.wait_for(comm.save(str(out_path)), timeout=15)
                if out_path.exists() and out_path.stat().st_size > 500:
                    return "ok"
            except Exception as exc:
                if attempt == MAX_RETRIES:
                    print(f"[FAIL] {out_path.name}: {exc}", file=sys.stderr)
                    return "fail"
                await asyncio.sleep(attempt * 2)
    return "fail"


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--force", action="store_true", help="Regenerate all MP3 files")
    args = parser.parse_args()

    AUDIO_DIR.mkdir(parents=True, exist_ok=True)
    data = load_data()

    jobs = []
    for unit in data["units"]:
        uid = unit["id"]
        for sent in unit["sentences"]:
            sno = sent["no"]
            # Full Korean sentence
            jobs.append((
                sent["ko"],
                KO_VOICE,
                KO_RATE,
                KO_PITCH,
                AUDIO_DIR / f"{uid}_{sno}_ko.mp3",
            ))
            # Cumulative English steps (s0, s1, s2)
            parts = []
            for idx, step in enumerate(sent["steps"]):
                parts.append(step["add"])
                full_en = " ".join(parts)
                jobs.append((
                    full_en,
                    EN_VOICE,
                    EN_RATE,
                    EN_PITCH,
                    AUDIO_DIR / f"{uid}_{sno}_s{idx}.mp3",
                ))

    print(f"Generating {len(jobs)} audio files into {AUDIO_DIR} ...")
    sem = asyncio.Semaphore(CONCURRENCY)
    results = await asyncio.gather(
        *(synth_one(sem, t, v, r, p, path, force=args.force) for t, v, r, p, path in jobs)
    )
    ok = results.count("ok")
    skip = results.count("skip")
    fail = results.count("fail")
    total_kb = sum(f.stat().st_size for f in AUDIO_DIR.glob("*.mp3")) / 1024
    print(f"Done: {ok} generated, {skip} skipped, {fail} failed. Total size: {total_kb:.1f} KB")
    if fail > 0:
        sys.exit(1)


if __name__ == "__main__":
    asyncio.run(main())
