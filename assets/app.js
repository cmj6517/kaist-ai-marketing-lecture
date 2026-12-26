/* KAIST 최명재 교수 · AI 마케팅 자동화 시스템 — 강의 포털 앱 */
(function () {
  'use strict';
  var C = window.COURSE;
  var app = document.getElementById('app');
  var STORE_KEY = 'kaml_progress_v1';
  var THUMB_IDX = { 1: 10, 2: 1, 3: 8 }; // 대표 슬라이드(0-based): 7개 에이전트 / 한 주의 리듬 / 3단계 로드맵
  var LEC_TAGS = {
    1: ['6단계 순환 루프', '대표 승인 게이트', '하루 10분 루틴', 'claude.ai · Code 탭 · 터미널', 'marketing-ai/ · CLAUDE.md', '핵심 7개 에이전트'],
    2: ['한 주의 리듬', 'P-01 트렌드 조사', 'P-02 페인포인트', 'P-03 주간 캘린더', 'P-04 스크립트', 'Pixverse · ElevenLabs', 'P-05 Buffer MCP · 댓글'],
    3: ['data/ 수집', 'P-06 성과 분석', '다음 주 자동 환류', 'P-07 아침 브리핑', '커넥터 9종', '3 → 7 → 36 로드맵', 'Day 1 90분 · FAQ']
  };

  /* ---------- store ---------- */
  function loadStore() {
    try {
      var s = JSON.parse(localStorage.getItem(STORE_KEY) || '{}');
      if (!s.done) s.done = {};
      return s;
    } catch (e) { return { done: {}, last: null }; }
  }
  function saveStore() { try { localStorage.setItem(STORE_KEY, JSON.stringify(store)); } catch (e) {} }
  var store = loadStore();

  function doneCount(no) {
    var d = store.done[String(no)] || {};
    return Object.keys(d).filter(function (k) { return d[k]; }).length;
  }
  function markDone(no, sid) {
    var k = String(no);
    if (!store.done[k]) store.done[k] = {};
    if (!store.done[k][sid]) { store.done[k][sid] = true; saveStore(); }
  }

  /* ---------- helpers ---------- */
  function fmt(sec) {
    sec = Math.max(0, Number(sec) || 0);
    var m = Math.floor(sec / 60), s = Math.floor(sec % 60);
    return m + ':' + (s < 10 ? '0' : '') + s;
  }
  function fmtKo(sec) {
    sec = Number(sec) || 0; var m = Math.floor(sec / 60); var s = sec - m * 60;
    return m + '분 ' + (s < 10 ? '0' : '') + s.toFixed(1) + '초';
  }
  function esc(s) { return String(s).replace(/[&<>"]/g, function (c) { return ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' })[c]; }); }
  function lecOf(no) { return C.lectures[no - 1]; }

  /* ---------- audio ---------- */
  var audio = document.getElementById('narration-audio') || new Audio();
  audio.preload = 'auto';
  var state = { view: 'home', lec: 0, slide: 0, playing: false, speed: 1.0, cueIdx: -1, dragging: false, cc: store.cc !== false };
  var fs = { active: false, mode: null };

  audio.addEventListener('play', function () { state.playing = true; syncPlayUI(); });
  audio.addEventListener('pause', function () { state.playing = false; syncPlayUI(); });
  audio.addEventListener('timeupdate', onTime);
  audio.addEventListener('ended', onEnded);
  audio.addEventListener('loadedmetadata', function () {
    var dEl = document.getElementById('sl-dur');
    if (dEl && isFinite(audio.duration) && audio.duration > 0) dEl.textContent = fmt(audio.duration);
  });

  function currentSlide() {
    if (state.view !== 'viewer') return null;
    return lecOf(state.lec).slides[state.slide];
  }

  function onTime() {
    var sl = currentSlide(); if (!sl) return;
    var cur = audio.currentTime || 0;
    var seek = document.getElementById('slide-seek');
    if (seek && !state.dragging) seek.value = Math.min(cur, sl.duration);
    var curEl = document.getElementById('sl-cur');
    if (curEl) curEl.textContent = fmt(cur);
    // subtitle cue
    var cues = sl.cues, ci = 0;
    for (var i = 0; i < cues.length; i++) { if (cur >= cues[i].t) ci = i; else break; }
    if (ci !== state.cueIdx) { state.cueIdx = ci; setCue(cues[ci]); }
  }

  function setCue(cue) {
    var el = document.getElementById('cue');
    if (!el || !cue) return;
    el.classList.add('fade');
    el.textContent = cue.text;
    requestAnimationFrame(function () { el.classList.remove('fade'); });
  }

  function onEnded() {
    var L = lecOf(state.lec); var sl = L.slides[state.slide];
    markDone(state.lec, sl.id);
    refreshSideState();
    if (state.slide < L.slides.length - 1) {
      applySlide(state.slide + 1, true);
    } else {
      state.playing = false; syncPlayUI();
      // 마지막 슬라이드까지 재생 완료 → 강의 완강으로 처리
      for (var di = 0; di < L.slides.length; di++) markDone(state.lec, L.slides[di].id);
      refreshSideState();
      var next = C.lectures[state.lec];
      var b = document.getElementById('done-banner');
      if (b) {
        var nxtBtn = document.getElementById('done-next');
        if (next) { nxtBtn.style.display = ''; nxtBtn.href = '#/lec' + (state.lec + 1) + '/1'; nxtBtn.textContent = '제' + (state.lec + 1) + '강 보기 →'; }
        else { nxtBtn.style.display = 'none'; }
        b.classList.add('show');
      }
      var fb = document.getElementById('fs-done');
      if (fb) {
        var fNxt = document.getElementById('fs-done-next');
        if (fNxt) {
          if (next) { fNxt.style.display = ''; fNxt.href = '#/lec' + (state.lec + 1) + '/1'; fNxt.textContent = '제' + (state.lec + 1) + '강 보기 →'; }
          else { fNxt.style.display = 'none'; }
        }
        fb.classList.add('show');
      }
    }
  }

  function playAudio() {
    var p = audio.play();
    if (p && p.catch) p.catch(function () { state.playing = false; syncPlayUI(); });
  }
  function togglePlay() {
    var sl = currentSlide(); if (!sl) return;
    if (audio.paused) { playAudio(); } else { audio.pause(); }
  }
  function syncPlayUI() {
    var btn = document.getElementById('btn-play');
    if (btn) btn.innerHTML = state.playing ? '<span aria-hidden="true">❚❚</span> 일시정지' : '<span aria-hidden="true">▶</span> 재생';
    var st = document.getElementById('stage');
    if (st) st.classList.toggle('is-paused', !state.playing);
  }
  function setSpeed(v) {
    state.speed = v;
    audio.playbackRate = v;
    try { audio.preservesPitch = true; } catch (e) {}
    var btns = document.querySelectorAll('.ctl.speed');
    for (var i = 0; i < btns.length; i++) btns[i].classList.toggle('on', parseFloat(btns[i].dataset.speed) === v);
  }

  /* ---------- subtitles toggle ---------- */
  function applyCcUI() {
    var cap = document.getElementById('caption');
    if (cap) cap.classList.toggle('cc-off', !state.cc);
    var btns = document.querySelectorAll('.ctl.cc');
    for (var i = 0; i < btns.length; i++) {
      btns[i].classList.toggle('on', state.cc);
      btns[i].setAttribute('aria-pressed', state.cc ? 'true' : 'false');
      btns[i].setAttribute('title', state.cc ? '자막 끄기' : '자막 켜기');
    }
  }
  function toggleCc() {
    state.cc = !state.cc; store.cc = state.cc; saveStore(); applyCcUI();
  }

  /* ---------- fullscreen lecture mode (native Fullscreen API + CSS fixed fallback) ---------- */
  var FS_ICON_ON = '<svg class="ic-fs" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 9V4h5M20 9V4h-5M4 15v5h5M20 15v5h-5"/></svg>';
  var FS_ICON_OFF = '<svg class="ic-fs" viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M9 4v5H4M15 4v5h5M9 20v-5H4M15 20v-5h5"/></svg>';

  function fsContainer() { return document.getElementById('fs-container'); }
  function nativeFsEl() { return document.fullscreenElement || document.webkitFullscreenElement || null; }

  function updateFsUI() {
    var on = fs.active, el = fsContainer(), body = document.body;
    if (el) el.classList.toggle('is-fs', on);
    body.classList.toggle('fs-active', on);
    body.classList.toggle('is-fs-fallback', on && fs.mode !== 'native');
    var b = document.getElementById('btn-fs');
    if (b) {
      b.innerHTML = (on ? FS_ICON_OFF : FS_ICON_ON) + '<span>' + (on ? '전체 화면 종료' : '전체 화면') + '</span>';
      b.setAttribute('aria-label', on ? '전체 화면 종료' : '전체 화면');
      b.setAttribute('title', on ? '전체 화면 종료 (Esc)' : '전체 화면 (F)');
      b.setAttribute('aria-pressed', on ? 'true' : 'false');
      b.classList.toggle('is-on', on);
    }
    var c = document.getElementById('btn-fs-corner');
    if (c) {
      c.setAttribute('aria-label', on ? '전체 화면 종료' : '전체 화면');
      c.setAttribute('title', on ? '전체 화면 종료 (Esc)' : '전체 화면 (F)');
    }
  }

  function enterFullscreen() {
    if (fs.active) return;
    var el = fsContainer(); if (!el) return;
    var req = el.requestFullscreen || el.webkitRequestFullscreen;
    if (req && document.fullscreenEnabled !== false) {
      fs.active = true; fs.mode = 'native';
      updateFsUI();
      var ret;
      try { ret = req.call(el); } catch (e) { fs.mode = 'fallback'; updateFsUI(); return; }
      if (ret && typeof ret.then === 'function') {
        ret.then(function () {
          // 요청이 성공으로 끝났어도 실제 전체 화면 요소가 아니면 CSS 고정 폴백으로 전환
          if (fs.active && fs.mode === 'native' && nativeFsEl() !== fsContainer()) { fs.mode = 'fallback'; updateFsUI(); }
        }).catch(function () {
          if (fs.active && nativeFsEl() !== fsContainer()) { fs.mode = 'fallback'; updateFsUI(); }
        });
      }
    } else {
      fs.active = true; fs.mode = 'fallback';
      updateFsUI();
    }
  }

  function exitFullscreen() {
    if (!fs.active) return;
    var wasNative = fs.mode === 'native';
    fs.active = false; fs.mode = null;
    updateFsUI();
    if (wasNative) {
      try {
        if (document.fullscreenElement && document.exitFullscreen) {
          var p = document.exitFullscreen(); if (p && p.catch) p.catch(function () {});
        } else if (document.webkitFullscreenElement && document.webkitExitFullscreen) {
          document.webkitExitFullscreen();
        }
      } catch (e) {}
    }
  }

  function toggleFullscreen() { if (fs.active) exitFullscreen(); else enterFullscreen(); }

  function onFsChange() {
    if (!fs.active || fs.mode !== 'native') return;
    var el = fsContainer();
    if (el && nativeFsEl() === el) return;            // 네이티브 전체 화면 진입 완료
    if (!nativeFsEl()) {                              // 브라우저가 직접 종료(Esc·시스템 버튼)
      fs.active = false; fs.mode = null;
      updateFsUI();
    }
  }
  document.addEventListener('fullscreenchange', onFsChange);
  document.addEventListener('webkitfullscreenchange', onFsChange);

  /* ---------- routing ---------- */
  function parseHash() {
    var h = (location.hash || '').replace(/^#\/?/, '');
    var m = h.match(/^lec([123])(?:\/(\d+))?/);
    if (m) return { view: 'viewer', lec: parseInt(m[1], 10), slide: Math.max(0, Math.min(11, (parseInt(m[2] || '1', 10) - 1))) };
    return { view: 'home' };
  }
  function route() {
    var r = parseHash();
    audio.pause();
    if (fs.active) exitFullscreen();
    if (r.view === 'viewer') renderViewer(r.lec, r.slide);
    else renderHome();
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', route);

  /* ---------- HOME ---------- */
  function totalDur() { return C.lectures.reduce(function (a, L) { return a + L.durationSec; }, 0); }

  function renderHome() {
    state.view = 'home';
    document.title = 'AI 마케팅 자동화 시스템 — KAIST 최명재 교수 3강 특강';
    var last = store.last;
    var resumeHref = last ? ('#/lec' + last.lec + '/' + (last.slide + 1)) : '#/lec1/1';
    var resumeLabel = last ? ('이어서 듣기 — 제' + last.lec + '강 ' + (last.slide + 1) + '장') : '제1강부터 듣기';
    var cards = C.lectures.map(function (L) {
      var done = doneCount(L.no); var pct = Math.round(done / L.slides.length * 100);
      var tags = (LEC_TAGS[L.no] || []).map(function (t) { return '<span class="tagx">' + esc(t) + '</span>'; }).join('');
      return '' +
        '<a class="lec-card" href="#/lec' + L.no + '/1" data-lec="' + L.no + '">' +
          '<div class="lec-thumb"><img src="' + L.slides[THUMB_IDX[L.no] || 0].src + '" alt="제' + L.no + '강 ' + esc(L.title) + '" loading="lazy">' +
            '<span class="num">제' + L.no + '강</span><span class="dur">' + esc(L.duration) + ' · 12장</span></div>' +
          '<div class="lec-body">' +
            '<h3><small>LECTURE 0' + L.no + '</small>' + esc(L.title) + '</h3>' +
            '<p class="sub">' + esc(L.subtitle) + '</p>' +
            '<div class="lec-tags">' + tags + '</div>' +
            '<div class="lec-prog"><div class="bar"><i style="width:' + pct + '%"></i></div>' +
              '<div class="lbl"><span>' + (done > 0 ? '진도 ' + done + ' / 12장' : '아직 듣지 않음') + '</span><span>' + pct + '%</span></div></div>' +
            '<div class="lec-cta"><span aria-hidden="true">▶</span> 강의 듣기</div>' +
          '</div>' +
        '</a>';
    }).join('');

    app.innerHTML = '' +
      '<section class="hero">' +
        '<div class="hero-copy">' +
          '<div class="hero-kicker">KAIST 창업원 · 3강 × 약 10분 나레이션 특강</div>' +
          '<h1>혼자서 마케팅 팀 굴리는<br><em>AI 에이전트</em></h1>' +
          '<p class="hero-lead">Claude Code · Pixverse · ElevenLabs · Buffer MCP 기반 <b>1인 마케팅 전략·실행 실전 강의</b>. 시장 조사부터 기획·제작·발행·성과 분석까지, 매주 한 바퀴 도는 6단계 순환 루프를 함께 만듭니다.</p>' +
          '<div class="hero-meta">' +
            '<span class="pill">총 3강 · 36장 슬라이드</span>' +
            '<span class="pill white">총 ' + fmtKo(totalDur()) + '</span>' +
            '<span class="pill white">나레이션 + 자막 + 슬라이드 싱크</span>' +
          '</div>' +
          '<div class="hero-actions">' +
            '<a class="btn btn-primary btn-lg" id="btn-resume" href="' + resumeHref + '"><span aria-hidden="true">▶</span> ' + esc(resumeLabel) + '</a>' +
            '<a class="btn btn-ghost btn-lg" id="hero-pdf" href="manual.pdf" download="AI-마케팅-Claude-실전-설명서.pdf"><span class="ic-dl" aria-hidden="true">⬇</span> 10페이지 실전 설명서 PDF</a>' +
          '</div>' +
          '<div class="hero-presenter"><b>KAIST 최명재 교수</b> · KAIST 창업원 — “실행은 AI에게 맡기고, 저는 브랜드 방향과 예산 결정에만 집중합니다.”</div>' +
        '</div>' +
        '<div class="hero-visual">' +
          '<div class="shot"><img src="slides/lec1/s03.png" alt="6단계 순환 루프 슬라이드"></div>' +
          '<span class="tag">제1강 · 6단계 순환 루프</span>' +
        '</div>' +
      '</section>' +

      '<div class="sec-head"><div><h2>3강 커리큘럼</h2><p>순서대로 들으면 세팅 → 실전 → 환류 루프까지 한 바퀴가 완성됩니다.</p></div><span class="hint">제1강 · 제2강 · 제3강 = 각 12장, 약 10분</span></div>' +
      '<section class="cards" id="lec-cards">' + cards + '</section>' +

      '<div class="sec-head"><div><h2>함께 보는 자료</h2><p>강의는 10페이지 실전 작업 설명서를 바탕으로 구성했습니다.</p></div></div>' +
      '<section class="mats">' +
        '<div class="mat">' +
          '<div class="ico" aria-hidden="true">📘</div>' +
          '<div><h3>10페이지 실전 작업 설명서 (PDF)</h3><p>화살표로 보는 전체 흐름 · 클로드 화면 지도 · 복사용 프롬프트 P-01~P-07 · 커넥터 매트릭스 · 체크리스트 &amp; FAQ</p></div>' +
          '<a class="btn btn-primary" id="mat-pdf" href="manual.pdf" download="AI-마케팅-Claude-실전-설명서.pdf">⬇ PDF 내려받기</a>' +
        '</div>' +
        '<div class="mat dark">' +
          '<div class="ico" aria-hidden="true">🎓</div>' +
          '<div><h3>강의 재생 안내</h3><p>슬라이드마다 나레이션이 이어집니다. 배속 1.0x / 1.25x / 1.5x, 자막, 슬라이드 목록 이동을 지원합니다.</p></div>' +
        '</div>' +
      '</section>';
  }

  /* ---------- VIEWER ---------- */
  function viewerShell(L) {
    var list = L.slides.map(function (s, i) {
      return '<li><button class="sl-item" data-i="' + i + '" type="button">' +
        '<span class="n">' + (i + 1) + '</span><span class="tx">' + esc(s.nav) + '</span>' +
        '<span class="dur">' + fmt(s.duration) + '</span></button></li>';
    }).join('');
    return '' +
      '<div class="viewer-head">' +
        '<div class="left">' +
          '<a class="back-btn" href="#/home">← 강의 목록</a>' +
          '<div class="viewer-title"><div class="k">제' + L.no + '강 · LECTURE 0' + L.no + '</div><h1>' + esc(L.title) + '</h1></div>' +
        '</div>' +
        '<div class="viewer-meta">' +
          '<span class="pill">12장</span><span class="pill white">' + esc(L.duration) + '</span>' +
          '<a class="pill white" href="manual.pdf" download="AI-마케팅-Claude-실전-설명서.pdf">⬇ 설명서 PDF</a>' +
        '</div>' +
      '</div>' +
      '<div class="vgrid">' +
        '<div class="col-main">' +
          '<div class="stagecard">' +
            '<div class="viewer-stage-wrap" id="fs-container">' +
              '<div class="stage-box">' +
                '<div class="stage is-paused" id="stage" role="button" tabindex="0" aria-label="슬라이드 재생/일시정지">' +
                  '<img id="stage-img" src="' + L.slides[0].src + '" alt="">' +
                  '<span class="stage-count" id="stage-count">1 / 12</span>' +
                  '<div class="stage-play"><span aria-hidden="true">▶</span></div>' +
                  '<div class="stage-paused"><span aria-hidden="true">▶</span></div>' +
                '</div>' +
                '<button class="stage-fs-btn" id="btn-fs-corner" type="button" aria-label="전체 화면" title="전체 화면 (F)">' + FS_ICON_ON + '</button>' +
                '<div class="caption" id="caption"><div class="cue" id="cue"></div></div>' +
                '<div class="fs-done" id="fs-done" role="status"><span>🎉 제' + L.no + '강을 모두 들었습니다!</span><span class="fs-done-actions"><a class="btn" id="fs-done-next" href="#/lec' + Math.min(3, L.no + 1) + '/1">제' + Math.min(3, L.no + 1) + '강 보기 →</a><a class="btn ghost" href="#/home">강의 목록</a></span></div>' +
              '</div>' +
              '<div class="controls" id="controls">' +
                '<div class="progress-row">' +
                  '<span class="t" id="sl-cur">0:00</span>' +
                  '<input class="seek" id="slide-seek" type="range" min="0" max="1" step="0.05" value="0" aria-label="슬라이드 재생 위치">' +
                  '<span class="t" id="sl-dur">0:00</span>' +
                  '<span class="fs-count" id="fs-count" aria-label="슬라이드 번호">1 / 12</span>' +
                '</div>' +
                '<div class="ctl-row">' +
                  '<button class="ctl ic" id="btn-prev" type="button" aria-label="이전 슬라이드">◀</button>' +
                  '<button class="ctl play" id="btn-play" type="button"><span aria-hidden="true">▶</span> 재생</button>' +
                  '<button class="ctl ic" id="btn-next" type="button" aria-label="다음 슬라이드">▶</button>' +
                  '<span class="ctl-spacer"></span>' +
                  '<button class="ctl again" id="btn-again" type="button">↺ 처음부터</button>' +
                  '<button class="ctl cc on" id="btn-cc" type="button" aria-pressed="true" aria-label="자막 표시" title="자막 끄기"><span class="cc-dot" aria-hidden="true"></span>자막</button>' +
                  '<div class="speed-group" role="group" aria-label="재생 속도">' +
                    '<span class="lbl">속도</span>' +
                    '<button class="ctl speed on" data-speed="1" type="button">1.0x</button>' +
                    '<button class="ctl speed" data-speed="1.25" type="button">1.25x</button>' +
                    '<button class="ctl speed" data-speed="1.5" type="button">1.5x</button>' +
                  '</div>' +
                  '<button class="ctl fs" id="btn-fs" type="button" aria-label="전체 화면" aria-pressed="false" title="전체 화면 (F)">' + FS_ICON_ON + '<span>전체 화면</span></button>' +
                '</div>' +
              '</div>' +
            '</div>' +
            '<div class="nownext"><span id="now-now">지금 · <b></b></span><span class="nxt" id="now-next"></span></div>' +
          '</div>' +
          '<div class="done-banner" id="done-banner"><span>🎉 제' + L.no + '강을 모두 들었습니다!</span><span style="display:flex;gap:8px;flex-wrap:wrap;"><a class="btn" id="done-next" href="#/lec' + Math.min(3, L.no + 1) + '/1">다음 강의 보기 →</a><a class="btn" href="#/home" style="background:#fff;color:#0d7a4b;border-color:#a9dfc2;">강의 목록</a></span></div>' +
        '</div>' +
        '<aside class="side">' +
          '<div class="side-head"><b>슬라이드 목록</b><span class="cnt" id="side-cnt">12장</span></div>' +
          '<ol class="side-list" id="side-list">' + list + '</ol>' +
          '<div class="side-foot"><span>진도 <b id="side-done">0</b> / 12</span><span class="bar"><i id="side-bar" style="width:0%"></i></span><a href="#/home">목록으로</a></div>' +
        '</aside>' +
      '</div>';
  }

  function renderViewer(lecNo, slideIdx) {
    state.view = 'viewer'; state.lec = lecNo; state.slide = slideIdx; state.cueIdx = -1;
    var L = lecOf(lecNo);
    document.title = '제' + L.no + '강 ' + L.title + ' — AI 마케팅 자동화 시스템';
    app.innerHTML = viewerShell(L);
    attachViewerEvents(L);
    refreshSideState();
    applySlide(slideIdx, false, false);
    setSpeed(state.speed);
    syncPlayUI();
    applyCcUI();
    updateFsUI();
  }

  function attachViewerEvents(L) {
    var stage = document.getElementById('stage');
    stage.addEventListener('click', togglePlay);
    stage.addEventListener('keydown', function (e) { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); togglePlay(); } });
    document.getElementById('btn-play').addEventListener('click', togglePlay);
    document.getElementById('btn-prev').addEventListener('click', function () { if (state.slide > 0) applySlide(state.slide - 1, state.playing); });
    document.getElementById('btn-next').addEventListener('click', function () { if (state.slide < L.slides.length - 1) applySlide(state.slide + 1, state.playing); });
    document.getElementById('btn-again').addEventListener('click', function () { audio.currentTime = 0; state.cueIdx = -1; if (audio.paused) playAudio(); });
    document.getElementById('btn-fs').addEventListener('click', toggleFullscreen);
    document.getElementById('btn-fs-corner').addEventListener('click', function (e) { e.stopPropagation(); enterFullscreen(); });
    document.getElementById('btn-cc').addEventListener('click', toggleCc);
    var speeds = document.querySelectorAll('.ctl.speed');
    for (var i = 0; i < speeds.length; i++) {
      speeds[i].addEventListener('click', function () { setSpeed(parseFloat(this.dataset.speed)); });
    }
    var seek = document.getElementById('slide-seek');
    seek.addEventListener('input', function () { state.dragging = true; var v = parseFloat(seek.value); document.getElementById('sl-cur').textContent = fmt(v); });
    seek.addEventListener('change', function () { state.dragging = false; audio.currentTime = parseFloat(seek.value); });
    var listEl = document.getElementById('side-list');
    listEl.addEventListener('click', function (e) {
      var btn = e.target.closest('.sl-item'); if (!btn) return;
      var i = parseInt(btn.dataset.i, 10);
      if (i === state.slide) { togglePlay(); return; }
      applySlide(i, state.playing);
    });
  }

  function applySlide(i, autoplay) {
    var L = lecOf(state.lec);
    i = Math.max(0, Math.min(L.slides.length - 1, i));
    var prevPlaying = autoplay === undefined ? state.playing : autoplay;
    state.slide = i; state.cueIdx = -1;
    var sl = L.slides[i];
    // stage
    var img = document.getElementById('stage-img');
    img.src = sl.src; img.alt = '제' + L.no + '강 ' + (i + 1) + '장 — ' + sl.nav;
    document.getElementById('stage-count').textContent = (i + 1) + ' / ' + L.slides.length;
    var fsCount = document.getElementById('fs-count');
    if (fsCount) fsCount.textContent = (i + 1) + ' / ' + L.slides.length;
    document.getElementById('btn-prev').disabled = i === 0;
    document.getElementById('btn-next').disabled = i === L.slides.length - 1;
    // cue first
    setCue(sl.cues[0]);
    // seek
    var seek = document.getElementById('slide-seek');
    seek.max = sl.duration; seek.value = 0;
    document.getElementById('sl-cur').textContent = '0:00';
    document.getElementById('sl-dur').textContent = fmt(sl.duration);
    // now / next
    document.getElementById('now-now').innerHTML = '지금 · <b>' + esc(sl.nav) + '</b>';
    var nxt = L.slides[i + 1];
    document.getElementById('now-next').textContent = nxt ? ('다음 · ' + nxt.nav) : '마지막 장입니다';
    // audio
    audio.pause();
    audio.src = sl.audio;
    audio.load();
    audio.playbackRate = state.speed;
    state.playing = false; syncPlayUI();
    // preload next image
    if (nxt) { var im = new Image(); im.src = nxt.src; }
    // side list
    var items = document.querySelectorAll('#side-list .sl-item');
    for (var k = 0; k < items.length; k++) items[k].classList.toggle('active', k === i);
    refreshSideState();
    var active = document.querySelector('#side-list .sl-item.active');
    if (active && active.scrollIntoView) try { active.scrollIntoView({ block: 'nearest' }); } catch (e) {}
    // store last
    store.last = { lec: state.lec, slide: i }; saveStore();
    // url
    try { history.replaceState(null, '', '#/lec' + state.lec + '/' + (i + 1)); } catch (e) {}
    // hide done banner on manual jump
    var b = document.getElementById('done-banner'); if (b && !(i === L.slides.length - 1 && prevPlaying === false && false)) b.classList.remove('show');
    var fdone = document.getElementById('fs-done'); if (fdone) fdone.classList.remove('show');
    if (prevPlaying) { playAudio(); }
  }

  function refreshSideState() {
    var L = lecOf(state.lec); var d = store.done[String(state.lec)] || {};
    var items = document.querySelectorAll('#side-list .sl-item');
    for (var k = 0; k < items.length; k++) {
      var sid = L.slides[k].id;
      items[k].classList.toggle('done', !!d[sid]);
      var old = items[k].querySelector('.ok');
      if (d[sid] && !old) { var sp = document.createElement('span'); sp.className = 'ok'; sp.textContent = '✓'; items[k].insertBefore(sp, items[k].querySelector('.dur')); }
      if (!d[sid] && old) old.remove();
    }
    var n = doneCount(state.lec);
    var sd = document.getElementById('side-done'); if (sd) sd.textContent = n;
    var sb = document.getElementById('side-bar'); if (sb) sb.style.width = Math.round(n / L.slides.length * 100) + '%';
  }

  /* ---------- keyboard ---------- */
  document.addEventListener('keydown', function (e) {
    // Esc: 전체 화면 종료 (네이티브 전체 화면은 브라우저가 먼저 처리할 수도 있음)
    if (e.key === 'Escape' && fs.active) { e.preventDefault(); exitFullscreen(); return; }
    if (state.view !== 'viewer') return;
    var t = (e.target && e.target.tagName) || '';
    if (t === 'INPUT' || t === 'TEXTAREA' || t === 'SELECT') return;
    if ((e.key === 'f' || e.key === 'F') && !e.ctrlKey && !e.metaKey && !e.altKey) {
      e.preventDefault(); toggleFullscreen(); return;
    }
    if (e.key === ' ' || e.code === 'Space') {
      if (t === 'BUTTON' || t === 'A') return; // let buttons handle their own space
      e.preventDefault(); togglePlay();
    } else if (e.key === 'ArrowRight') {
      var L = lecOf(state.lec); if (state.slide < L.slides.length - 1) applySlide(state.slide + 1, state.playing);
    } else if (e.key === 'ArrowLeft') {
      if (state.slide > 0) applySlide(state.slide - 1, state.playing);
    }
  });

  /* ---------- boot ---------- */
  route();
})();
