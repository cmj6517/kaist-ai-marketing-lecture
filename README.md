# AI 마케팅 자동화 시스템 — 혼자서 마케팅 팀 굴리는 AI 에이전트 (3강 × 12장)

KAIST 창업원 **최명재 교수**의 「혼자서 마케팅 팀 굴리는 AI 에이전트」 3강(약 10분 × 3)을 슬라이드 · 나레이션 · 자막 싱크로 듣는 정적 웹 강의 포털입니다.
강의마다 **10분 통짜 오디오 한 트랙**(`audio/lec{N}-full.mp3`)이라 **재생 버튼을 한 번 누르면 강의 끝까지 끊김 없이 연속 재생**되며, 12장 슬라이드와 자막·사이드바·진행 막대가 `audio.currentTime` 하나로 자동 동기화됩니다.
10페이지 실전 작업 설명서(`manual.pdf`)를 바탕으로 구성했습니다.

- **Vercel 프로덕션:** https://kaist-ai-marketing-lecture.vercel.app/
- **GitHub Pages(백업):** https://cmj6517.github.io/kaist-ai-marketing-lecture/
- **저장소:** https://github.com/cmj6517/kaist-ai-marketing-lecture (public · `main` 푸시 시 자동 배포)
- **목소리:** 최명재 님 본인 목소리 클론 — **`1번 아나운서형`** 참조음성 `tmp/cmj_ref3.wav` + Fish Audio **`s3-pro-free`** (`language="ko"`, 1.0x) + 방송용 EQ·컴프레서 체인. 모든 슬라이드 나레이션이 같은 목소리입니다.

## 강의 구성 (3강 × 12장 = 36장)

| 강의 | 주제 | 길이 | 슬라이드 |
|---|---|---|---|
| 제1강 | 전체 구조와 클로드 세팅 — 6단계 순환 루프 · 대표 승인 게이트 · 하루 10분 루틴 · claude.ai · Code 탭 · 터미널 · marketing-ai/ 폴더 · CLAUDE.md · 핵심 7개 에이전트 | **10분 56.4초** (656.35s) | 12장 |
| 제2강 | 시장조사·기획·제작·발행 실전 — 한 주의 리듬 · P-01 ~ P-03 · 대표 승인 게이트 · P-04 스크립트 · Pixverse · ElevenLabs · P-05 Buffer MCP · 댓글 응대 | **10분 26.1초** (626.10s) | 12장 |
| 제3강 | 성과 분석·아침 브리핑·3단계 도입 — data/ 수집 · P-06 주간 분석 · 다음 주 자동 환류 · P-07 아침 브리핑 · 커넥터 9종 · 3 → 7 → 36 로드맵 · Day 1 90분 · 체크리스트 & FAQ | **10분 50.4초** (650.36s) | 12장 |
| 합계 | | **32분 32.8초** | **36장** |

강의별 길이는 슬라이드 사이 0.35초 무음을 포함한 통짜 트랙(`audio/lec{N}-full.mp3`, 모노 44.1kHz 64kbps MP3, 약 5MB)의 실측 길이입니다(나레이션 순수 합계는 652.5s / 622.3s / 646.5s). 슬라이드별 원본 파일(`audio/lec1/s01.mp3` …)은 그대로 남아 있으며, `data/course.js`의 각 슬라이드에 통짜 트랙 기준 `startSec`/`endSec`이 들어 있습니다.

## 기능

