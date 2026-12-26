#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""슬라이드 PNG + 슬라이드별 나레이션 MP3 → 1280×720 H.264/AAC 강의 MP4 (downloads/kaist-ai-marketing-lec{1,2,3}.mp4).

- 슬라이드별 오디오 길이만큼 정지 화면 유지 (concat demuxer)
- 소프트 자막 트랙(mov_text, kor) 포함
- faststart, crf 24, AAC 96k mono
"""
import json, re, subprocess, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TMP = Path("/workspace/tmp/kaml/video"); TMP.mkdir(parents=True, exist_ok=True)
DOWN = Path("/workspace/downloads")


def load_course():
    s = (ROOT / "data" / "course.js").read_text(encoding="utf-8")
    m = re.search(r"window\.COURSE = (\{.*\});", s, re.S)
    return json.loads(m.group(1))


def srt_time(t):
    h = int(t // 3600); m = int((t % 3600) // 60); s = t % 60
    return f"{h:02d}:{m:02d}:{int(s):02d},{int(round((s - int(s)) * 1000)):03d}"


def build_lecture(L, course):
    no = L["no"]; slides = L["slides"]
    work = TMP / f"lec{no}"; work.mkdir(exist_ok=True)
    # --- concat slides ---
    lines = []
    for sl in slides:
        p = ROOT / sl["src"]
        lines.append(f"file '{p}'")
        lines.append(f"duration {sl['duration']:.3f}")
    lines.append(f"file '{ROOT / slides[-1]['src']}'")
    (work / "slides.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    # --- concat audio ---
    al = []
    for sl in slides:
        al.append(f"file '{ROOT / sl['audio']}'")
    (work / "audio.txt").write_text("\n".join(al) + "\n", encoding="utf-8")
    full_audio = work / "full.m4a"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(work / "audio.txt"),
                    "-c:a", "aac", "-b:a", "96k", "-ar", "44100", "-ac", "1", str(full_audio)], check=True)
    total = sum(s["duration"] for s in slides)
    # --- srt ---
    idx = 1; srt = []
    offset = 0.0
    for sl in slides:
        for c in sl["cues"]:
            a = offset + c["t"]; b = offset + c["e"]
            if b - a < 0.3: continue
            srt.append(f"{idx}\n{srt_time(a)} --> {srt_time(b)}\n{c['text']}\n")
            idx += 1
        offset += sl["duration"]
    srt_path = work / "subs.srt"
    srt_path.write_text("\n".join(srt), encoding="utf-8")
    # --- encode ---
    out = DOWN / f"kaist-ai-marketing-lec{no}.mp4"
    cmd = ["ffmpeg", "-y", "-loglevel", "error",
           "-f", "concat", "-safe", "0", "-i", str(work / "slides.txt"),
           "-i", str(full_audio), "-i", str(srt_path),
           "-map", "0:v:0", "-map", "1:a:0", "-map", "2:0",
           "-vf", "scale=1280:720,fps=30,format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-crf", "24", "-profile:v", "high", "-g", "300",
           "-c:a", "aac", "-b:a", "96k", "-ar", "44100", "-ac", "1",
           "-c:s", "mov_text", "-metadata:s:s:0", "language=kor", "-metadata:s:s:0", "title=한국어 자막",
           "-t", f"{total:.3f}", "-movflags", "+faststart",
           "-metadata", "title=제" + str(no) + "강 " + L["title"] + " — KAIST 최명재 교수",
           "-metadata", "artist=KAIST 최명재 교수 · KAIST 창업원",
           "-metadata", "comment=AI 마케팅 자동화 시스템 — 혼자서 마케팅 팀 굴리는 AI 에이전트",
           str(out)]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr[-800:])
    return out, total


def main():
    course = load_course()
    DOWN.mkdir(exist_ok=True)
    for L in course["lectures"]:
        out, total = build_lecture(L, course)
        pr = subprocess.run(["ffprobe", "-v", "error", "-show_entries",
                             "format=duration,size,bit_rate:stream=codec_name,width,height,channels",
                             "-of", "json", str(out)], capture_output=True, text=True)
        info = json.loads(pr.stdout)
        print(f"제{L['no']}강 → {out}  {total:.1f}s ({int(total//60)}분 {total%60:.0f}초)  "
              f"{out.stat().st_size/1e6:.1f}MB  streams={[s.get('codec_name') for s in info['streams']]}")


if __name__ == "__main__":
    main()
