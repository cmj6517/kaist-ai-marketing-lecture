#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""최명재 님 본인 목소리(cloned, 1번 아나운서형 tmp/cmj_ref3.wav)로 36개 슬라이드 나레이션 재생성.

Fish Audio `s3-pro-free`, language="ko", 1.0x speed, vault secret FISH_AUDIO_API_KEY.
방송용 EQ 체인(highpass 85 · 220Hz -2dB · 3.2kHz +3dB · 7.5kHz +2dB · gentle compressor)
→ loudnorm(-16 LUFS, TP -1.5) → 모노 44.1k 64kbps MP3.
"""
import json, os, subprocess, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from scripts_data import LECTURES, to_say

REF = "/workspace/tmp/cmj_ref3.wav"
MODEL = "s3-pro-free"
RAW_DIR = Path("/workspace/tmp/kaml/audio_fish_raw")
RAW_DIR.mkdir(parents=True, exist_ok=True)
OUT_ROOT = ROOT / "audio"
WORKERS = int(os.environ.get("KAML_WORKERS", "4"))
FORCE = "--force" in sys.argv

EQ = ("highpass=f=85,"
      "equalizer=f=220:t=q:w=1.2:g=-2.0,"
      "equalizer=f=3200:t=q:w=1.0:g=3.0,"
      "equalizer=f=7500:t=q:w=1.2:g=2.0,"
      "acompressor=threshold=-20dB:ratio=3.2:attack=5:release=60:makeup=2.5")

_voice = None


def get_voice():
    global _voice
    if _voice is None:
        from fishaudio.types import ReferenceAudio
        _voice = ReferenceAudio(audio=open(REF, "rb").read(), text="")
    return _voice


def probe_duration(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration",
                        "-of", "default=nw=1:nk=1", str(path)], capture_output=True, text=True)
    return float(r.stdout.strip())


def one(lec_no, sid, text):
    raw = RAW_DIR / f"lec{lec_no}_{sid}.mp3"
    out = OUT_ROOT / f"lec{lec_no}" / f"{sid}.mp3"
    out.parent.mkdir(parents=True, exist_ok=True)
    last = None
    if raw.exists() and raw.stat().st_size > 5000 and not FORCE:
        last = "raw-cached"  # reuse raw fish clip
    else:
        from fishaudio import FishAudio
        client = FishAudio(api_key=os.environ["FISH_AUDIO_API_KEY"])
        voice = get_voice()
        last = None
        for attempt in range(1, 5):
            try:
                t0 = time.time()
                audio = client.tts.convert(text=text, references=[voice], model=MODEL, language="ko")
                if not audio or len(audio) < 5000:
                    raise RuntimeError(f"empty audio ({0 if not audio else len(audio)} bytes)")
                tmp = raw.with_suffix(".part")
                tmp.write_bytes(audio)
                os.replace(tmp, raw)
                last = f"fish {len(audio)}B {time.time()-t0:.1f}s"
                break
            except Exception as e:  # noqa
                last = repr(e)[:240]
                time.sleep(3 * attempt)
        if not last or not (last.startswith("fish") or last == "raw-cached"):
            raise RuntimeError(f"fish tts failed lec{lec_no} {sid}: {last}")

    af = ("silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.04,"
          "areverse,silenceremove=start_periods=1:start_threshold=-45dB:start_silence=0.12,areverse,"
          + EQ +
          ",loudnorm=I=-16:TP=-1.5:LRA=11,adelay=120:all=1,apad=pad_dur=0.25")
    rr = subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(raw), "-af", af,
                         "-ar", "44100", "-ac", "1", "-b:a", "64k", str(out)], capture_output=True, text=True)
    if rr.returncode != 0:
        raise RuntimeError(f"ffmpeg failed lec{lec_no} {sid}: {rr.stderr[-300:]}")
    return lec_no, sid, probe_duration(out), last


def main():
    if not os.environ.get("FISH_AUDIO_API_KEY"):
        print("ERROR: FISH_AUDIO_API_KEY not set in env", file=sys.stderr); sys.exit(2)
    jobs = [(L["no"], s["id"], to_say(s["narration"])) for L in LECTURES for s in L["slides"]]
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1].split(",")
        jobs = [j for j in jobs if f"lec{j[0]}_{j[1]}" in only]
    res, t0, fails = {}, time.time(), []
    with ThreadPoolExecutor(max_workers=WORKERS) as ex:
        futs = {ex.submit(one, *j): j for j in jobs}
        for f in as_completed(futs):
            try:
                no, sid, dur, info = f.result()
                res.setdefault(no, {})[sid] = dur
                print(f"lec{no} {sid} {dur:6.2f}s [{info}] ({time.time()-t0:5.1f}s)", flush=True)
            except Exception as e:
                fails.append(str(e)); print("FAIL", e, flush=True)
    if fails:
        print("FAILURES:", len(fails)); sys.exit(1)
    dur_path = OUT_ROOT / "durations.json"
    merged = {}
    if dur_path.exists() and "--only" in sys.argv:
        merged = json.loads(dur_path.read_text())
    for k, v in res.items():
        merged.setdefault(str(k), {}).update(v)
    out = {}
    for L in LECTURES:
        no = str(L["no"])
        out[no] = {}
        for sl in L["slides"]:
            f = OUT_ROOT / f"lec{no}" / f"{sl['id']}.mp3"
            out[no][sl["id"]] = round(probe_duration(f), 2)
    dur_path.write_text(json.dumps(out, ensure_ascii=False, indent=2))
    for no in sorted(res):
        tot = sum(res[no].values())
        print(f"제{no}강 total {tot:.2f}s = {int(tot//60)}분 {tot%60:04.1f}초  ({len(res[no])} slides)")


if __name__ == "__main__":
    main()