- **강의 뷰어:** 16:9 슬라이드 PNG(1280×720) + 슬라이드별 나레이션 + 실시간 한국어 자막(문장 단위 큐)
- **10분 통짜 연속 재생:** 강의 뷰어에 들어가면 `<audio id="narration-audio">`에 해당 강의의 `audio/lec{N}-full.mp3` 한 개만 로드. 재생 한 번으로 0:00 → 10:5x까지 `audio.src` 교체 없이 끊김 없이 재생되고, `timeupdate`의 `currentTime` 하나로 슬라이드 이미지 · 자막(`cue.t`는 슬라이드 내부 상대 시간) · 사이드바 활성/완료 ✓ · 지금/다음 · 시간 표시가 실시간 동기화됨
- **재생 제어:** 재생/일시정지, 이전·다음 슬라이드(해당 `startSec`으로 즉시 점프, 재생 중이면 계속 재생), ↺ 처음부터(0:00), 배속 1.0x / 1.25x / 1.5x, **강의 전체 길이 진행 막대(드래그 즉시 점프 + 12장 경계 눈금 11개)**, 자막 표시/숨기기, 전체 화면(버튼 · `F`), 키보드(←/→, Space, `F`, `Esc`), `navigator.mediaSession`(잠금 화면 · 이어폰 재생/일시정지/이전·다음/탐색)
- **전체 화면 강의 모드:** 컨트롤 바 오른쪽 `전체 화면` 버튼 또는 슬라이드 오른쪽 위 아이콘으로 진입. 슬라이드를 자르지 않고 화면에 꽉 채우고(`object-fit:contain`, 짙은 남색 `#0A1628` 배경), 자막 오버레이와 슬림 컨트롤 바(재생/이전/다음, 탐색 바, 슬라이드 카운터, 배속, 자막, 전체 화면 종료)가 함께 표시됨. Fullscreen API가 없거나 거부되는 환경(iOS Safari 등)은 CSS 고정 뷰포트 폴백(`body.is-fs-fallback`)으로 동일하게 동작하며, `Esc`·종료 버튼·브라우저 종료 모두 상태가 동기화됨
- **슬라이드 목록:** 12장 목록 · 현재 장 · 들은 장 ✓ · 강의 진도(`localStorage`) · 이어서 듣기
- **강의 종료:** 마지막 장이 끝나면 완강 배너와 다음 강 링크
- **자료:** `manual.pdf`(10페이지 실전 설명서, 6.0MB) 내려받기
- **반응형:** 데스크톱 1440×900 / 모바일 390×844 (가로 넘침 0)
- **URL 해시 라우팅:** `#/lec1/3` 등 장 직접 링크

## 폴더 구조

```
projects/kaist-ai-marketing-lecture/
├── index.html               # 셸(상단바 · #app · <audio id="narration-audio">)
├── assets/
│   ├── styles.css / app.js  # 홈 · 강의 뷰어 · 오디오/자막 싱크 · 진도
│   ├── kaist-logo.png       # KAIST 엠블럼(tmp/kaist_slide/kaist_logo_trim.png)
│   └── fonts/PretendardVariable.woff2
├── data/course.js           # 3강 메타 · 36장 슬라이드 · 자막 큐 · 오디오 길이(자동 생성)
├── slides/lec{1,2,3}/s{01..12}.png   # 1280×720 슬라이드 PNG 36장
├── audio/lec{1,2,3}-full.mp3         # 강의별 10분 통짜 연속 재생 트랙 3개 (모노 44.1kHz 64kbps)
├── audio/lec{1,2,3}/s{01..12}.mp3    # 슬라이드별 나레이션 36개 (모노 44.1kHz 64kbps) — 호환용으로 유지
├── audio/durations.json     # 슬라이드별 실제 오디오 길이(초)
├── audio/full_tracks.json   # 통짜 트랙 실측 길이 · 슬라이드 startSec/endSec (build_full_audio.py)
├── manual.pdf               # 10페이지 실전 설명서 (downloads/ai-marketing-claude-manual.pdf 원본)
├── vercel.json · .nojekyll · .gitignore
└── src/
    ├── scripts_data.py      # 36장 나레이션 대본 + TTS 발음 치환표
    ├── slides.css           # 슬라이드 디자인 시스템
    ├── build_slides.py      # 슬라이드 HTML 생성 + Playwright 1280×720 PNG 렌더
    ├── build_audio_fish.py  # Fish Audio s3-pro-free + tmp/cmj_ref3.wav → MP3 (EQ·loudnorm)
    ├── build_full_audio.py  # 슬라이드 MP3 12개 → lec{N}-full.mp3 (0.35s 무음 간격) + startSec/endSec 실측
    ├── build_data.py        # durations + full_tracks → course.js (자막 큐 · startSec/endSec 포함)
    └── build_video.py       # 슬라이드 PNG + MP3 → 1280×720 H.264/AAC MP4 (다운로드용)
```

