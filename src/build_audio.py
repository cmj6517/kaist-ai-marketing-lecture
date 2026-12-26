#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""슬라이드별 나레이션 TTS(`speech` CLI) → 정규화 MP3(모노 44.1k, 64kbps) + durations.json."""
import json, os, subprocess, sys, time, tempfile
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from scripts_data import LECTURES, to_say

VOICE = "ko-kr-assistant-5"
RAW_DIR = Path("/workspace/tmp/kaml/audio_raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)
OUT_ROOT = ROOT / "audio"
WORKERS = int(os.environ.get("KAML_WORKERS", "6"))


def probe_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())


def tts_one(lec_no, sid, text):
    raw = RAW_DIR / f"lec{lec_no}_{sid}.mp3"
    out = OUT_ROOT / f"lec{lec_no}" / f"{sid}.mp3"
    out.parent.mkdir(parents=True, exist_ok=True)
    if out.exists() and out.stat().st_size > 10000 and "--force" not in sys.argv:
        return lec_no, sid, probe_duration(out), "cached"
    txt = RAW_DIR / f"lec{lec_no}_{sid}.txt"
    txt.write_text(text, encoding="utf-8")
    last = None
    for attempt in range(1, 4):
        r = subprocess.run(["speech", "--file", str(txt), "--voice", VOICE, "--out", str(raw)],
                           capture_output=True, text=True, timeout=240)
        if r.returncode == 0 and raw.exists():
            last = "ok"
            break
        last = (r.stdout + r.stderr)[-300:]
        time.sleep(2 * attempt)
    if last != "ok":
        raise RuntimeError(f"speech failed lec{lec_no} {sid}: {last}")

    # trim leading/trailing silence + loudness normalize + tiny padding, mono 64k mp3
    af = (
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.03,"
        "areverse,"
        "silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.10,"
        "areverse,"
        "loudnorm=I=-16:TP=-1.5:LRA=11,"
        "adelay=120:all=1,apad=pad_dur=0.25"
    )
    rr = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", af,
                         "-ar", "44100", "-ac", "1", "-b:a", "64k", str(out)],
                        capture_output=True, text=True)
    if rr.returncode != 0:
        raise RuntimeError(f"ffmpeg failed lec{lec_no} {sid}: {rr.stderr[-300:]}")
    return lec_no, sid, probe_duration(out), "new"


def main():
    jobs = []
    for lec in LECTURES:
        for s in lec["slides"]:
            jobs.append((lec["no"], s["id"], to_say(s["narration"])))
    results = {}
    t0 = time.time()
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(tts_one, *j): j for j in jobs}
        for f in as_completed(futs):
            no, sid, dur, st = f.result()
            results.setdefault(no, {})[sid] = dur
            print(f"lec{no} {sid} {dur:6.2f}s [{st}]  ({time.time()-t0:5.1f}s elapsed)", flush=True)
    dur_path = ROOT / "audio" / "durations.json"
    existing = {}
    if dur_path.exists():
        existing = json.loads(dur_path.read_text())
    for no, d in results.items():
        existing.setdefault(str(no), {}).update(d)
    dur_path.write_text(json.dumps(existing, ensure_ascii=False, indent=2))
    for no in ("1", "2", "3"):
        tot = sum(existing[no].values())
        print(f"제{no}강 total {tot:.2f}s = {int(tot//60)}분 {tot%60:04.1f}초  ({len(existing[no])} slides)")


if __name__ == "__main__":
    main()