## 빌드 (재생성)

```bash
cd projects/kaist-ai-marketing-lecture
# 1) 슬라이드 PNG (LD_LIBRARY_PATH 필요)
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 src/build_slides.py
# 2) 목소리 TTS (vault secret FISH_AUDIO_API_KEY, 참조음성 tmp/cmj_ref3.wav)
FISH_AUDIO_API_KEY="$FISH_AUDIO_API_KEY" KAML_WORKERS=6 python3 src/build_audio_fish.py
# 3) 통짜 연속 트랙(3개) → 강의 데이터(자막 큐·길이·startSec/endSec) · MP4
python3 src/build_full_audio.py
python3 src/build_data.py
python3 src/build_video.py     # → downloads/kaist-ai-marketing-lec{1,2,3}.mp4
# 4) QA (10분 통짜 연속 재생 전용 — 로컬 서버 자동 기동)
LD_LIBRARY_PATH=/workspace/.pw-libs/usr/lib/x86_64-linux-gnu python3 /workspace/qa/kaist_ai_marketing_fullplay_qa.py
```

## QA

`qa/kaist_ai_marketing_fullplay_qa.py` (Playwright) — 10분 통짜 단일 트랙 연속 재생 전용 QA. 데스크톱 1440×900 / 모바일 390×844에서 홈 문구 · `course.js`의 `fullAudio`/`fullDurationSec`/`startSec`/`endSec` 연속성 · `audio.src = lec{N}-full.mp3` 단일 로드(슬라이드별 mp3 로드 0) · `duration ≈ 656초` · 재생 한 번으로 시작 · 슬라이드 경계 전후/중간/12장 시크 동기화(이미지·자막·사이드바·지금/다음·시간) · 사이드바/◀·▶/←·→ 점프(재생 유지) · ↺ 처음부터 · 배속 · 자막 토글 · 전체 화면(`F`/`Esc`, `fs-count`, 내부 시크) · Fullscreen API 미지원 CSS 폴백 · 완강 배너·다시 재생 · `#/lec{2,3}/4` 딥링크 라우팅 · mediaSession 메타데이터 · 3개 통짜 MP3 HTTP 200(`audio/mpeg`) · PDF 200 · 금지어 0건 · 콘솔/페이지 오류 0 · 404 0을 검사합니다.
리포트: `qa/kaist_ai_marketing/{local,vercel,pages}/fullplay/report_fullplay.json`.
(이전 슬라이드별 개별 MP3 재생 기준 QA `qa/kaist_ai_marketing_qa.py`는 단일 트랙 개편 전 검증 기록으로만 남겨 둡니다.)
`qa/kaist_ai_marketing_fullscreen_qa.py` (Playwright) — 전체 화면 강의 모드를 데스크톱 1440×900 / 모바일 390×844 / 모바일 가로 844×390, 그리고 Fullscreen API 거부·미지원 CSS 폴백 2경로에서 검사합니다(진입·화면 덮음·넘침 0 · 슬라이드 contain·중앙 · 자막 오버레이 · 슬림 컨트롤 바 · 전체 화면 안 재생/자막 진행/배속/이동/진도 저장/완강 배너 · `F`/`Esc`/종료 버튼/모서리 버튼 · 자막 토글).
리포트: `qa/kaist_ai_marketing/local/report.json`, `.../report_fullscreen.json`, `.../vercel/report.json`, `.../pages/report.json`.

## 참고

- 설명서·슬라이드의 수치 예시(캘린더 · 리포트 · 브리핑)는 모두 가상 예시입니다.
- 요금·메뉴명은 2026.12.26 기준 공식 문서·요금 페이지 기준이며 변동될 수 있습니다.
- Claude · Pixverse · ElevenLabs · Buffer · Zapier · Notion은 각 사의 제품명입니다.
