#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""KAIST 최명재 교수 · AI 마케팅 자동화 시스템 — 36장 슬라이드 HTML 생성 & PNG 렌더."""
import os, sys, json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
from scripts_data import LECTURES

OUT_HTML = HERE / "slides_html"
OUT_PNG = ROOT / "slides"
for d in (OUT_HTML, OUT_PNG):
    d.mkdir(parents=True, exist_ok=True)

LEC_SHORT = {
    1: "전체 구조와 클로드 세팅",
    2: "시장조사·기획·제작·발행 실전",
    3: "성과 분석·아침 브리핑·3단계 도입",
}
LOGO = "../../assets/kaist-logo.png"


def ring_svg():
    return '''
<svg viewBox="0 0 340 340" style="width:100%; max-width:400px; height:auto; display:block;">
  <defs>
    <marker id="cvArrow" viewBox="0 0 10 10" refX="7.5" refY="5" markerWidth="5.5" markerHeight="5.5" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#7fb3ff"/>
    </marker>
    <radialGradient id="cvCenter" cx="50%" cy="38%" r="72%">
      <stop offset="0%" stop-color="#1f4fb4"/>
      <stop offset="100%" stop-color="#0a2158"/>
    </radialGradient>
  </defs>
  <circle cx="170" cy="170" r="118" fill="none" stroke="rgba(170,205,255,0.26)" stroke-width="1.4"/>
  <circle cx="170" cy="170" r="96" fill="none" stroke="rgba(170,205,255,0.12)" stroke-width="1"/>
  <g fill="none" stroke="#4f8cff" stroke-width="5.2" stroke-linecap="round" marker-end="url(#cvArrow)">
    <path d="M 210.4 59.1 A 118 118 0 0 1 245.8 79.6"/>
    <path d="M 286.2 149.5 A 118 118 0 0 1 286.2 190.5"/>
    <path d="M 245.8 260.4 A 118 118 0 0 1 210.4 280.9"/>
    <path d="M 129.6 280.9 A 118 118 0 0 1 94.2 260.4"/>
    <path d="M 53.8 190.5 A 118 118 0 0 1 53.8 149.5"/>
    <path d="M 94.2 79.6 A 118 118 0 0 1 129.6 59.1"/>
  </g>
  <g font-family="Pretendard Variable" font-weight="900" font-size="15" text-anchor="middle" fill="#fff">
    <circle cx="170" cy="52"  r="18" fill="#2f7fe0" stroke="#bcd8ff" stroke-width="2.4"/><text x="170" y="57.8">1</text>
    <circle cx="272" cy="111" r="18" fill="#2f7fe0" stroke="#bcd8ff" stroke-width="2.4"/><text x="272" y="116.8">2</text>
    <circle cx="272" cy="229" r="18" fill="#2f7fe0" stroke="#bcd8ff" stroke-width="2.4"/><text x="272" y="234.8">3</text>
    <circle cx="170" cy="288" r="18" fill="#e11d48" stroke="#ffc1cd" stroke-width="2.4"/><text x="170" y="293.8">4</text>
    <circle cx="68"  cy="229" r="18" fill="#2f7fe0" stroke="#bcd8ff" stroke-width="2.4"/><text x="68" y="234.8">5</text>
    <circle cx="68"  cy="111" r="18" fill="#2f7fe0" stroke="#bcd8ff" stroke-width="2.4"/><text x="68" y="116.8">6</text>
  </g>
  <circle cx="170" cy="170" r="66" fill="url(#cvCenter)" stroke="#4f8cff" stroke-width="2"/>
  <g font-family="Pretendard Variable" text-anchor="middle" fill="#fff">
    <text x="170" y="151" font-size="12.5" font-weight="700" fill="#9dc0ff" letter-spacing="1">HUMAN GATE</text>
    <text x="170" y="177" font-size="20" font-weight="900">대표 승인</text>
    <text x="170" y="199" font-size="12" font-weight="600" fill="#bfd5fb">발행은 사람 손으로</text>
  </g>
  <g font-family="Pretendard Variable" font-size="12.5" font-weight="700" fill="#d6e6ff" text-anchor="middle">
    <text x="170" y="22">1 시장 조사</text>
    <text x="312" y="108" text-anchor="start" dx="-6">2 기획</text>
    <text x="312" y="236" text-anchor="start" dx="-6">3 제작</text>
    <text x="170" y="330">4 승인·발행</text>
    <text x="28" y="236" text-anchor="end" dx="6">5 분석</text>
    <text x="28" y="108" text-anchor="end" dx="6">6 환류</text>
  </g>
</svg>'''


def cover(lec):
    no = lec["no"]
    caption = {
        1: ("6단계 순환 루프", "한 바퀴 돌면 다음 주가 바뀐다"),
        2: ("3 제작 → 대표 승인 → 4 발행", "승인된 것만 제작, Buffer에는 Draft로만"),
        3: ("5 분석 → 6 다음 주 환류", "이번 주 성과가 다음 주 캘린더로 자동 환류"),
    }[no]
    series = []
    for L in LECTURES:
        on = " on" if L["no"] == no else ""
        desc = {1: "전체 구조와 클로드 세팅 · 6단계 루프 · 승인 게이트 · CLAUDE.md",
                2: "시장조사·기획·제작·발행 실전 · P-01~P-05 · Pixverse · ElevenLabs · Buffer",
                3: "성과 분석·아침 브리핑·3단계 도입 · P-06 · P-07 · 커넥터 · 3→7→36"}[L["no"]]
        series.append(f'<div class="s{on}"><b>{L["no"]}</b>{desc}</div>')
    return f'''
<div class="slide cover">
  <div class="cv-wrap">
    <div class="cv-left">
      <img class="cv-logo" src="{LOGO}" alt="KAIST">
      <div class="cv-kicker">KAIST 창업원 · AI 마케팅 자동화 시스템</div>
      <h1 class="cv-h1">혼자서<br>마케팅 팀 굴리는<br><em>AI 에이전트</em></h1>
      <div class="cv-rule"></div>
      <p class="cv-sub">Claude Code · Pixverse · ElevenLabs 기반<br>1인 마케팅 전략·실행 실전 강의</p>
      <div class="cv-lecture">제{no}강 <span>{lec["title"]}</span></div>
      <div class="cv-series">{''.join(series)}</div>
      <div class="cv-bottom"><b>KAIST 최명재 교수</b> · KAIST 창업원 · 2026.12.26 기준 · 3강 × 12장 · AI 마케팅 자동화 시스템</div>
    </div>
    <div class="cv-right">
      <div class="cv-right-inner">
        {ring_svg()}
        <div class="cv-right-cap">{caption[0]}<small>{caption[1]}</small></div>
      </div>
    </div>
  </div>
</div>'''


def page(lec_no, sid, kicker, title, body, lead=None, extra_style=""):
    no = int(sid[1:])
    dots = "".join('<i class="on"></i>' if i == no else '<i></i>' for i in range(1, 13))
    lead_html = f'<p class="s-lead">{lead}</p>' if lead else ""
    return f'''
<div class="slide" id="{sid}">
  {extra_style}
  <div class="s-head">
    <div class="left">
      <div class="s-kicker">{kicker}</div>
      <h1 class="s-title">{title}</h1>
      {lead_html}
    </div>
    <div class="s-right">
      <img src="{LOGO}" alt="KAIST">
      <div class="s-chip-lecture">제{lec_no}강 <span>{LEC_SHORT[lec_no]}</span></div>
    </div>
  </div>
  <div class="s-body">
    {body}
  </div>
  <div class="s-foot">
    <span><b>KAIST 창업원</b> · AI 마케팅 자동화 시스템 — 혼자서 마케팅 팀 굴리는 AI 에이전트</span>
    <span style="display:flex;align-items:center"><span class="dots">{dots}</span>KAIST 최명재 교수 · 제{lec_no}강 {no:02d} / 12</span>
  </div>
</div>'''


def pnum(n, cls=""):
    return f'<span class="numball {cls}">{n}</span>'


def chip(t, c="blue"):
    return f'<span class="chip {c}">{t}</span>'


# =====================================================================
# 제1강 슬라이드
# =====================================================================
def l1_s02():
    body = '''
<div class="grid3" style="margin-top:4px;">
  <div class="card red">
    <h3>혼자 감당하던 5가지 역할</h3>
    <p style="margin-bottom:8px;">1인 사업자·작은 팀의 대표는 마케팅 팀 전체를 혼자 합니다.</p>
    <div style="display:flex; flex-wrap:wrap; gap:6px;">
      <span class="chip red">마케팅 담당자</span><span class="chip red">작가</span><span class="chip red">디자이너</span><span class="chip red">편집자</span><span class="chip red">분석가</span>
    </div>
    <p style="margin-top:10px;">시간은 없고, 꾸준함은 떨어지고, <b>“무슨 콘텐츠를 올릴까”</b> 고민에 하루가 다 갑니다.</p>
  </div>
  <div class="card blue">
    <h3><span style="color:#0066CC;">AI</span>가 실행을 맡는다</h3>
    <p style="margin-bottom:8px;">조사 · 기획 · 초안 · 제작 · 분석 — 실무는 AI 에이전트가 맡습니다.</p>
    <div style="display:flex; flex-direction:column; gap:5px;">
      <div class="stepcard" style="padding:7px 10px;"><span class="numball" style="width:24px;height:24px;font-size:13px;">1</span><p style="font-size:14px;"><b>조사·기획</b> — P-01 ~ P-03</p></div>
      <div class="stepcard" style="padding:7px 10px;"><span class="numball" style="width:24px;height:24px;font-size:13px;">2</span><p style="font-size:14px;"><b>제작·발행</b> — P-04 · P-05</p></div>
      <div class="stepcard" style="padding:7px 10px;"><span class="numball" style="width:24px;height:24px;font-size:13px;">3</span><p style="font-size:14px;"><b>분석·브리핑</b> — P-06 · P-07</p></div>
    </div>
  </div>
  <div class="card">
    <h3>대표는 <span style="color:#D81E3F;">3가지만</span> 결정한다</h3>
    <p style="margin-bottom:8px;">자동 발행은 금지. 사람은 마지막 관문만 쥡니다.</p>
    <div style="display:flex; flex-direction:column; gap:7px;">
      <div class="card soft" style="padding:8px 12px;"><b style="color:#004191;">방향</b> — 무엇을 말할지</div>
      <div class="card soft" style="padding:8px 12px;"><b style="color:#004191;">예산</b> — 이번 주 실험 1개</div>
      <div class="card red" style="padding:8px 12px;"><b style="color:#a30f2c;">승인</b> — 초안을 O / X로만 판단</div>
    </div>
  </div>
</div>
<div class="callout gate" style="margin-top:16px; align-items:center;">
  <span class="ct">원칙</span>
  <div style="font-size:19px; font-weight:800; color:#5c0a1b; line-height:1.4;">“실행은 AI에게 맡기고, 저는 브랜드 방향과 예산 결정에만 집중합니다.”</div>
</div>
<div class="tiny" style="margin-top:10px;">* 이 설명서의 기본 원칙 · 실행은 AI에게, 승인과 방향 결정은 대표가 직접</div>'''
    return page(1, "s02", "WHY NOW · 왜 지금인가", "왜 지금, 혼자서 마케팅 팀을 굴리는가",
                body, lead="실행은 AI에게, <b>승인과 방향·예산 결정은 대표가</b>. 이 한 문장이 오늘 만들 시스템의 전부입니다.")


def l1_s03():
    svg = '''
<svg viewBox="0 0 1080 560" style="width:100%; height:496px; display:block;" xmlns="http://www.w3.org/2000/svg">
  <defs>
    <filter id="boxShadow" x="-10%" y="-10%" width="120%" height="130%">
      <feDropShadow dx="0" dy="3" stdDeviation="4" flood-color="#0f2a5c" flood-opacity="0.13"/>
    </filter>
    <marker id="arrBlue" viewBox="0 0 10 10" refX="6.2" refY="5" markerWidth="4.6" markerHeight="4.6" orient="auto-start-reverse">
      <path d="M0,0 L10,5 L0,10 z" fill="#0066CC"/>
    </marker>
    <linearGradient id="blueBox" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#ffffff"/><stop offset="100%" stop-color="#EBF2FB"/>
    </linearGradient>
    <linearGradient id="gateBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#fff3f5"/><stop offset="100%" stop-color="#ffe7ec"/>
    </linearGradient>
    <linearGradient id="fbBg" x1="0" y1="0" x2="0" y2="1">
      <stop offset="0%" stop-color="#eef4ff"/><stop offset="100%" stop-color="#dce9ff"/>
    </linearGradient>
  </defs>
  <g stroke="#0066CC" stroke-width="7" fill="none" stroke-linecap="round">
    <line x1="326" y1="81" x2="376" y2="81" marker-end="url(#arrBlue)"/>
    <line x1="701" y1="81" x2="751" y2="81" marker-end="url(#arrBlue)"/>
    <line x1="915" y1="158" x2="915" y2="198" marker-end="url(#arrBlue)"/>
    <line x1="915" y1="354" x2="915" y2="396" marker-end="url(#arrBlue)"/>
    <line x1="754" y1="479" x2="704" y2="479" marker-end="url(#arrBlue)"/>
    <line x1="379" y1="479" x2="329" y2="479" marker-end="url(#arrBlue)"/>
    <line x1="165" y1="402" x2="165" y2="356" marker-end="url(#arrBlue)"/>
    <line x1="165" y1="202" x2="165" y2="162" marker-end="url(#arrBlue)"/>
  </g>
  <g filter="url(#boxShadow)"><rect x="10" y="6" width="316" height="150" rx="18" fill="url(#blueBox)" stroke="#bfd0e9" stroke-width="2.2"/></g>
  <circle cx="48" cy="48" r="23" fill="#004191"/><text x="48" y="56.5" text-anchor="middle" font-size="25" font-weight="900" fill="#fff">1</text>
  <text x="82" y="38" font-size="13.5" font-weight="800" fill="#0066CC" letter-spacing="1.2">STEP 1 · 매주 월요일</text>
  <text x="82" y="71" font-size="25" font-weight="900" fill="#0a1c4a">시장 조사</text>
  <text x="24" y="109" font-size="16" font-weight="600" fill="#3d4f6c">트렌드 · 경쟁사 · 고객 관심사 수집</text>
  <text x="24" y="135" font-size="14" fill="#7c8ba3">market-researcher · 웹 검색 · P-01</text>

  <g filter="url(#boxShadow)"><rect x="382" y="6" width="316" height="150" rx="18" fill="url(#blueBox)" stroke="#bfd0e9" stroke-width="2.2"/></g>
  <circle cx="420" cy="48" r="23" fill="#004191"/><text x="420" y="56.5" text-anchor="middle" font-size="25" font-weight="900" fill="#fff">2</text>
  <text x="454" y="38" font-size="13.5" font-weight="800" fill="#0066CC" letter-spacing="1.2">STEP 2 · 매주 월요일</text>
  <text x="454" y="71" font-size="25" font-weight="900" fill="#0a1c4a">콘텐츠 기획</text>
  <text x="396" y="109" font-size="16" font-weight="600" fill="#3d4f6c">주간 캘린더 · 카피 · 이메일 초안</text>
  <text x="396" y="135" font-size="14" fill="#7c8ba3">content-planner · copywriter · P-02·P-03</text>

  <g filter="url(#boxShadow)"><rect x="754" y="6" width="316" height="150" rx="18" fill="url(#blueBox)" stroke="#bfd0e9" stroke-width="2.2"/></g>
  <circle cx="792" cy="48" r="23" fill="#004191"/><text x="792" y="56.5" text-anchor="middle" font-size="25" font-weight="900" fill="#fff">3</text>
  <text x="826" y="38" font-size="13.5" font-weight="800" fill="#0066CC" letter-spacing="1.2">STEP 3 · 승인된 것만</text>
  <text x="826" y="71" font-size="25" font-weight="900" fill="#0a1c4a">제작</text>
  <text x="768" y="109" font-size="16" font-weight="600" fill="#3d4f6c">이미지 · 영상 + 보이스오버</text>
  <text x="768" y="135" font-size="14" fill="#7c8ba3">Pixverse · ElevenLabs · P-04</text>

  <rect x="448" y="204" width="622" height="148" rx="18" fill="url(#gateBg)" stroke="#e11d48" stroke-width="2.8"/>
  <circle cx="497" cy="278" r="27" fill="#e11d48"/>
  <rect x="492.5" y="261" width="9" height="22" rx="3.5" fill="#fff"/><circle cx="497" cy="292.5" r="5" fill="#fff"/>
  <text x="540" y="254" font-size="26" font-weight="900" fill="#a30f2c">대표 승인 게이트</text>
  <text x="742" y="254" font-size="14.5" font-weight="700" fill="#c2324f">발행 전 마지막 관문 · 자동 발행 금지</text>
  <text x="540" y="284" font-size="15" font-weight="600" fill="#7a1026">초안은 ‘Draft’로만 저장 → 대표가 확인 후 ‘발행’ 버튼을 직접 누른다</text>
  <g font-size="14" font-weight="800" fill="#a30f2c">
    <rect x="540" y="300" width="166" height="34" rx="17" fill="#fff" stroke="#f3b5c2" stroke-width="1.8"/><text x="623" y="323" text-anchor="middle">✓ 기획안 승인</text>
    <rect x="714" y="300" width="196" height="34" rx="17" fill="#fff" stroke="#f3b5c2" stroke-width="1.8"/><text x="812" y="323" text-anchor="middle">✓ 완성본 최종 승인</text>
    <rect x="918" y="300" width="134" height="34" rx="17" fill="#fff" stroke="#f3b5c2" stroke-width="1.8"/><text x="985" y="323" text-anchor="middle">✓ 예산 결정</text>
  </g>

  <g filter="url(#boxShadow)"><rect x="754" y="404" width="316" height="150" rx="18" fill="url(#blueBox)" stroke="#bfd0e9" stroke-width="2.2"/></g>
  <circle cx="792" cy="446" r="23" fill="#004191"/><text x="792" y="454.5" text-anchor="middle" font-size="25" font-weight="900" fill="#fff">4</text>
  <text x="826" y="436" font-size="13.5" font-weight="800" fill="#0066CC" letter-spacing="1.2">STEP 4 · 승인 직후</text>
  <text x="826" y="469" font-size="25" font-weight="900" fill="#0a1c4a">SNS 발행 · 댓글</text>
  <text x="768" y="507" font-size="16" font-weight="600" fill="#3d4f6c">예약 발행 + 내 말투 댓글 초안</text>
  <text x="768" y="533" font-size="14" fill="#7c8ba3">Buffer (초안→발행) · comment-manager · P-05</text>

  <g filter="url(#boxShadow)"><rect x="382" y="404" width="316" height="150" rx="18" fill="url(#blueBox)" stroke="#bfd0e9" stroke-width="2.2"/></g>
  <circle cx="420" cy="446" r="23" fill="#004191"/><text x="420" y="454.5" text-anchor="middle" font-size="25" font-weight="900" fill="#fff">5</text>
  <text x="454" y="436" font-size="13.5" font-weight="800" fill="#0066CC" letter-spacing="1.2">STEP 5 · 매주 금요일</text>
  <text x="454" y="469" font-size="25" font-weight="900" fill="#0a1c4a">성과 분석</text>
  <text x="396" y="507" font-size="16" font-weight="600" fill="#3d4f6c">문의 · 매출로 이어진 콘텐츠 찾기</text>
  <text x="396" y="533" font-size="14" fill="#7c8ba3">analyst · 주간 데이터 CSV · P-06</text>

  <g filter="url(#boxShadow)"><rect x="10" y="404" width="316" height="150" rx="18" fill="url(#blueBox)" stroke="#bfd0e9" stroke-width="2.2"/></g>
  <circle cx="48" cy="446" r="23" fill="#004191"/><text x="48" y="454.5" text-anchor="middle" font-size="25" font-weight="900" fill="#fff">6</text>
  <text x="82" y="436" font-size="13.5" font-weight="800" fill="#0066CC" letter-spacing="1.2">STEP 6 · 금요일 밤</text>
  <text x="82" y="469" font-size="25" font-weight="900" fill="#0a1c4a">다음 주로 환류</text>
  <text x="24" y="507" font-size="16" font-weight="600" fill="#3d4f6c">이긴 패턴을 다음 주 캘린더에 반영</text>
  <text x="24" y="533" font-size="14" fill="#7c8ba3">리포트 → 다시 STEP 1 · 2로</text>

  <rect x="10" y="204" width="404" height="148" rx="18" fill="url(#fbBg)" stroke="#7ea6f2" stroke-width="2.4" stroke-dasharray="9 6"/>
  <text x="32" y="240" font-size="21" font-weight="900" fill="#004191">환류 (Feedback Loop)</text>
  <text x="32" y="270" font-size="16" font-weight="700" fill="#27499c">이번 주 성과 → 다음 주 기획</text>
  <text x="32" y="298" font-size="14.2" fill="#5670a8">분석 리포트를 다음 기획 프롬프트가 먼저 읽는다</text>
  <text x="32" y="320" font-size="14.2" fill="#5670a8">엑셀로 다시 정리하지 않는다 — 파일로만 남긴다</text>
  <text x="32" y="341" font-size="12.5" font-weight="800" fill="#0066CC" letter-spacing="0.6">REAL-TIME LOOP · 매주 자동 반복</text>
</svg>'''
    body = f'''
<div style="display:flex; justify-content:center;">{svg}</div>
<div style="display:flex; gap:24px; justify-content:center; margin-top:2px; font-size:13.5px; color:#4d5d78;">
  <span><b style="color:#0066CC;">━▶ 파란 화살표</b> 다음 단계</span>
  <span><b style="color:#D81E3F;">▬ 빨간 상자</b> 사람이 결정하는 지점</span>
  <span><b style="color:#27499c;">┅ 점선 상자</b> 자동 환류 구간</span>
</div>'''
    return page(1, "s03", "BIG PICTURE · 전체 구조", "한눈에 보는 6단계 순환 루프 — 한 바퀴 돌면 다음 주가 바뀐다",
                body, lead="시장 조사 → 콘텐츠 기획 → <b>대표 승인</b> → 제작 → SNS 발행·댓글 → 성과 분석 → <b>다음 주 기획으로 환류</b>. 6단계가 매주 한 바퀴 돕니다.")


def l1_s04():
    rules = [
        ("1", "자동 발행 금지", "CLAUDE.md에 “발행·메일 발송·댓글 게시·결제는 대표 승인 전 금지”를 적어 둡니다.", "red"),
        ("2", "Buffer에는 Draft로만", "대표가 Buffer에서 확인한 뒤 <b>Schedule / Share</b> 버튼을 직접 누릅니다.", "red"),
        ("3", "댓글은 초안까지", "comment-manager는 답글 초안만 만들고, 게시는 대표가 합니다.", "red"),
        ("4", "도구 승인 창 확인", "Claude가 외부 도구를 쓸 때 뜨는 <b>Allow once / Always allow</b> 창을 읽고 허용합니다.", "red"),
    ]
    cards = "".join(
        f'''<div class="card" style="border-top:5px solid var(--red);">
  <div style="display:flex; gap:10px; align-items:center; margin-bottom:8px;"><span class="numball red">{n}</span><h3 style="margin:0; font-size:19px;">{t}</h3></div>
  <p>{d}</p></div>''' for n, t, d, _ in rules)
    body = f'''
<div class="grid4">{cards}</div>
<div class="row mt16" style="gap:16px;">
  <div class="callout gate" style="flex:1.05; flex-direction:column; gap:8px; padding:14px 18px;">
    <div style="display:flex; align-items:center; gap:10px;"><span class="ct">발행 전 4초 점검</span><b style="font-size:15px; color:#a30f2c;">이 네 가지만 대표가 확인하면 됩니다</b></div>
    <div style="display:flex; gap:8px; flex-wrap:wrap;">
      <span class="chip red" style="background:#fff; font-size:14px; padding:5px 12px;">☐ 사실·수치·날짜</span>
      <span class="chip red" style="background:#fff; font-size:14px; padding:5px 12px;">☐ 금칙어</span>
      <span class="chip red" style="background:#fff; font-size:14px; padding:5px 12px;">☐ 브랜드 톤</span>
      <span class="chip red" style="background:#fff; font-size:14px; padding:5px 12px;">☐ 링크·가격·CTA</span>
    </div>
  </div>
  <div class="card dark" style="flex:0.95; padding:14px 18px;">
    <div style="font-size:13px; color:#8fb3ea; font-weight:800; letter-spacing:0.08em;">HUMAN GATE · 사람이 결정하는 지점</div>
    <div style="font-size:23px; font-weight:900; color:#fff; margin-top:4px; line-height:1.3;">초안은 ‘Draft’로만 저장<br>→ 대표가 확인 후 ‘발행’을 직접 누른다</div>
  </div>
</div>
<div class="callout tip" style="margin-top:14px;">
  <span class="ct">세 겹 방어</span>
  <div><b>① CLAUDE.md 규칙</b> — 발행·메일·댓글 게시·결제는 대표 승인 전 실행 금지 &nbsp;·&nbsp; <b>② Buffer Draft 저장</b> — 게시 버튼은 사람이 &nbsp;·&nbsp; <b>③ 도구 승인 창</b> — 외부 도구 호출 전 직접 확인</div>
</div>'''
    return page(1, "s04", "HUMAN GATE · 대표 승인 게이트", "대표 승인 게이트 — 규칙 4가지, 발행은 사람 손으로",
                body, lead="승인 없이는 발행 없음. 이 게이트가 <b>자동 발행 사고를 막는 안전장치</b>입니다.")


def l1_s05():
    body = '''
<div class="row" style="align-items:stretch;">
  <div class="stepcard" style="flex:1;"><span class="numball">1</span><div><h4>아침 브리핑 확인 · <span style="color:#0066CC;">3분</span></h4><p>어제 성과 · 오늘 발행 예정 · <b>승인 대기 목록</b>을 3줄 요약으로 받습니다. (P-07)</p></div></div>
  <div class="arr">→</div>
  <div class="stepcard" style="flex:1; border-color:var(--red-line); background:var(--red-bg);"><span class="numball red">2</span><div><h4 style="color:#a30f2c;">승인 버튼 누르기 · <span style="color:#D81E3F;">2분</span></h4><p>초안을 O / X로만 판단. 고칠 곳은 말로 지시하면 Claude가 다시 씁니다.</p></div></div>
  <div class="arr">→</div>
  <div class="stepcard" style="flex:1; border-color:var(--amber-line); background:var(--amber-bg);"><span class="numball amber">3</span><div><h4 style="color:#8a4b00;">방향 · 예산 결정 · <span style="color:#a35c00;">주 1회</span></h4><p>이번 주 실험 1개와 예산만 결정. 실무·제작·분석은 AI가 합니다.</p></div></div>
</div>
<div style="display:flex; align-items:center; justify-content:space-between; margin:16px 0 6px 0;">
  <h2 style="margin:0; font-size:20px; font-weight:900; color:#0a1c4a;">6단계 한눈에 — 어디를 보고, 무엇을 누르나</h2>
  <span class="tiny">이 표가 이 설명서의 지도</span>
</div>
<table class="t">
  <tr><th style="width:150px;">단계</th><th>AI가 하는 일</th><th style="width:290px;">도구 · 에이전트</th><th class="c" style="width:136px;">프롬프트</th></tr>
  <tr><td><b>1 시장 조사</b></td><td>트렌드 · 경쟁사 · 고객 관심사 수집, 근거 링크 정리</td><td class="mono">Claude 웹 검색 · market-researcher</td><td class="c"><b>P-01</b></td></tr>
  <tr><td><b>2 콘텐츠 기획</b></td><td>페인포인트 정리 → 주간 캘린더 · 카피 · 이메일 초안</td><td class="mono">content-planner · copywriter</td><td class="c"><b>P-02 · P-03</b></td></tr>
  <tr class="gate"><td><b>★ 승인 게이트</b></td><td><b>초안 검토 후 O / X — 발행 전 최종 확인</b></td><td class="mono" style="color:#a30f2c;">대표 (사람) — 자동화하지 않음</td><td class="c">—</td></tr>
  <tr><td><b>3 제작</b></td><td>장면 프롬프트로 이미지 · 영상 생성, 나레이션 입히기</td><td class="mono">Pixverse · ElevenLabs</td><td class="c"><b>P-04</b></td></tr>
  <tr><td><b>4 발행 · 댓글</b></td><td>Draft 저장 → 승인 후 예약 발행, 내 말투 댓글 초안</td><td class="mono">Buffer MCP · comment-manager</td><td class="c"><b>P-05</b></td></tr>
  <tr><td><b>5 성과 분석</b></td><td>문의 · 매출로 이어진 콘텐츠와 패턴 찾기</td><td class="mono">analyst · CSV (SNS · CRM)</td><td class="c"><b>P-06</b></td></tr>
  <tr><td><b>6 환류</b></td><td>이긴 패턴을 다음 주 캘린더에 자동 반영</td><td class="mono">content-planner ← 리포트</td><td class="c"><b>P-06 → P-03</b></td></tr>
</table>'''
    return page(1, "s05", "DAILY 10 MIN · 대표의 하루", "대표의 하루 10분 루틴 — 프롬프트 7개가 마케팅 팀이다",
                body, lead="매일 아침 <b>3분 브리핑 → 2분 승인 → 주 1회 방향·예산</b>. 나머지 6단계는 프롬프트 P-01 ~ P-07이 굴립니다.")


def l1_s06():
    body = '''
<div class="grid3">
  <div class="card green" style="border-top:5px solid var(--green);">
    <div style="display:flex; align-items:center; gap:8px; margin-bottom:6px;"><span class="numball" style="background:var(--green); width:30px; height:30px; font-size:14px;">A</span><h3 style="margin:0;">claude.ai (웹)</h3></div>
    <span class="chip green">무료 가능</span>
    <p class="mt8">채팅 · <b>Projects</b> · <b>Connectors</b>. <b>1~2단계(조사·기획)</b>는 여기서도 충분히 가능합니다.</p>
    <div class="tiny mt8">주소: claude.ai</div>
  </div>
  <div class="card blue" style="border-top:5px solid var(--b6);">
    <div style="display:flex; align-items:center; gap:8px; margin-bottom:6px;"><span class="numball" style="width:30px; height:30px; font-size:14px;">B</span><h3 style="margin:0;">Claude 데스크톱 앱</h3></div>
    <span class="chip blue">Chat · Cowork · Code</span>
    <p class="mt8">앱 안의 <b>Code 탭</b>이 곧 Claude Code. 터미널 없이 폴더를 열어 작업합니다.</p>
    <div class="tiny mt8">왼쪽 사이드바 → Code 탭</div>
  </div>
  <div class="card" style="border:2px solid var(--b5); background:var(--b1); border-top:5px solid var(--b7);">
    <div style="display:flex; align-items:center; gap:8px; margin-bottom:6px;"><span class="numball red" style="width:30px; height:30px; font-size:14px;">C</span><h3 style="margin:0;">Claude Code (터미널 · VS Code)</h3></div>
    <span class="chip red">Pro 이상</span>
    <p class="mt8">폴더의 파일을 직접 읽고 쓰며 <b>에이전트 · 명령 · 커넥터</b>를 돌리는 자동화의 핵심입니다.</p>
    <div class="tiny mt8">cd marketing-ai → claude</div>
  </div>
</div>
<div class="callout warn mt16">
  <span class="ct">⚠ 시작 전 확인</span>
  <div><b>Claude Code는 무료(Free) 플랜에 포함되지 않습니다.</b> Pro(월 $20 · 연 결제 시 월 $17) 이상에서 사용 가능하며, 채팅과 Claude Code가 <b>같은 사용량 한도를 공유</b>합니다. 지금 Free 플랜이라면 ① Pro로 업그레이드하거나 ② 우선 <b>claude.ai 프로젝트 + 채팅</b>으로 1~2단계부터 시작하세요. (Free는 사용자 지정 커스텀 커넥터 1개 제한)</div>
</div>
<div class="grid3 mt16">
  <div class="card soft"><h3 style="font-size:16px;">① 화면을 먼저 익힌다</h3><p style="font-size:14px;">오늘 1~2시간은 <b>버튼 위치</b>를 눈에 익히는 데 씁니다.</p></div>
  <div class="card soft"><h3 style="font-size:16px;">② 도구가 없어도 시작</h3><p style="font-size:14px;">1~2단계(조사·기획)는 <b>웹 채팅만으로</b> 오늘 바로 시작할 수 있습니다.</p></div>
  <div class="card soft"><h3 style="font-size:16px;">③ 자동화는 터미널부터</h3><p style="font-size:14px;">3단계 제작·발행은 <b>Claude Code(Pro)</b>에서 본격적으로 굴러갑니다.</p></div>
</div>'''
    return page(1, "s06", "START HERE · 화면 · 버튼 지도", "클로드 어디서 시작하나 — 3가지 선택지 비교",
                body, lead="claude.ai 웹 · Claude 데스크톱 앱 Code 탭 · Claude Code 터미널. <b>오늘 나에게 맞는 시작점</b>을 고릅니다.")


def l1_s07():
    body = f'''
<div class="win">
  <div class="win-bar"><span class="wd r"></span><span class="wd y"></span><span class="wd g"></span><span class="url">claude.ai/projects</span></div>
  <div class="cw">
    <div class="cw-side">
      <div class="cw-new">＋ New chat</div>
      <div class="cw-nav hl">Projects <span class="pin">1</span></div>
      <div class="cw-nav hl" style="margin-top:2px;">Customize <span class="pin">4</span></div>
      <div class="cw-nav dim">Recents</div>
      <div class="cw-nav dim">GitHub · Drive …</div>
    </div>
    <div class="cw-main">
      <div class="cw-top">
        <div class="cw-title">Projects <span class="crumb">/ marketing-ai</span></div>
        <div class="cw-btn">＋ New Project <span class="pin">2</span></div>
      </div>
      <div class="cw-panel">
        <div class="cw-chat">
          <div class="cw-bubble"><b style="color:#004191;">마케팅-AI</b> — 이 프로젝트의 모든 대화에 브랜드 규칙이 적용됩니다.<br><span style="color:#7c8ba3;">예: “이번 주 콘텐츠 캘린더 짜 줘”</span></div>
          <div class="cw-input"><span class="cw-plus">＋</span><span class="pin">5</span> 메시지 입력… &nbsp;<span style="margin-left:auto; color:#0d7a4b; font-weight:800;">Connectors ON</span></div>
        </div>
        <div class="cw-right">
          <div class="cw-rbox hl"><b>Instructions</b> <span class="pin">3</span><br><span style="color:#4d5d78;">Set project instructions → 브랜드 규칙 붙여 넣기 → <b>Save instructions</b></span></div>
          <div class="cw-rbox hl"><b>프로젝트 지식 (Files)</b> ＋<br><span style="color:#4d5d78;">CLAUDE.md · 브랜드 자료 · 지난 콘텐츠 업로드</span></div>
        </div>
      </div>
    </div>
  </div>
</div>
<div class="grid3 mt16" style="gap:10px 20px;">
  <div class="legend"><span class="pin">1</span><div>왼쪽 사이드바 <b>Projects</b> (또는 <span class="k">claude.ai/projects</span>) → 프로젝트 목록</div></div>
  <div class="legend"><span class="pin">2</span><div>오른쪽 위 <b>＋ New Project</b> → 이름 입력 (예: <span class="k">marketing-ai</span>) → 만들기</div></div>
  <div class="legend"><span class="pin">3</span><div>프로젝트 화면의 <b>Instructions</b>에 브랜드 규칙 → <b>Save instructions</b>. 오른쪽 <b>＋</b>로 지식 파일 업로드</div></div>
  <div class="legend"><span class="pin">4</span><div>사이드바 <b>Customize → Connectors</b> (<span class="k">claude.ai/customize/connectors</span>) → <b>Add</b> → <b>Add custom connector</b></div></div>
  <div class="legend"><span class="pin">5</span><div>대화에서는 입력창 <b>＋ → Connectors</b> 토글을 켜야 그 대화에서 도구를 씁니다</div></div>
  <div class="legend"><span class="chip slate" style="width:22px; height:22px; border-radius:50%; padding:0; text-align:center; line-height:22px; font-size:12px;">i</span><div>기본값은 <b>Settings → Capabilities → Connectors in new chats</b>에서 변경</div></div>
</div>'''
    return page(1, "s07", "UI MAP · A. claude.ai 웹", "claude.ai 웹 — 프로젝트 만들고, 커넥터 연결하기",
                body, lead="브라우저 주소 <b>claude.ai</b> — 프로젝트 생성 → Instructions(브랜드 규칙) → Connectors → 대화에서 토글 ON")


def l1_s08():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.02;">
    <div style="display:flex; align-items:center; gap:8px; margin-bottom:8px;"><span class="chip solid">B</span><b style="font-size:17px; color:#0a1c4a;">Claude 데스크톱 앱 — Code 탭</b></div>
    <div class="win">
      <div class="win-bar"><span class="wd r"></span><span class="wd y"></span><span class="wd g"></span><span class="wtitle">Claude Desktop</span></div>
      <div class="dw">
        <div class="dw-side">
          <div class="dw-item soft">Chat</div>
          <div class="dw-item soft">Cowork</div>
          <div class="dw-item active">Code <span class="pin">1</span></div>
          <div class="dw-item soft" style="margin-top:4px;">＋ New session</div>
          <div class="dw-item soft">Projects</div>
          <div class="dw-item soft">Customize</div>
        </div>
        <div class="dw-main">
          <div class="dw-hint">새 세션 — 폴더와 권한 모드를 고른 뒤<br>아래에 작업을 입력합니다</div>
          <div class="dw-prompt">
            <div class="dw-ph">무엇을 도와드릴까요? — 예: “CLAUDE.md 읽고 이번 주 캘린더 짜 줘”</div>
            <div class="dw-ctlrow">
              <span class="dw-ctl hl">▸ marketing-ai ▾ <span class="pin">2</span></span>
              <span class="dw-ctl">Local ▾</span>
              <span class="dw-ctl hl">Manual ▾ <span class="pin">3</span></span>
              <span class="dw-ctl hl" style="margin-left:auto;">＋ <span class="pin">4</span></span>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="grid2 mt12" style="gap:7px 14px;">
      <div class="legend"><span class="pin">1</span><div><b>Code 탭</b> = Claude Code (한 앱에 Chat · Cowork · Code)</div></div>
      <div class="legend"><span class="pin">2</span><div><b>폴더 선택</b> → Open a folder → <span class="k">marketing-ai</span></div></div>
      <div class="legend"><span class="pin">3</span><div><b>권한 모드</b> — 처음엔 <b>Manual</b>(바꿀 때마다 확인) · <b>Plan</b>(계획 먼저) 추천</div></div>
      <div class="legend"><span class="pin">4</span><div>입력창 <b>＋</b> → Connectors · Skills · 파일 첨부</div></div>
    </div>
  </div>
  <div class="col" style="flex:1.08;">
    <div style="display:flex; align-items:center; gap:8px; margin-bottom:8px;"><span class="chip solid" style="background:var(--red); border-color:var(--red);">C</span><b style="font-size:17px; color:#0a1c4a;">Claude Code 터미널 — 설치 3줄, 실행 3줄</b></div>
    <div class="code dark" style="font-size:13.5px; line-height:1.62; padding:12px 14px;"><span class="p">①</span> <span class="dim">설치 — Windows PowerShell</span>
   <span class="c">irm https://claude.ai/install.ps1 | iex</span>
<span class="dim">   macOS / Linux / WSL</span>
   <span class="c">curl -fsSL https://claude.ai/install.sh | bash</span>
   <span class="dim">확인: claude --version · 문제: claude doctor</span>

<span class="p">②</span> <span class="dim">폴더로 이동해서 실행</span>
   <span class="c">cd marketing-ai</span>
   <span class="c">claude</span>   <span class="dim">← 첫 실행 시 브라우저 로그인</span>

<span class="p">③</span> <span class="dim">첫 세션에서 꼭 쳐 보는 명령</span>
   <span class="c">/init</span>         <span class="dim">CLAUDE.md 초안 생성</span>
   <span class="c">/mcp</span>          <span class="dim">커넥터(MCP) 연결·인증</span>
   <span class="c">/permissions</span>  <span class="dim">승인 규칙 확인</span></div>
    <div class="callout tip mt12" style="padding:10px 14px; font-size:14px;">
      <span class="ct">VS Code</span>
      <div>Extensions에서 <b>“Claude Code”</b> 설치 → 채팅 패널에서 <b>Claude.ai subscription</b>으로 로그인. <span style="font-family:var(--mono); font-size:12.5px; color:#004191;">Ctrl/Cmd+Shift+P → Claude Code: Open Walkthrough</span></div>
    </div>
  </div>
</div>
<div class="tiny mt12">* 화면 명칭은 2026-12-26 기준 Anthropic 공식 문서(claude.com/docs/connectors · code.claude.com/docs/desktop · /commands)에서 확인한 값입니다. 앱 버전에 따라 Customize 대신 Plugins로 보일 수 있습니다.</div>'''
    return page(1, "s08", "UI MAP · B. 데스크톱 Code 탭 · C. 터미널", "데스크톱 Code 탭과 터미널 — 설치 3줄, 실행 3줄",
                body, lead="터미널 없이 <b>Code 탭 → Open a folder</b>로 시작하거나, 터미널에서 <b>cd marketing-ai → claude</b>")


def l1_s09():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.06;">
    <div class="code light" style="font-size:13.4px; line-height:1.5; padding:10px 16px;"><span class="hl">marketing-ai/</span>
├── <span class="hl">CLAUDE.md</span>                 <span class="cm">← 브랜드 헌법 (매 세션 자동)</span>
├── <span class="hl">.claude/</span>
│   ├── agents/               <span class="cm">← 역할별 서브에이전트 7종</span>
│   │   ├── market-researcher.md
│   │   ├── content-planner.md
│   │   ├── copywriter.md
│   │   ├── script-writer.md
│   │   ├── comment-manager.md
│   │   ├── analyst.md
│   │   └── briefer.md
│   └── commands/             <span class="cm">← /이름 반복 명령 4종</span>
│       ├── research.md        <span class="cm">→ /research</span>
│       ├── weekly-plan.md     <span class="cm">→ /weekly-plan</span>
│       ├── morning-brief.md   <span class="cm">→ /morning-brief</span>
│       └── analyze-week.md    <span class="cm">→ /analyze-week</span>
├── research/                 <span class="cm">← STEP 1 조사 결과 (.md)</span>
├── calendar/                 <span class="cm">← STEP 2 주간 콘텐츠 캘린더</span>
├── drafts/                   <span class="cm">← 카피 · 스크립트 · 초안</span>
├── data/                     <span class="cm">← STEP 5 성과 CSV · CRM</span>
└── reports/                  <span class="cm">← 주간 성과 리포트</span></div>
    <div class="tiny mt8">※ 최신 방식인 <span style="font-family:var(--mono);">.claude/skills/&lt;이름&gt;/SKILL.md</span> 도 <span style="font-family:var(--mono);">/이름</span> 으로 호출됩니다 (기존 <span style="font-family:var(--mono);">commands/</span> 도 작동).</div>
  </div>
  <div class="col" style="flex:0.94; display:flex; flex-direction:column; gap:10px;">
    <div class="stepcard"><span class="numball">1</span><div><h4>폴더 하나 만들기</h4><p>문서 폴더 등에 <b>marketing-ai</b> 생성. 그 폴더에서 Claude Code를 엽니다 — <b>이 폴더가 곧 마케팅팀의 사무실</b>.</p></div></div>
    <div class="stepcard"><span class="numball">2</span><div><h4>CLAUDE.md 작성</h4><p>Claude가 <b>매 세션 자동으로 읽는</b> 규칙 파일. 타깃·말투·금칙어·<b>승인 규칙</b>을 적습니다.</p></div></div>
    <div class="stepcard"><span class="numball">3</span><div><h4>에이전트 파일 추가</h4><p><b>.claude/agents/</b> 에 역할별 서브에이전트 7종. <b>오늘은 3개만</b> 만들고 주차별로 추가합니다.</p></div></div>
    <div class="stepcard"><span class="numball">4</span><div><h4>반복 명령 만들기</h4><p><b>.claude/commands/</b> 에 반복 업무를 저장해 <b>/research · /weekly-plan</b> 처럼 한 단어로 부릅니다.</p></div></div>
    <div class="callout tip" style="padding:10px 14px; font-size:13.5px;">
      <span class="ct">핵심</span><div>전략은 거창한 문서가 아니라 <b>폴더 하나 + 규칙 파일 하나</b>입니다. 이 폴더에서 <b>claude</b> 한 번 치면 나머지 6단계가 굴러갑니다.</div>
    </div>
  </div>
</div>'''
    return page(1, "s09", "STEP 1 · 세팅 · marketing-ai/", "marketing-ai/ 폴더 구조 — 이 폴더가 마케팅팀의 사무실",
                body, lead="폴더 하나 + 규칙 파일 하나(CLAUDE.md)면 전략 세팅은 끝. 아래 <b>4단계</b>를 순서대로 하면 됩니다.")


def l1_s10():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.12;">
    <div class="code light" style="font-size:14.2px; line-height:1.56; padding:13px 16px;"><span class="hl"># 브랜드 규칙 — CLAUDE.md</span> <span class="cm">(모든 세션에서 자동으로 읽힘)</span>
- 브랜드 / 사업: (한 줄로 적기)
- 타깃 고객: (누구인지 한 줄)
- 말투: 존댓말 · 짧고 담백하게 · 이모지 최소
- 필수 메시지: (핵심 가치 한 줄)
- 금지어: "최고", "1위", "100% 보장", "무조건"
- 채널: 인스타그램 · 숏폼 · 블로그 · 이메일
<span class="hl">## 승인 규칙 (절대)</span>
- 발행 · 메일 발송 · 댓글 게시 · 결제는 <span class="hl">대표 승인 전 실행 금지</span>.
- 모든 초안은 초안(Draft) 상태로만 저장한다.
- 보고는 "결론 → 근거 → 대표 선택지 A/B" 순으로.</div>
    <div class="tiny mt8">※ 클로드 코드에서 <b>/init</b> 을 실행하면 이 초안을 만들어 줍니다. 괄호만 여러분 사업에 맞게 채우세요.</div>
  </div>
  <div class="col" style="flex:0.88; display:flex; flex-direction:column; gap:10px;">
    <div class="callout gate" style="flex-direction:column; gap:6px; padding:14px 16px;">
      <span class="ct">승인 규칙 (절대) — 3줄</span>
      <div style="font-size:15.5px; line-height:1.55; color:#5c0a1b;"><b>①</b> 발행 · 메일 발송 · 댓글 게시 · 결제는 <b>대표 승인 전 실행 금지</b><br><b>②</b> 모든 초안은 <b>초안(Draft) 상태로만</b> 저장<br><b>③</b> 보고는 <b>결론 → 근거 → 대표 선택지 A/B</b> 순으로</div>
    </div>
    <div class="card blue"><h3 style="font-size:17px;">CLAUDE.md에 꼭 들어가는 5가지</h3>
      <div style="display:flex; flex-wrap:wrap; gap:6px; margin-top:4px;">
        <span class="chip blue">브랜드·사업</span><span class="chip blue">타깃 고객</span><span class="chip blue">말투</span><span class="chip blue">필수 메시지</span><span class="chip blue">금지어</span><span class="chip blue">채널</span>
      </div>
    </div>
    <div class="callout tip" style="padding:10px 14px; font-size:14px;">
      <span class="ct">왜 중요하나</span><div>CLAUDE.md는 <b>브랜드 헌법</b>입니다. 한 번 잘 써 두면 이후 모든 대화·에이전트·명령이 이 규칙을 먼저 읽고 움직입니다.</div>
    </div>
  </div>
</div>'''
    return page(1, "s10", "STEP 1 · CLAUDE.md — 브랜드 헌법", "CLAUDE.md — 브랜드 규칙 파일, 복사해서 괄호만 채우세요",
                body, lead="Claude가 <b>매 세션 자동으로 읽는</b> 규칙 파일. 타깃·말투·금칙어·<b>승인 규칙</b>을 적습니다.")


def l1_s11():
    rows = [
        ("market-researcher.md", "트렌드 · 경쟁사 · 고객 관심사 조사 (출처·날짜 포함)", "매주 월요일", '<span class="chip green">★ 1단계</span>'),
        ("content-planner.md", "주간 콘텐츠 캘린더 · 제목(후킹) · 메시지 기획", "매주 월요일", '<span class="chip green">★ 1단계</span>'),
        ("analyst.md", "주간 성과 분석 → 이긴 패턴 → 다음 주 환류", "매주 금요일", '<span class="chip green">★ 1단계</span>'),
        ("script-writer.md", "숏폼 스크립트 + Pixverse 장면 프롬프트", "주 2~3회", '<span class="chip blue">2단계</span>'),
        ("copywriter.md", "카피 · 이메일 · 블로그 초안", "주 2~3회", '<span class="chip blue">2단계</span>'),
        ("comment-manager.md", "내 말투로 댓글 응대 초안 (게시 금지)", "매일", '<span class="chip amber">3단계</span>'),
        ("briefer.md", "아침 10분 브리핑 — 성과 · 예정 · 승인 대기", "매일 오전", '<span class="chip amber">3단계</span>'),
    ]
    trs = "".join(f'<tr><td class="mono">{a}</td><td>{b}</td><td>{c}</td><td class="c">{d}</td></tr>' for a, b, c, d in rows)
    body = f'''
<table class="t">
  <tr><th style="width:230px;">파일 (.claude/agents/)</th><th>무엇을 하나</th><th style="width:140px;">언제 도나</th><th class="c" style="width:120px;">도입 시점</th></tr>
  {trs}
</table>
<div class="row mt16" style="gap:14px;">
  <div class="callout tip" style="flex:1;">
    <span class="ct">TIP</span>
    <div>에이전트 파일은 직접 타이핑하지 않아도 됩니다. Claude Code에서 <b>“market-researcher 서브에이전트를 만들어 줘. 시장 조사 담당이고, 출처 링크와 날짜를 꼭 붙이게 해 줘”</b>라고 말하면 <b>.claude/agents/</b> 에 만들어 줍니다. <b>/agents</b> 로 확인.</div>
  </div>
  <div class="card blue" style="flex:0.62; display:flex; flex-direction:column; justify-content:center;">
    <div style="font-size:13px; font-weight:800; color:#0066CC; letter-spacing:0.06em;">오늘 만드는 건</div>
    <div style="font-size:26px; font-weight:900; color:#004191; line-height:1.2;">★ 3개만</div>
    <div class="tiny">market-researcher · content-planner · analyst</div>
  </div>
</div>
<div class="tiny mt8">* 최종 목표인 <b>36개 에이전트</b>는 이 7개 역할을 채널·업무 단위로 잘게 쪼갠 것. 7개가 익숙해진 뒤 늘리는 게 안전합니다(제3강 로드맵).</div>'''
    return page(1, "s11", "STEP 1 · 에이전트 7종", "핵심 7개 에이전트 — 오늘은 ★ 3개만",
                body, lead="역할별 AI 직원 7명. <b>1일차에는 조사·기획·분석 3개</b>로 시작하고, 주차별로 7개 → 36개로 늘립니다.")


def l1_s12():
    body = '''
<div class="grid3">
  <div class="card blue" style="border-top:5px solid var(--b7);"><div class="numball navy">1</div><h3 class="mt8">순환 루프</h3><p>마케팅은 6단계가 매주 도는 루프. 사람은 <b>승인과 방향·예산</b>만 결정합니다.</p></div>
  <div class="card blue" style="border-top:5px solid var(--b7);"><div class="numball navy">2</div><h3 class="mt8">폴더 + 규칙 파일</h3><p>시작점은 <b>marketing-ai</b> 폴더 하나와 <b>CLAUDE.md</b> 규칙 파일 하나입니다.</p></div>
  <div class="card blue" style="border-top:5px solid var(--b7);"><div class="numball navy">3</div><h3 class="mt8">에이전트 3개</h3><p>일곱 개 중 <b>market-researcher · content-planner · analyst</b> 세 개면 시작할 수 있습니다.</p></div>
</div>
<div style="display:flex; align-items:center; gap:10px; margin:16px 0 8px 0;"><span class="chip solid" style="font-size:13.5px;">오늘 30분 첫 시작</span><b style="font-size:19px; font-weight:900; color:#0a1c4a;">이 4가지만 하면 1단계가 시작됩니다</b></div>
<div class="row" style="align-items:stretch;">
  <div class="stepcard" style="flex:1;"><span class="numball">1</span><div><h4>Claude Pro 확인</h4><p>Free라면 업그레이드 — 또는 <b>claude.ai</b> 프로젝트로 1~2단계 먼저</p></div></div>
  <div class="arr">→</div>
  <div class="stepcard" style="flex:1;"><span class="numball">2</span><div><h4>폴더 + CLAUDE.md</h4><p><b>marketing-ai</b> 폴더 생성 → CLAUDE.md 템플릿 붙여넣기</p></div></div>
  <div class="arr">→</div>
  <div class="stepcard" style="flex:1;"><span class="numball">3</span><div><h4>claude 실행</h4><p>폴더에서 <b>claude</b> → <b>/init</b> → 에이전트 3개 요청</p></div></div>
  <div class="arr">→</div>
  <div class="stepcard" style="flex:1;"><span class="numball">4</span><div><h4>P-01 복사 → /research</h4><p>첫 조사 파일을 <b>research/</b> 에 받아 보기</p></div></div>
</div>
<div class="callout tip mt16" style="align-items:center;">
  <span class="ct">다음 강</span>
  <div style="font-size:16.5px;"><b>제2강 — 시장조사·기획·제작·발행 실전</b> : P-01 트렌드 조사 → P-02 페인포인트 → P-03 주간 캘린더 → 대표 승인 게이트 → P-04 Pixverse · ElevenLabs → P-05 Buffer MCP · 댓글 응대</div>
</div>'''
    return page(1, "s12", "RECAP · 제1강 정리", "제1강 정리 — 오늘 30분, 첫 시작",
                body, lead="구조를 잡았으니 이제 실행입니다. <b>다음 시간에는 실제 한 주를 따라갑니다.</b>")


# =====================================================================
# 제2강 슬라이드
# =====================================================================
def l2_s02():
    body = '''
<div class="weekline">
  <div class="wk"><span class="d">월</span><div class="t">조사 · 기획</div><div class="s">/research(P-01) → P-02 → /weekly-plan(P-03) → <b>대표 승인</b></div></div>
  <div class="arr">→</div>
  <div class="wk blue"><span class="d">화 · 목</span><div class="t">숏폼 제작</div><div class="s">P-04 스크립트 → Pixverse · ElevenLabs → <b>승인</b> → Buffer Draft</div></div>
  <div class="arr">→</div>
  <div class="wk"><span class="d">수 · 금</span><div class="t">인스타그램</div><div class="s">P-03 카피 + Pixverse 이미지 → <b>Draft</b> → 대표가 게시</div></div>
  <div class="arr">→</div>
  <div class="wk"><span class="d">목</span><div class="t">이메일</div><div class="s">drafts/ 이메일 초안 → Gmail 초안 → <b>대표 승인 후 발송</b></div></div>
  <div class="arr">→</div>
  <div class="wk red"><span class="d">금</span><div class="t">분석 · 환류</div><div class="s">/analyze-week(P-06) → 리포트 → 다음 주 캘린더에 반영</div></div>
</div>
<div class="row mt16" style="gap:14px;">
  <div class="card" style="flex:1; border-left:5px solid var(--b6);">
    <h3 style="font-size:17px;">같은 주제를 ‘숏폼 → 인스타 → 이메일’로 이어 붙입니다</h3>
    <p>하나의 좋은 주제를 한 주 동안 세 번, <b>형태만 바꿔</b> 반복하면서 고객의 기억에 남깁니다.</p>
  </div>
  <div class="card red" style="flex:1;">
    <h3 style="font-size:17px;">대표 승인은 두 번</h3>
    <p><b>① 기획안 승인</b>(월요일 캘린더·이메일 초안) → <b>② 완성본 최종 승인</b>(제작 후 Buffer Draft 확인 → 직접 발행).</p>
  </div>
  <div class="card blue" style="flex:1;">
    <h3 style="font-size:17px;">월요일 30분이면 다음 주가 준비됩니다</h3>
    <p>조사·기획이 월요일에 끝나면 나머지 요일은 <b>제작·발행·분석</b>만 남습니다.</p>
  </div>
</div>
<div class="callout tip mt16">
  <span class="ct">이번 강의 순서</span>
  <div><b>P-01</b> 트렌드 조사 → <b>P-02</b> 페인포인트 → <b>P-03</b> 주간 캘린더·이메일 초안 → <b>대표 승인 게이트</b> → <b>P-04</b> 스크립트·장면 프롬프트 → <b>Pixverse · ElevenLabs</b> → <b>P-05</b> Buffer MCP · 댓글 응대</div>
</div>'''
    return page(2, "s02", "WEEKLY RHYTHM · 한 주의 리듬", "한 주의 리듬 — 같은 주제를 숏폼 → 인스타 → 이메일로",
                body, lead="마케팅은 몰아서 하는 일이 아니라 <b>매주 같은 순서로 도는 일</b>입니다.")


def l2_s03():
    body = f'''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.18;">
    <div class="prompt">
      <div class="prompt-head"><span class="pid">P-01</span> 트렌드 · 경쟁사 조사 — <span style="font-family:var(--mono);">/research</span><span class="note">복사 → 붙여넣기</span></div>
      <div class="prompt-body">마케팅 리서처 역할로 오늘(<span class="ph">YYYY-MM-DD</span>) 조사해 줘.
1) 우리 타깃 고객(CLAUDE.md 참고)이 최근 2주간 많이 찾는 주제 10개를 경쟁사·업계 채널에서 찾아줘. 주제마다 <b>근거 링크와 날짜</b>를 붙여.
2) 그중 우리가 바로 다룰 수 있는 것 5개를 골라, 왜 먹히는지(후킹 유형)를 한 줄로 정리해.
3) 결과는 <span class="ph">research/YYYY-Www-trends.md</span> 로 저장하고, 표로 요약해 줘.
<b>한국어 채널·국내 트렌드 중심으로, 최근 2주 자료만.</b></div>
    </div>
    <div class="tiny mt8">* <b>.claude/commands/research.md</b> 에 저장해 두면 터미널에서 <b>/research</b> 한 단어로 실행합니다.</div>
  </div>
  <div class="col" style="flex:0.82; display:flex; flex-direction:column; gap:12px;">
    <div class="callout ok" style="flex-direction:column; gap:6px;">
      <span class="ct">검토할 때 이 3가지만</span>
      <div style="font-size:15px; line-height:1.55;"><b>①</b> 출처 링크·날짜가 진짜인지 <b>눌러 보기</b><br><b>②</b> 금칙어(“최고”, “1위”) 없는지<br><b>③</b> 우리가 실제로 <b>답을 줄 수 있는 주제</b>인지</div>
    </div>
    <div class="code dark" style="font-size:13.5px; line-height:1.55; padding:11px 14px;"><span class="dim">marketing-ai&gt;</span> <span class="c">/research</span>
  <span class="p">↳</span> research/2026-W53-trends.md 저장
  <span class="p">↳</span> 주제 10개 · 후보 5개 · 표 요약

<span class="dim">marketing-ai&gt;</span> 초안 2번은 우리 서비스와 안 맞아.
  더 실무적인 각도로 3개만 다시 써 줘.</div>
    <div class="card blue"><h3 style="font-size:16px;">왜 ‘후킹 유형’을 한 줄로 적나</h3><p style="font-size:14px;">질문형·숫자형·반전형처럼 <b>먹힌 이유</b>를 남겨야 다음 주 캘린더와 성과 분석에서 그 패턴을 다시 씁니다.</p></div>
  </div>
</div>'''
    return page(2, "s03", "STEP 1 · 시장 조사 · P-01", "P-01 트렌드·경쟁사 조사 — 프롬프트 하나로 끝",
                body, lead="“무슨 콘텐츠를 올릴까” 고민 대신 <b>조사(P-01) → 페인포인트(P-02) → 캘린더(P-03)</b>을 차례로 붙여 넣습니다.")


def l2_s04():
    body = f'''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.12;">
    <div class="prompt">
      <div class="prompt-head"><span class="pid">P-02</span> 타깃 페인포인트 정리<span class="note">P-01 결과를 읽고</span></div>
      <div class="prompt-body">research/ 의 최신 조사 파일을 읽고, 타깃 고객의 불편을
‘<span class="ph">상황 → 불편 → 원하는 결과</span>’ 형식으로 8줄로 정리해 줘.
각 줄에 검색 키워드 3개씩 붙이고, 1순위~8순위로 정렬해.</div>
    </div>
    <div class="grid3 mt16" style="gap:10px;">
      <div class="card blue center"><div style="font-size:13px; font-weight:800; color:#0066CC;">① 상황</div><div style="font-size:18px; font-weight:900; color:#0a1c4a; margin-top:4px;">고객이 처한 순간</div><div class="tiny mt8">“월요일 아침, 올릴 게 없다”</div></div>
      <div class="card red center"><div style="font-size:13px; font-weight:800; color:#D81E3F;">② 불편</div><div style="font-size:18px; font-weight:900; color:#0a1c4a; margin-top:4px;">같이 인정할 문제</div><div class="tiny mt8">“무엇을 말할지부터 막힌다”</div></div>
      <div class="card green center"><div style="font-size:13px; font-weight:800; color:#0d7a4b;">③ 원하는 결과</div><div style="font-size:18px; font-weight:900; color:#0a1c4a; margin-top:4px;">보여 줄 결과</div><div class="tiny mt8">“30분이면 다음 주가 준비된다”</div></div>
    </div>
  </div>
  <div class="col" style="flex:0.88; display:flex; flex-direction:column; gap:10px;">
    <div class="card"><h3 style="font-size:16.5px;">각 줄에 붙는 것</h3>
      <div style="display:flex; gap:6px; flex-wrap:wrap; margin-top:6px;">
        <span class="chip blue">검색 키워드 3개</span><span class="chip blue">1~8순위 정렬</span><span class="chip blue">연결된 주제</span>
      </div>
    </div>
    <div class="callout tip"><span class="ct">이유</span><div>콘텐츠는 결국 <b>상황을 짚고 → 불편을 인정하고 → 원하는 결과를 보여 주는</b> 구조입니다. 페인포인트는 콘텐츠의 씨앗입니다.</div></div>
    <div class="callout warn"><span class="ct">주의</span><div>여덟 줄이 나오면 <b>우리가 실제로 답을 줄 수 있는 주제인지</b> 눈으로 확인하세요. 답을 줄 수 없는 주제는 과감히 뺍니다.</div></div>
  </div>
</div>'''
    return page(2, "s04", "STEP 2 · 페인포인트 · P-02", "P-02 타깃 페인포인트 정리 — ‘상황 → 불편 → 결과’ 8줄",
                body, lead="조사 파일을 <b>고객의 불편 8줄</b>로 바꿉니다. 한 줄에 검색 키워드 3개, 1~8순위 정렬.")


def l2_s05():
    body = f'''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.08;">
    <div class="prompt">
      <div class="prompt-head"><span class="pid">P-03</span> 주간 콘텐츠 캘린더 + 이메일 초안 — <span style="font-family:var(--mono);">/weekly-plan</span></div>
      <div class="prompt-body">위 조사와 페인포인트로 다음 주(월~일) 콘텐츠 캘린더를 짜 줘.
- 채널: 인스타(월·수·금) / 숏폼(화·목) / 이메일(목 1회)
- 각 행: 요일 · 채널 · 제목(후킹) · 핵심 메시지 1줄 · CTA · 연결된 페인포인트
- 같은 주제는 ‘숏폼 → 블로그 → 이메일’ 순서로 이어지게 짜 줘
- <span class="ph">calendar/YYYY-Www.md</span> 로 저장, 이메일 초안은 drafts/ 에 따로
- <b>발행은 하지 마. 초안 상태로만 저장해.</b></div>
    </div>
    <div class="callout gate mt12" style="padding:10px 14px;">
      <span class="ct">마지막 한 줄</span>
      <div><b>“발행은 하지 마. 초안 상태로만 저장해.”</b> — 이 한 줄을 꼭 빼먹지 마세요.</div>
    </div>
  </div>
  <div class="col" style="flex:0.92;">
    <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:6px;"><b style="font-size:15.5px; color:#0a1c4a;">산출물 예시</b><span class="tiny">calendar/2026-W53.md — 가상 예시</span></div>
    <table class="t" style="font-size:13.5px;">
      <tr><th class="c" style="width:42px;">요일</th><th style="width:66px;">채널</th><th>제목(후킹)</th><th style="width:70px;">CTA</th></tr>
      <tr><td class="c"><b>월</b></td><td>인스타</td><td>[주제1], 3분이면 끝내는 법</td><td>프로필 링크</td></tr>
      <tr><td class="c"><b>화</b></td><td>숏폼</td><td>[주제1]에서 다들 놓치는 것</td><td>저장하기</td></tr>
      <tr><td class="c"><b>목</b></td><td>이메일</td><td>이번 주 하나만 기억하세요</td><td>답장 질문</td></tr>
      <tr><td class="c"><b>금</b></td><td>인스타</td><td>이번 주 가장 많이 물어본 질문</td><td>댓글로 질문</td></tr>
    </table>
    <div class="tiny mt8">※ [주제1] 자리에는 P-01 조사에서 고른 실제 주제가 들어갑니다. 제목·메시지는 초안이므로 <b>대표가 고치거나 승인</b>합니다.</div>
  </div>
</div>'''
    return page(2, "s05", "STEP 3 · 주간 캘린더 · P-03", "P-03 주간 콘텐츠 캘린더 + 이메일 초안 — /weekly-plan",
                body, lead="조사와 페인포인트로 <b>다음 주 월~일 캘린더</b>와 이메일 초안을 만듭니다. 발행은 하지 않고 <b>초안 상태로만</b> 저장.")


def l2_s06():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.1; display:flex; flex-direction:column; gap:10px;">
    <div style="display:flex; align-items:center; gap:10px;"><span class="numball red">①</span><b style="font-size:20px; font-weight:900; color:#a30f2c;">대표 승인 게이트 — 기획안 승인</b><span class="chip red">발행 전 마지막 관문</span></div>
    <div class="stepcard"><span class="numball">1</span><div><h4>출처 링크·날짜가 진짜인지</h4><p>조사 파일의 근거 링크를 <b>직접 눌러서</b> 확인합니다.</p></div></div>
    <div class="stepcard"><span class="numball">2</span><div><h4>금칙어가 없는지</h4><p>CLAUDE.md에 적어 둔 <b>“최고”, “1위”, “100% 보장”, “무조건”</b>이 없는지 봅니다.</p></div></div>
    <div class="stepcard"><span class="numball">3</span><div><h4>우리가 답을 줄 수 있는 주제인지</h4><p>실제로 안내해 줄 수 없는 주제는 <b>과감히 뺍니다</b>.</p></div></div>
  </div>
  <div class="col" style="flex:0.9; display:flex; flex-direction:column; gap:12px;">
    <div class="card dark">
      <div style="font-size:12.5px; color:#8fb3ea; font-weight:800; letter-spacing:0.06em;">말로 지시하면 다시 씁니다</div>
      <div style="font-size:18px; font-weight:800; color:#fff; line-height:1.45; margin-top:6px;">“초안 2번은 우리 서비스와 안 맞아.<br>더 실무적인 각도로 3개만 다시 써 줘.”</div>
      <div style="font-size:13px; color:#9db8e8; margin-top:8px;">→ 직접 고치지 말고 <b style="color:#fff;">말로 지시</b>. Claude가 다시 씁니다.</div>
    </div>
    <div class="callout tip"><span class="ct">팁</span><div>캘린더가 너무 많으면 <b>“핵심 3개만 남기고 나머지는 calendar/backlog.md 로 옮겨”</b>라고 말합니다.</div></div>
    <div class="callout ok"><span class="ct">승인의 가치</span><div>기획안 승인은 한 주 전체의 방향을 정하는 <b>가장 값싼 결정</b>. 여기서 방향을 바로잡으면 뒤의 제작 시간을 아낍니다.</div></div>
  </div>
</div>'''
    return page(2, "s06", "HUMAN GATE ① · 기획안 승인", "대표 승인 게이트 ① — 기획안 승인, 초안을 O / X로만",
                body, lead="승인 없이는 제작도 없습니다. 캘린더·이메일 초안에서 <b>출처·금칙어·주제</b> 세 가지만 확인합니다.")


def l2_s07():
    body = '''
<div class="flowline">
  <div class="fl"><div class="ic">1</div><div class="t">0–3초 · 후킹</div><div class="s">“[주제1], 아직 이렇게 하고 있나요?”</div></div>
  <div class="arr">→</div>
  <div class="fl blue"><div class="ic">2</div><div class="t">3–15초 · 문제</div><div class="s">“대부분 이 단계에서 멈춥니다.”</div></div>
  <div class="arr">→</div>
  <div class="fl blue"><div class="ic">3</div><div class="t">15–25초 · 해결</div><div class="s">“순서를 바꾸면 3분이면 끝납니다.”</div></div>
  <div class="arr">→</div>
  <div class="fl green"><div class="ic">4</div><div class="t">25–30초 · CTA</div><div class="s">“오늘 하나만 해 보세요.”</div></div>
</div>
<div class="row mt16" style="gap:16px;">
  <div class="col" style="flex:1.15;">
    <div class="prompt">
      <div class="prompt-head"><span class="pid">P-04</span> 숏폼 스크립트 + Pixverse 장면 프롬프트<span class="note">영상 생성은 아직 하지 않습니다</span></div>
      <div class="prompt-body">calendar/ 의 이번 주 파일에서 화요일 숏폼 1편을 골라:
1) 30초 스크립트를 ‘<b>0–3초 후킹 / 3–15초 문제 / 15–25초 해결 / 25–30초 CTA</b>’ 4칸으로 써 줘.
2) 각 구간을 장면 3~5개로 쪼개서, 장면마다 <b>Pixverse 입력용 영어 프롬프트</b>(피사체·배경·카메라·조명, 8~12단어)를 만들어 줘.
3) 같은 장면의 나레이션 문장은 ElevenLabs에 붙일 수 있게 따로 뽑아 줘.
4) 결과는 <span class="ph">drafts/YYYY-Www-shortform-1.md</span> 로 저장. <b>영상 생성은 아직 하지 마.</b></div>
    </div>
  </div>
  <div class="col" style="flex:0.85;">
    <div style="font-size:14px; font-weight:800; color:#0a1c4a; margin-bottom:6px;">P-04 산출물 예시 <span class="tiny" style="font-weight:600;">(가상 예시)</span></div>
    <table class="t" style="font-size:12.8px;">
      <tr><th style="width:74px;">구간</th><th>나레이션 (한국어)</th><th style="width:185px;">Pixverse 장면 프롬프트 (영어)</th></tr>
      <tr><td><b>0–3초</b></td><td>“[주제1], 아직 이렇게 하고 있나요?”</td><td style="font-family:var(--mono); font-size:11.5px;">close-up of a smartphone screen, soft morning light, slow push-in</td></tr>
      <tr><td><b>3–15초</b></td><td>“대부분 이 단계에서 멈춥니다.”</td><td style="font-family:var(--mono); font-size:11.5px;">person staring at laptop, messy desk, muted blue tones</td></tr>
      <tr><td><b>15–30초</b></td><td>“순서를 바꾸면 3분이면 끝납니다.”</td><td style="font-family:var(--mono); font-size:11.5px;">hands arranging three cards on a desk, top-down view</td></tr>
    </table>
  </div>
</div>'''
    return page(2, "s07", "STEP 4 · 스크립트 · P-04", "P-04 숏폼 스크립트 + Pixverse 장면 프롬프트 — 30초 4칸",
                body, lead="승인된 캘린더에서 화요일 숏폼 1편을 골라 <b>4칸 스크립트</b>와 <b>장면별 영어 프롬프트</b>, <b>나레이션 문장</b>을 뽑습니다.")


def l2_s08():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.12;">
    <div class="toolcard">
      <div class="tc-head"><span class="nm">Pixverse</span><span class="tag">이미지 · 영상</span></div>
      <div class="tc-body">
        <div class="kv"><b>어디서</b><div class="v"><span style="font-family:var(--mono); color:#004191;">app.pixverse.ai</span> (웹) — 메뉴 <b>Create → Text to Video / Image to Video</b><span class="mini">개발자용: platform.pixverse.ai (API)</span></div></div>
        <div class="kv"><b>Claude 연결</b><div class="v">① <b>웹에서 수동 생성</b> (처음엔 이 방법 추천 — P-04가 장면별 영어 프롬프트를 만들어 줌)<br>② API 키를 환경변수로 넣고 Claude Code가 호출</div></div>
        <div class="kv"><b>사용 순서</b><div class="v">P-04 장면 프롬프트 복사 → Pixverse에 붙여넣기 → 이미지 1장 먼저 확인 → 영상 생성</div></div>
      </div>
    </div>
  </div>
  <div class="col" style="flex:0.88;">
    <table class="t">
      <tr><th>요금 (2026.12)</th><th class="c" style="width:96px;">월 요금</th><th>크레딧 · 해상도</th></tr>
      <tr><td><b>Basic</b> <span class="chip green">무료</span></td><td class="c"><b>$0</b></td><td>매일 30 크레딧 · 540p · 워터마크</td></tr>
      <tr style="background:#EBF2FB;"><td><b>Standard</b></td><td class="c"><b>$10</b></td><td>월 1,200 크레딧 · 720p · 워터마크 없음</td></tr>
      <tr><td><b>Pro</b></td><td class="c"><b>$30</b></td><td>월 6,000 크레딧 · 4K</td></tr>
    </table>
    <div class="tiny mt8">* 크레딧 소모는 모델·길이·해상도에 따라 다름 · 세금 별도 · 2026.12 공식 요금 기준</div>
    <div class="callout warn mt12"><span class="ct">⚠ 크레딧</span><div>생성할 때마다 크레딧이 차감되고 <b>재시도도 차감</b>됩니다. <b>시안 1개를 먼저 확인</b>한 뒤 다음 장면으로 넘어가세요.</div></div>
    <div class="callout tip mt12"><span class="ct">처음엔 웹에서</span><div>P-04가 만든 <b>영어 장면 프롬프트</b>를 그대로 붙여 넣기만 하면 됩니다. API 연동은 익숙해진 뒤에.</div></div>
  </div>
</div>'''
    return page(2, "s08", "STEP 4 · 제작 도구 ① — Pixverse", "Pixverse — 이미지·영상 생성, 장면 프롬프트를 그대로 붙여넣기",
                body, lead="승인된 스크립트의 <b>장면별 영어 프롬프트</b>로 이미지·영상을 만듭니다. 웹 <b>Create → Text to Video / Image to Video</b>.")


def l2_s09():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.08;">
    <div class="toolcard alt">
      <div class="tc-head"><span class="nm">ElevenLabs</span><span class="tag">보이스오버</span></div>
      <div class="tc-body">
        <div class="kv"><b>어디서</b><div class="v"><span style="font-family:var(--mono); color:#004191;">elevenlabs.io</span> — <b>Text to Speech</b> 또는 <b>Studio</b>에 대본 붙여넣기</div></div>
        <div class="kv"><b>Claude 연결</b><div class="v">공식 MCP 서버 (OAuth) — Connectors → <b>Add custom connector</b>에 주소를 넣거나, 터미널에서:<div class="code dark" style="margin-top:6px; font-size:12.5px; padding:7px 10px; line-height:1.5;"><span class="c">claude mcp add --transport http elevenlabs https://api.elevenlabs.io/v1/mcp</span></div></div></div>
        <div class="kv"><b>사용 순서</b><div class="v">P-04가 따로 뽑아 둔 <b>나레이션 문장</b>을 장면별로 붙여넣기 → 목소리 선택 → 생성</div></div>
      </div>
    </div>
  </div>
  <div class="col" style="flex:0.92;">
    <table class="t">
      <tr><th>요금 (2026.12)</th><th class="c" style="width:84px;">월 요금</th><th>크레딧 · 라이선스</th></tr>
      <tr><td><b>Free</b></td><td class="c"><b>$0</b></td><td>월 1만 크레딧 · <b style="color:#D81E3F;">상업 이용 불가</b></td></tr>
      <tr style="background:#EBF2FB;"><td><b>Starter</b></td><td class="c"><b>$6</b></td><td>3만 크레딧 · 상업 라이선스</td></tr>
      <tr><td><b>Creator</b></td><td class="c"><b>$22</b></td><td>12.1만 크레딧</td></tr>
    </table>
    <div class="tiny mt8">* 음성은 1크레딧/글자 — 30초 대본 ≈ 200~250자</div>
    <div class="callout warn mt12"><span class="ct">⚠ 라이선스</span><div>Free 플랜은 <b>상업적 이용이 불가</b>합니다. 실제 발행용이라면 <b>Starter($6/월~)</b>부터가 안전합니다.</div></div>
  </div>
</div>'''
    return page(2, "s09", "STEP 4 · 제작 도구 ② — ElevenLabs", "ElevenLabs — 보이스오버, 30초 대본을 나레이션으로",
                body, lead="P-04가 뽑아 둔 <b>나레이션 문장</b>을 <b>Text to Speech · Studio</b>에 붙여 넣어 보이스오버를 만듭니다.")


def l2_s10():
    body = '''
<div class="flowline">
  <div class="fl"><div class="ic">1</div><div class="t">스크립트 · 장면</div><div class="s">P-04 → drafts/</div></div>
  <div class="arr">→</div>
  <div class="fl blue"><div class="ic">2</div><div class="t">Pixverse</div><div class="s">이미지 · 영상 생성</div></div>
  <div class="arr">→</div>
  <div class="fl blue"><div class="ic">3</div><div class="t">ElevenLabs</div><div class="s">보이스오버 · 나레이션</div></div>
  <div class="arr">→</div>
  <div class="fl gate"><div class="ic">4</div><div class="t">대표 승인 게이트</div><div class="s">확인 전 발행 금지</div></div>
  <div class="arr">→</div>
  <div class="fl"><div class="ic">5</div><div class="t">Buffer Draft</div><div class="s">초안 저장 → 예약</div></div>
  <div class="arr">→</div>
  <div class="fl green"><div class="ic">6</div><div class="t">발행 · 댓글</div><div class="s">대표가 게시 · 댓글 초안</div></div>
</div>
<div class="row mt16" style="gap:16px;">
  <div class="col" style="flex:1.06;">
    <div class="card" style="padding:12px 16px;">
      <h3 style="font-size:17px;">발행 연결 — Buffer MCP로 ‘초안(Draft)’ 저장</h3>
      <p style="font-size:14px;">Buffer는 인스타그램 · 틱톡 · X · 링크드인 · 스레드 등을 한곳에서 예약 발행하는 도구. MCP를 연결하면 Claude Code가 <b>Draft 저장 · 예약 · 분석 조회</b>를 직접 합니다.</p>
      <div class="code dark" style="margin-top:8px; font-size:12.5px; padding:8px 12px; line-height:1.5;"><span class="c">claude mcp add --transport http buffer https://mcp.buffer.com/mcp</span>
<span class="dim"># 디렉터리에 없는 도구는 Zapier MCP로 연결</span>
<span class="c">claude mcp add --transport http zapier https://mcp.zapier.com/api/v1/connect</span></div>
    </div>
  </div>
  <div class="col" style="flex:0.94;">
    <div class="callout gate" style="flex-direction:column; gap:6px; padding:12px 16px;">
      <div style="display:flex; gap:8px; align-items:center;"><span class="ct" style="background:#D81E3F;">규칙</span><b style="font-size:16px; color:#a30f2c;">Buffer에는 반드시 Draft(초안)로만</b></div>
      <div style="font-size:14px; line-height:1.55; color:#5c0a1b;">· 저장은 <b>saveToDraft(초안)</b> 또는 <b>대기(Queue)</b>로만<br>· “발행해 줘”라고 말하지 않으면 게시되지 않습니다<br>· 대표가 Buffer에서 확인 후 <b>Schedule / Share</b>를 직접 누릅니다</div>
    </div>
  </div>
</div>'''
    return page(2, "s10", "STEP 5 · 발행 · P-05 — Buffer MCP", "P-05 Buffer MCP — 초안 저장 → 대표 승인 → 예약 발행",
                body, lead="Buffer MCP로 연결하면 Claude Code가 <b>Draft 저장 · 예약 · 분석 조회</b>를 직접 합니다. 게시 버튼은 사람이 누릅니다.")


def l2_s11():
    body = f'''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.14;">
    <div class="prompt">
      <div class="prompt-head"><span class="pid">P-05</span> 내 말투로 댓글 응답 초안 — comment-manager<span class="note">게시 금지 · 초안만</span></div>
      <div class="prompt-body">drafts/ 의 댓글 목록(댓글·작성자·시간)을 읽고, 댓글마다 답글 초안을 써 줘. 말투는 CLAUDE.md를 따르고, 모르는 건 추측하지 말고 “확인 후 안내”로.
가격·환불·민감 문의는 답글 대신 <b>“대표 확인 필요”</b> 태그를 달아 줘. 결과는 drafts/<span class="ph">YYYY-MM-DD</span>-comments.md 로 저장. <b>게시하지 마.</b></div>
    </div>
  </div>
  <div class="col" style="flex:0.86; display:flex; flex-direction:column; gap:9px;">
    <div class="callout ok" style="padding:10px 14px;"><span class="ct">말투</span><div><b>CLAUDE.md의 말투를 그대로</b> — 존댓말 · 짧고 담백하게 · 이모지 최소</div></div>
    <div class="callout tip" style="padding:10px 14px;"><span class="ct">모르는 것</span><div>추측하지 말고 <b>“확인 후 안내”</b>로 씁니다.</div></div>
    <div class="callout gate" style="padding:10px 14px;"><span class="ct">민감 문의</span><div>가격 · 환불 · 민감 문의는 답글 대신 <b>“대표 확인 필요”</b> 태그를 달아 달라고 요청합니다.</div></div>
    <div class="card dark" style="padding:10px 14px;"><div style="font-size:15px; font-weight:800; color:#fff;">게시는 대표가 직접 — comment-manager는 <span style="color:#7fd0ff;">초안만</span></div></div>
  </div>
</div>'''
    return page(2, "s11", "STEP 5 · 댓글 응대 — comment-manager", "댓글 응대 — 내 말투로 초안까지, 게시는 대표가",
                body, lead="매일 쏟아지는 댓글에 <b>내 말투로 답글 초안</b>을 빠르게. 모르는 것·민감 문의는 대표에게 넘깁니다.")


def l2_s12():
    body = '''
<div class="row" style="gap:14px;">
  <div class="card blue" style="flex:1; border-top:5px solid var(--b7);"><div style="font-size:13px; font-weight:800; color:#0066CC;">월요일</div><h3 style="font-size:18px; margin-top:4px;">조사 · 기획 → 승인</h3><p>P-01 → P-02 → P-03 → <b>대표 승인 게이트 ①</b> (캘린더·이메일 초안)</p></div>
  <div class="card blue" style="flex:1; border-top:5px solid var(--b7);"><div style="font-size:13px; font-weight:800; color:#0066CC;">화 · 목</div><h3 style="font-size:18px; margin-top:4px;">숏폼 제작</h3><p>P-04 스크립트 → <b>Pixverse</b> 영상 → <b>ElevenLabs</b> 나레이션</p></div>
  <div class="card" style="flex:1; border-top:5px solid var(--red);"><div style="font-size:13px; font-weight:800; color:#D81E3F;">승인 후</div><h3 style="font-size:18px; margin-top:4px;">발행 · 댓글</h3><p>P-05 <b>Buffer Draft</b> → 대표가 Schedule → comment-manager 초안</p></div>
  <div class="card green" style="flex:1; border-top:5px solid var(--green);"><div style="font-size:13px; font-weight:800; color:#0d7a4b;">금요일</div><h3 style="font-size:18px; margin-top:4px;">분석 · 환류</h3><p>P-06 성과 분석 → 리포트 → 다음 주 캘린더</p></div>
</div>
<div class="row mt16" style="gap:16px;">
  <div class="callout gate" style="flex:1;"><span class="ct">이번 주 한 바퀴 체크</span><div>기획안 승인(월) → 제작 완성본 승인 → Buffer <b>Draft</b> → 대표가 직접 <b>Schedule</b> → 댓글 <b>초안만</b> 게시 → 금요일 분석.</div></div>
  <div class="callout tip" style="flex:1;"><span class="ct">오늘 실습</span><div><b>이번 주 캘린더 초안 한 장</b>을 <b>calendar/</b> 폴더에 받아 보는 것부터 시작하세요.</div></div>
</div>
<div class="callout tip mt16" style="align-items:center;">
  <span class="ct">다음 강</span>
  <div style="font-size:16.5px;"><b>제3강 — 성과 분석·아침 브리핑·3단계 도입</b> : data/ 수집 → P-06 주간 성과 분석 → 다음 주 자동 환류 루프 → P-07 아침 10분 브리핑 → 커넥터 9종 매트릭스 → 3단계 도입 로드맵(3 → 7 → 36) · Day 1 90분 타임라인 · 체크리스트 & FAQ</div>
</div>'''
    return page(2, "s12", "RECAP · 제2강 정리", "제2강 정리 — 이번 주 한 바퀴, 이 순서로 돌립니다",
                body, lead="조사 → 기획 → <b>승인</b> → 제작 → <b>Draft → 직접 발행</b> → 댓글 초안. 발행하는 쪽은 항상 대표입니다.")


# =====================================================================
# 제3강 슬라이드
# =====================================================================
def l3_s02():
    body = '''
<div class="flowline">
  <div class="fl"><div class="ic">1</div><div class="t">데이터 모으기</div><div class="s">Buffer 분석 · 인스타/숏폼 인사이트 · 문의·상담 · 매출</div></div>
  <div class="arr">→</div>
  <div class="fl"><div class="ic">2</div><div class="t">data/ 에 CSV로</div><div class="s">파일 이름만 주차로 맞추면 끝<br><span style="font-family:var(--mono); font-size:11.5px;">sns-2026-W53.csv</span></div></div>
  <div class="arr">→</div>
  <div class="fl blue"><div class="ic">3</div><div class="t">/analyze-week 실행</div><div class="s">P-06 — 콘텐츠별 퍼널 · 이긴 패턴 · 실패 패턴</div></div>
  <div class="arr">→</div>
  <div class="fl blue"><div class="ic">4</div><div class="t">reports/ 리포트</div><div class="s"><span style="font-family:var(--mono); font-size:11.5px;">reports/YYYY-Www-report.md</span><br>결론 → 근거 → 다음 주 실험 1개</div></div>
  <div class="arr">→</div>
  <div class="fl green"><div class="ic">5</div><div class="t">다음 주 캘린더 반영</div><div class="s">P-03이 리포트를 먼저 읽고 <span style="font-family:var(--mono); font-size:11.5px;">calendar/next-week.md</span> 갱신</div></div>
</div>
<div class="row mt16" style="gap:16px;">
  <div class="card red" style="flex:1;"><h3>조회수가 아니라 <span style="color:#D81E3F;">문의·매출</span></h3><p>“어떤 콘텐츠가 실제 <b>문의와 매출</b>로 이어졌나”만 봅니다. 조회가 높아도 문의가 없으면 ‘구경만 하는 콘텐츠’입니다.</p></div>
  <div class="card blue" style="flex:1;"><h3>매주 금요일, 20분</h3><p>주 1회 데이터를 넣고 <b>/analyze-week</b>를 돌리면 다음 주 캘린더가 <b>저절로</b> 좋아집니다.</p></div>
  <div class="card green" style="flex:1;"><h3>분석의 목적</h3><p>보고서를 예쁘게 만드는 것이 아니라 <b>다음 주 캘린더</b>를 더 좋게 만드는 것입니다.</p></div>
</div>'''
    return page(3, "s02", "ANALYZE · 성과 분석 흐름", "판단 기준은 ‘문의·매출’ 하나 — 5단계 분석 흐름",
                body, lead="COLLECT → data/ CSV → ANALYZE(/analyze-week) → REPORT(reports/) → <b>FEEDBACK(다음 주 캘린더)</b>")


def l3_s03():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:1.12;">
    <table class="t">
      <tr><th style="width:110px;">데이터</th><th>어디서 받나</th><th style="width:230px;">파일 예</th></tr>
      <tr><td><b>SNS 성과</b></td><td>Buffer 분석 · 인스타그램/숏폼 인사이트 → CSV 내보내기</td><td class="mono">data/sns-YYYY-Www.csv</td></tr>
      <tr><td><b>문의 · 상담</b></td><td>CRM 내보내기 · 신청 폼 응답 · 메일 문의 정리</td><td class="mono">data/inquiries-YYYY-Www.csv</td></tr>
      <tr><td><b>매출</b></td><td>결제 · 주문 내역 (금액만, 개인정보 최소)</td><td class="mono">data/sales-YYYY-Www.csv</td></tr>
      <tr><td><b>발행 기록</b></td><td>이미 <b>calendar/</b> 에 있습니다 (따로 만들 필요 없음)</td><td class="mono">calendar/YYYY-Www.md</td></tr>
    </table>
    <div class="callout warn mt12"><span class="ct">개인정보</span><div>고객 이름·연락처는 꼭 필요한 경우가 아니면 빼고 넣습니다. <b>문의 번호(1, 2, 3…)</b>만 있으면 충분합니다.</div></div>
  </div>
  <div class="col" style="flex:0.88; display:flex; flex-direction:column; gap:10px;">
    <div class="card blue center"><div style="font-size:44px; font-weight:900; color:#004191; line-height:1;">주 1회 · 5분</div><div class="tiny mt8">파일 이름만 주차에 맞추면 끝</div></div>
    <div class="card"><h3 style="font-size:16.5px;">파일 3개면 충분합니다</h3>
      <div style="display:flex; flex-direction:column; gap:5px; margin-top:4px;">
        <div class="code light" style="font-size:13px; padding:5px 10px;">data/sns-YYYY-Www.csv</div>
        <div class="code light" style="font-size:13px; padding:5px 10px;">data/inquiries-YYYY-Www.csv</div>
        <div class="code light" style="font-size:13px; padding:5px 10px;">data/sales-YYYY-Www.csv</div>
      </div>
    </div>
    <div class="callout tip"><span class="ct">왜</span><div>이렇게 모은 데이터가 있어야 <b>P-06이 숫자를 근거로</b> 말할 수 있습니다.</div></div>
  </div>
</div>'''
    return page(3, "s03", "STEP 5 · data/ 수집", "data/ 에 무엇을 넣나 — 주 1회, 5분이면 끝",
                body, lead="SNS 성과 · 문의·상담 · 매출을 <b>CSV로 data/ 폴더</b>에. 발행 기록은 이미 <b>calendar/</b>에 있습니다.")


def l3_s04():
    body = '''
<div class="row" style="gap:16px;">
  <div class="col" style="flex:1.1;">
    <div class="prompt">
      <div class="prompt-head"><span class="pid">P-06</span> 주간 성과 분석 &amp; 다음 주 환류 — <span style="font-family:var(--mono);">/analyze-week</span></div>
      <div class="prompt-body" style="font-size:14px;">애널리스트 역할로 이번 주(<span class="ph">YYYY-Www</span>) 성과를 분석해 줘.
1) data/ 폴더의 CSV(Buffer 분석, SNS 인사이트, 문의·매출 기록)를 모두 읽어 콘텐츠별 퍼널을 표로 만들어 줘: <b>조회 → 저장/클릭 → 프로필 방문 → 문의 → 매출</b>.
2) 문의·매출이 가장 많았던 콘텐츠 2개와, 조회만 높고 전환이 없던 콘텐츠 2개를 뽑아 공통 패턴(후킹 · 주제 · 형식 · 발행시간)을 3줄로 정리해.
3) 그 패턴을 <span class="ph">calendar/next-week.md</span> 에 반영할 다음 주 아이디어 3개로 제안하고, <span class="ph">reports/YYYY-Www-report.md</span> 에 “<b>이번 주 결론 → 근거 → 다음 주 실험 1개</b>” 형식으로 저장해.</div>
    </div>
  </div>
  <div class="col" style="flex:0.9;">
    <div style="display:flex; align-items:center; justify-content:space-between; margin-bottom:5px;"><b style="font-size:15px; color:#0a1c4a;">리포트 예시</b><span class="tiny">가상 수치</span></div>
    <table class="t" style="font-size:13px;">
      <tr><th>콘텐츠</th><th class="c">조회</th><th class="c">저장</th><th class="c">방문</th><th class="c">문의</th></tr>
      <tr><td><b>A.</b> [주제1] 숏폼</td><td class="c">12,400</td><td class="c">310</td><td class="c">480</td><td class="c"><b style="color:#D81E3F;">19</b></td></tr>
      <tr><td><b>B.</b> [주제2] 인스타</td><td class="c">3,200</td><td class="c">85</td><td class="c">140</td><td class="c">6</td></tr>
      <tr><td><b>C.</b> 이메일 뉴스레터</td><td class="c">—</td><td class="c">210 클릭</td><td class="c">—</td><td class="c">11</td></tr>
    </table>
    <div class="mt12">
      <div class="bar-row"><div class="lb">A 숏폼</div><div class="bg"><div class="fill" style="width:100%;"></div></div><div class="val">문의 19</div></div>
      <div class="bar-row"><div class="lb">C 이메일</div><div class="bg"><div class="fill" style="width:58%;"></div></div><div class="val">문의 11</div></div>
      <div class="bar-row"><div class="lb">B 인스타</div><div class="bg"><div class="fill g" style="width:32%;"></div></div><div class="val">문의 6</div></div>
    </div>
    <div class="tiny mt8">이긴 패턴 예시 : <b>0–3초 질문형 후킹 · 숫자 3개 제시 · 화요일 저녁 발행</b></div>
  </div>
</div>'''
    return page(3, "s04", "ANALYZE · P-06 주간 성과 분석", "P-06 주간 성과 분석 — 콘텐츠별 퍼널과 이긴 패턴",
                body, lead="data/의 CSV를 읽어 <b>조회 → 저장·클릭 → 프로필 방문 → 문의 → 매출</b> 퍼널을 표로 만들고, 이긴 패턴과 실패 패턴을 뽑습니다.")


def l3_s05():
    body = '''
<div class="row" style="gap:16px;">
  <div class="col" style="flex:1;">
    <div class="callout ok" style="flex-direction:column; gap:6px; padding:13px 16px;">
      <span class="ct">환류가 자동으로 도는 원리 — 파일 3개</span>
      <div style="font-size:14.5px; line-height:1.55;"><b>①</b> P-06이 <span style="font-family:var(--mono); font-size:13px;">reports/YYYY-Www-report.md</span> 를 남깁니다.<br><b>②</b> 다음 주 <b>/weekly-plan</b>(P-03)을 실행할 때 첫 줄에 <b>“reports/ 의 가장 최근 리포트를 먼저 읽고 반영해 줘”</b>를 붙입니다.<br><b>③</b> 캘린더가 <b>이긴 패턴 쪽으로 저절로</b> 기웁니다. 엑셀로 다시 정리할 일이 없습니다.</div>
    </div>
    <div class="card mt12" style="border-left:5px solid var(--b6);">
      <div style="font-size:13px; font-weight:800; color:#0066CC; letter-spacing:0.04em;">P-03 첫 줄에 붙이는 문장</div>
      <div style="font-size:17px; font-weight:800; color:#0a1c4a; margin-top:4px;">“reports/ 의 가장 최근 리포트를 먼저 읽고 반영해 줘.”</div>
    </div>
  </div>
  <div class="col" style="flex:1.06; display:flex; flex-direction:column; gap:9px;">
    <b style="font-size:15.5px; color:#0a1c4a;">분석 결과, 다음 주에 이렇게 씁니다 — 판단 기준은 ‘문의·매출’ 하나</b>
    <div class="card green"><h3 style="font-size:16.5px; color:#083a25;">① 이긴 콘텐츠 → 3개로 복제</h3><p style="font-size:13.5px;">문의·매출이 나온 콘텐츠는 <b>같은 후킹·같은 주제</b>로 변형 3개를 만듭니다. 다음 주 캘린더의 절반을 이렇게 채웁니다.</p></div>
    <div class="card blue"><h3 style="font-size:16.5px;">② 진 콘텐츠 → 형식만 바꿔 1회 재시험</h3><p style="font-size:13.5px;">주제는 좋았는데 형식이 안 맞았을 수 있습니다. 채널·포맷만 바꿔 <b>딱 한 번</b> 다시 해 보고, 또 지면 버립니다.</p></div>
    <div class="card" style="background:#f6f7fa; border-color:#d9dee8;"><h3 style="font-size:16.5px; color:#4d5d78;">③ 애매한 것 → 버린다</h3><p style="font-size:13.5px;">조회는 많은데 문의가 없는 콘텐츠는 <b>‘구경만 하는 콘텐츠’</b>. 초보 단계에서는 미련 없이 접고 이긴 패턴 반복에 집중합니다.</p></div>
  </div>
</div>'''
    return page(3, "s05", "FEEDBACK LOOP · 다음 주 자동 환류", "다음 주 자동 환류 루프 — 파일 3개면 저절로 돈다",
                body, lead="이번 주 성과 리포트를 <b>다음 주 기획 프롬프트가 먼저 읽게</b> 하면, 캘린더가 이긴 패턴으로 기웁니다.")


def l3_s06():
    body = '''
<div class="row" style="gap:16px;">
  <div class="col" style="flex:1.08;">
    <div class="code light" style="font-size:13.8px; line-height:1.56; padding:12px 15px;"><span class="hl"># 2026-W53 주간 리포트</span> <span class="cm">(예시)</span>
<span class="hl">결론</span>  ‘질문형 후킹 + 숫자 3개’ 숏폼이 문의 19건으로 1위.
<span class="hl">근거</span>  숏폼 A 문의 19 (4.0%) · 이메일 C 11 (5.2%) · 인스타 B 6
       같은 주제라도 숏폼(화 19시)이 인스타(수 12시)보다 전환 3배.
<span class="hl">다음 주 실험 1개</span>  같은 후킹으로 ‘[주제2]’ 숏폼 1편 — 화 19시 발행.
<span class="cm">※ 표본이 작아 우연일 수 있음 — 2주 더 확인 필요.</span></div>
    <div class="tiny mt8">* 모든 수치는 가상 예시입니다. “우연일 수 있음” 한 줄을 꼭 남기게 합니다.</div>
  </div>
  <div class="col" style="flex:0.92; display:flex; flex-direction:column; gap:10px;">
    <b style="font-size:15.5px; color:#0a1c4a;">리포트에서 꼭 확인할 3가지</b>
    <div class="stepcard"><span class="numball">1</span><div><h4>숫자 대조</h4><p>조회·문의 수치가 <b>data/ CSV와 맞는지</b> 눈으로 확인합니다.</p></div></div>
    <div class="stepcard"><span class="numball">2</span><div><h4>실험은 1개만</h4><p>다음 주에 바꾸는 변수는 후킹·발행시간·형식 중 <b>딱 하나</b>.</p></div></div>
    <div class="stepcard"><span class="numball">3</span><div><h4>과장 금지</h4><p>표본이 작으면 <b>“우연일 수 있음”</b>을 리포트에 적게 합니다.</p></div></div>
  </div>
</div>'''
    return page(3, "s06", "REPORT · 리포트 확인", "리포트에서 꼭 확인할 3가지 — 결론 → 근거 → 다음 주 실험 1개",
                body, lead="리포트가 나오면 대표는 <b>숫자 대조 · 실험은 1개만 · 과장 금지</b> 세 가지만 확인합니다.")


def l3_s07():
    body = '''
<div class="row" style="gap:16px;">
  <div class="col" style="flex:1.04;">
    <div class="prompt">
      <div class="prompt-head"><span class="pid">P-07</span> 모닝 브리핑 — <span style="font-family:var(--mono);">/morning-brief</span><span class="note">매일 아침</span></div>
      <div class="prompt-body" style="font-size:14.5px;">브리퍼 역할로 아침 브리핑을 만들어 줘. 오늘 날짜는 <span class="ph">YYYY-MM-DD</span>.
연결된 도구(캘린더 · Gmail · SNS/CRM)와 calendar/, reports/ 파일을 읽고:
1) 어제 성과: 가장 잘 된 콘텐츠 1개 + 수치, 어제 들어온 문의 수
2) 오늘 예정: 발행 예정 콘텐츠(채널·시간)와 이번 주 남은 일정
3) 대표가 오늘 결정할 것: 승인 대기 초안 목록(제목·채널)과 고를 선택지 A/B
표로 3줄씩 짧게. <b>발행·발송은 하지 마.</b></div>
    </div>
    <div class="callout tip mt12" style="padding:10px 14px;"><span class="ct">자동 실행</span><div>먼저 1주일은 손으로 <b>/morning-brief</b>를 돌려 보고, 괜찮으면 데스크톱 Code 탭의 <b>예약 작업</b>으로 <b>매일 08:30</b>에 자동 실행되게 겁니다.</div></div>
  </div>
  <div class="col" style="flex:0.96;">
    <div class="brf">
      <div class="bh"><span class="sun"></span> 12/26 (토) 아침 브리핑 <span class="tm">읽는 데 3분 · 승인 2분</span></div>
      <div class="brow"><span class="n">1</span><div><b class="lb">어제 성과</b>숏폼 “[주제1]” 조회 <b>1.2만</b> · 저장 310 · <b>문의 19건 (+4)</b> — 이번 주 최고</div></div>
      <div class="brow"><span class="n">2</span><div><b class="lb">오늘 예정</b>인스타 18:00 “[주제1]…” <b>초안</b> · 다음 주 이메일(목 10:00) <b>초안</b> · 남은 일정 1건</div></div>
      <div class="brow r2"><span class="n r">3</span><div><b class="lb">대표가 오늘 결정할 것</b><span class="chk">□ 승인 1</span>숏폼 2편 스토리보드 (A/B 중 선택) <span class="chk">□ 예산</span>Pixverse Standard 전환 여부</div></div>
    </div>
    <div class="tiny mt8">* 위 수치는 가상 예시입니다. 매일 같은 모양(<b>성과 → 예정 → 결정</b>)으로 3줄만 받습니다.</div>
  </div>
</div>'''
    return page(3, "s07", "MORNING BRIEF · P-07 아침 10분", "P-07 아침 10분 브리핑 — 어제 성과 · 오늘 예정 · 오늘 결정",
                body, lead="CRM·캘린더·SNS를 연결해 두면 Claude가 매일 아침 <b>3줄 요약</b>을 만듭니다. 대표는 <b>승인·방향·예산</b>만 정합니다.")


def l3_s08():
    rows = [
        ("Google Calendar", "일정 · 발행 시간 확인", "claude.ai → Customize → Connectors → Google Calendar", "★", "일정 수정 권한 주의"),
        ("Gmail", "뉴스레터 초안 · 문의 메일 확인", "Connectors → Gmail", "★", "발송은 승인 후"),
        ("Google Drive / Sheets", "성과 CSV · 콘텐츠 캘린더", "Connectors → Google Drive (Docs·Sheets는 별도)", "★", "내 파일만 수정 가능"),
        ("Notion <span style='color:#7c8ba3;font-weight:600;'>(선택)</span>", "콘텐츠 보드 · 아이디어", "Connectors → Notion", "★★", "—"),
        ("Buffer", "SNS 예약 발행 · 분석", "MCP https://mcp.buffer.com/mcp", "★★", "<b>반드시 Draft로 저장</b>"),
        ("ElevenLabs", "보이스오버 생성", "MCP https://api.elevenlabs.io/v1/mcp", "★★", "크레딧 소모"),
        ("Pixverse", "이미지 · 영상 생성", "웹 app.pixverse.ai 또는 개발자 API", "★★", "크레딧 소모"),
        ("Zapier MCP", "디렉터리에 없는 도구 연결", "MCP https://mcp.zapier.com/api/v1/connect", "★★", "연결한 액션만 허용"),
        ("CRM <span style='color:#7c8ba3;font-weight:600;'>(HubSpot 등)</span>", "문의 · 고객 기록 → 매출 추적", "CRM 커넥터 또는 CSV 내보내기 → data/", "★★★", "개인정보 최소화"),
    ]
    trs = "".join(f'<tr><td><b>{a}</b></td><td>{b}</td><td style="font-family:var(--mono); font-size:12px;">{c}</td><td class="c star">{d}</td><td>{e}</td></tr>' for a, b, c, d, e in rows)
    body = f'''
<table class="t" style="font-size:13px;">
  <tr><th style="width:150px;">도구</th><th style="width:190px;">무엇에 쓰나</th><th>연결 경로 · 주소</th><th class="c" style="width:56px;">난이도</th><th style="width:170px;">주의</th></tr>
  {trs}
</table>
<div class="tiny mt6">난이도: ★ 클릭 몇 번(OAuth 로그인) · ★★ MCP 주소를 한 번 붙여넣기 · ★★★ 계정 권한 · 데이터 정리 필요</div>
<div class="flowline mt12">
  <div class="fl" style="padding:8px 6px;"><div class="t" style="font-size:14.5px;"><span class="ic" style="width:22px;height:22px;font-size:12px;margin-bottom:2px;">1</span> Connectors 열기</div><div class="s">claude.ai → Customize → Connectors</div></div>
  <div class="arr">→</div>
  <div class="fl" style="padding:8px 6px;"><div class="t" style="font-size:14.5px;"><span class="ic" style="width:22px;height:22px;font-size:12px;margin-bottom:2px;">2</span> 찾기 / 추가</div><div class="s">없으면 Add → Add custom connector에 주소 입력</div></div>
  <div class="arr">→</div>
  <div class="fl" style="padding:8px 6px;"><div class="t" style="font-size:14.5px;"><span class="ic" style="width:22px;height:22px;font-size:12px;margin-bottom:2px;">3</span> 로그인 · 권한 승인</div><div class="s">OAuth 로그인 → 요청 권한 확인 → 허용</div></div>
  <div class="arr">→</div>
  <div class="fl gate" style="padding:8px 6px;"><div class="t" style="font-size:14.5px;"><span class="ic" style="width:22px;height:22px;font-size:12px;margin-bottom:2px;">4</span> 대화에서 켜기</div><div class="s">입력창 ＋ → Connectors → 토글 ON</div></div>
</div>'''
    return page(3, "s08", "CONNECTORS · 외부 도구 연결", "외부 도구 연결 — 커넥터 9종 매트릭스와 공통 순서",
                body, lead="무엇을 · 어디로 붙이는지 · 난이도. 연결 순서는 모든 도구에 똑같이 적용됩니다.")


def l3_s09():
    body = '''
<div class="row" style="gap:12px;">
  <div class="lvl l1">
    <div class="lv-head"><div class="tag">LEVEL 1 · DAY 1</div><div class="ttl">오늘 1~2시간 — 3개로 시작</div></div>
    <div class="lv-body">
      <div class="goal">👉 수동 실행 · 초안만 받기</div>
      <ul class="ck">
        <li>Claude 유료 플랜(Pro 이상) 확인 — Free라면 업그레이드 또는 claude.ai 프로젝트로 대체</li>
        <li><b>marketing-ai</b> 폴더 + <b>CLAUDE.md</b> 작성</li>
        <li>에이전트 <b>3개</b>: market-researcher · content-planner · analyst</li>
        <li><b>P-01(/research) → P-03(/weekly-plan)</b> 손으로 한 번 실행</li>
      </ul>
      <div class="pass"><b>합격 기준</b>다음 주 콘텐츠 캘린더 초안 1장이 calendar/ 에 생겼다</div>
    </div>
  </div>
  <div class="arr" style="font-size:24px;">→</div>
  <div class="lvl l2">
    <div class="lv-head"><div class="tag">LEVEL 2 · WEEK 1</div><div class="ttl">첫 주 — 승인 → 발행 1회전</div></div>
    <div class="lv-body">
      <div class="goal">👉 Pixverse · ElevenLabs · Buffer Draft</div>
      <ul class="ck">
        <li>P-04로 스크립트·장면 프롬프트 → <b>Pixverse</b> 이미지·영상</li>
        <li><b>ElevenLabs</b>로 나레이션 (30초 대본)</li>
        <li><b>Buffer MCP</b> 연결 → 무조건 <b>Draft</b>로 저장하는 습관</li>
        <li>에이전트 추가(+2): script-writer · copywriter</li>
      </ul>
      <div class="pass"><b>합격 기준</b>대표가 Draft를 확인하고 ‘발행’을 누르는 <b>1회전</b>을 끝냈다</div>
    </div>
  </div>
  <div class="arr" style="font-size:24px;">→</div>
  <div class="lvl l3">
    <div class="lv-head"><div class="tag">LEVEL 3 · WEEK 2+</div><div class="ttl">2주차부터 — 환류 루프 완성</div></div>
    <div class="lv-body">
      <div class="goal">👉 브리핑 · 댓글 · 리포트 루프 완성</div>
      <ul class="ck">
        <li><b>P-07(/morning-brief)</b> 매일 아침 10분 루틴 → 예약 실행</li>
        <li><b>P-06(/analyze-week)</b> 주간 분석 → 다음 주 캘린더 환류</li>
        <li>comment-manager 추가 → 에이전트 7개</li>
        <li>채널·업무 단위로 잘게 나눠 <b>36개까지 확장</b>은 그다음에</li>
      </ul>
      <div class="pass"><b>합격 기준</b>내가 리포트를 안 읽어도 다음 주 캘린더가 <b>더 좋아진다</b></div>
    </div>
  </div>
</div>
<div class="ladder mt12">
  <div class="lad"><div class="n">3<small>개 · 1일차</small></div><div class="t">조사 · 기획 · 분석</div><div class="d">market-researcher · content-planner · analyst. 이 3개만으로 ‘조사 → 캘린더 → 리포트’ 한 바퀴가 돕니다.</div></div>
  <div class="arr">→</div>
  <div class="lad"><div class="n">7<small>개 · 2주차</small></div><div class="t">제작 · 발행 · 댓글 · 브리핑 추가</div><div class="d">+ script-writer · copywriter · comment-manager · briefer. 사람 손이 닿았던 업무를 하나씩 넘깁니다.</div></div>
  <div class="arr">→</div>
  <div class="lad l3"><div class="n">36<small>개 · 성숙 후</small></div><div class="t">채널 × 업무 × 포맷으로 세분화</div><div class="d">같은 7개 역할을 채널별·업무별로 잘게 나눈 것. 규칙·승인에 익숙해진 뒤에만 늘리세요.</div></div>
</div>
<div class="tiny mt8"><b>예상 비용 (2026.12 공식 요금 · 세금 별도)</b> — Level 1 Claude Pro <b>$20/월</b> (연 결제 시 월 $17) · Level 2 Pixverse Standard $10 + ElevenLabs Starter $6 = <b>+$16/월</b> · Level 3 Buffer · (선택) CRM → 공식 페이지 확인</div>'''
    return page(3, "s09", "ROLLOUT · 도입 로드맵", "3단계 도입 로드맵 — 3 → 7 → 36, 늘리는 순서가 중요합니다",
                body, lead="최종 목표인 <b>36개 에이전트</b>를 첫날부터 만들면 관리가 안 됩니다. <b>1일차 3개 → 2주차 7개 → 익숙해진 뒤 36개</b>.")


def l3_s10():
    body = '''
<div class="tl">
  <div class="tn"><span class="tm">0:00</span><div class="t">폴더 만들기</div><div class="s"><span style="font-family:var(--mono); font-size:11.5px;">marketing-ai</span> 생성</div></div>
  <div class="arr">→</div>
  <div class="tn"><span class="tm">0:10</span><div class="t">CLAUDE.md</div><div class="s">템플릿 붙여넣기</div></div>
  <div class="arr">→</div>
  <div class="tn"><span class="tm">0:25</span><div class="t">에이전트 3개</div><div class="s">“...만들어 줘”로 생성</div></div>
  <div class="arr">→</div>
  <div class="tn"><span class="tm">0:45</span><div class="t">/research</div><div class="s">P-01 붙여넣기</div></div>
  <div class="arr">→</div>
  <div class="tn"><span class="tm">1:10</span><div class="t">/weekly-plan</div><div class="s">P-03 · 대표 승인</div></div>
  <div class="arr">→</div>
  <div class="tn end"><span class="tm">1:30</span><div class="t">완료</div><div class="s">다음 주 캘린더 초안 1장</div></div>
</div>
<div class="row mt16" style="gap:16px;">
  <div class="callout tip" style="flex:1;"><span class="ct">목표</span><div>완벽하게 만드는 것이 아니라 <b>한 바퀴를 끝까지 돌려 보는 것</b>. 오늘 다 못 끝내더라도 <b>첫 주 안에 한 바퀴</b>만 끝내면 됩니다.</div></div>
  <div class="callout ok" style="flex:1;"><span class="ct">반복</span><div>매주 같은 시간에 이 루틴을 반복하세요. <b>월요일 30분 조사·기획</b>이 한 주를 결정합니다.</div></div>
</div>
<div class="card blue mt16">
  <h3 style="font-size:18px;">Day 1이 끝나면 손에 남는 것</h3>
  <div style="display:flex; gap:10px; flex-wrap:wrap; margin-top:4px;">
    <span class="chip blue" style="font-size:14px; padding:5px 12px;">marketing-ai/ 폴더</span>
    <span class="chip blue" style="font-size:14px; padding:5px 12px;">CLAUDE.md 브랜드 규칙</span>
    <span class="chip blue" style="font-size:14px; padding:5px 12px;">에이전트 3개</span>
    <span class="chip blue" style="font-size:14px; padding:5px 12px;">research/ 첫 조사 파일</span>
    <span class="chip blue" style="font-size:14px; padding:5px 12px;">calendar/ 다음 주 캘린더 초안 1장</span>
  </div>
</div>'''
    return page(3, "s10", "DAY 1 · 오늘 90분", "Day 1 · 오늘 90분 타임라인 — Level 1을 오늘 끝내는 순서",
                body, lead="0:00 폴더 → 0:10 CLAUDE.md → 0:25 에이전트 3개 → 0:45 /research → 1:10 /weekly-plan → <b>1:30 완료</b>")


def l3_s11():
    body = '''
<div class="row" style="gap:18px;">
  <div class="col" style="flex:0.96;">
    <div class="ckg">
      <span class="gh">시작 전 — 한 번만</span>
      <div class="check"><span class="box"></span><div>Claude 유료 플랜(Pro 이상) 확인 — <b>Claude Code는 Pro부터</b></div></div>
      <div class="check"><span class="box"></span><div><b>marketing-ai</b> 폴더에서 <b>claude</b> 실행 (또는 Code 탭 → Open a folder)</div></div>
      <div class="check"><span class="box"></span><div><b>CLAUDE.md</b>에 타깃 · 말투 · 금칙어 · <b>승인 규칙</b> 4가지 입력</div></div>
      <div class="check"><span class="box"></span><div>에이전트 3개: market-researcher · content-planner · analyst</div></div>
      <div class="check"><span class="box"></span><div>커넥터 연결 후 입력창 <b>＋ → Connectors</b> 토글 켜기</div></div>
    </div>
    <div class="ckg green">
      <span class="gh">매주 월요일 — 30분</span>
      <div class="check"><span class="box"></span><div><b>/research</b> — 출처 링크 · 날짜를 직접 눌러서 확인</div></div>
      <div class="check"><span class="box"></span><div><b>/weekly-plan</b> — 캘린더 검토 → 승인 또는 수정 지시</div></div>
    </div>
    <div class="ckg amber">
      <span class="gh">매일 아침 — 10분</span>
      <div class="check"><span class="box"></span><div><b>/morning-brief</b> 확인 → <b>승인 대기 목록</b>만 처리</div></div>
    </div>
    <div class="ckg red">
      <span class="gh">발행 전 — 4초 점검</span>
      <div class="check"><span class="box"></span><div>사실·수치·날짜 ☐ &nbsp; 금칙어 ☐ &nbsp; 브랜드 톤 ☐ &nbsp; 링크·가격·CTA ☐</div></div>
      <div class="check"><span class="box"></span><div>Buffer에 <b>Draft(초안)</b> 상태인지 확인 — <b>Schedule / Share는 내가 누른다</b></div></div>
    </div>
    <div class="ckg slate">
      <span class="gh">보안 · 비용</span>
      <div class="check"><span class="box"></span><div>API 키는 환경변수 · <b>.env</b>에만 — 채팅 · git에 올리지 않기</div></div>
    </div>
  </div>
  <div class="col" style="flex:1.04;">
    <div style="font-size:17px; font-weight:900; color:#0a1c4a; margin-bottom:8px;">트러블슈팅 FAQ</div>
    <div class="faq-q">무료(Free) 플랜으로도 되나요?</div>
    <p class="faq-a">Claude Code는 무료 플랜에 없습니다. <b>Pro(월 $20 · 연 결제 시 월 $17)</b> 이상에서 Claude Code · Projects · 커넥터를 씁니다. Free로는 <b>claude.ai 프로젝트 + 채팅</b>으로 1~2단계만 가능하고, 사용자 지정 커넥터는 1개까지입니다.</p>
    <div class="faq-q">커넥터가 안 보여요 / Plugins로 보여요.</div>
    <p class="faq-a">앱 버전에 따라 사이드바가 <b>Customize</b> 또는 <b>Plugins</b>로 보입니다. 주소 <b>claude.ai/customize/connectors</b> 로 바로 열 수도 있습니다. 대화에서 도구가 안 켜지면 입력창 <b>＋ → Connectors</b> 토글을 확인하세요.</p>
    <div class="faq-q">실수로 자동 발행될까 걱정됩니다.</div>
    <p class="faq-a">세 겹으로 막습니다. ① <b>CLAUDE.md</b>에 “발행·메일·댓글 게시·결제는 대표 승인 전 금지” ② <b>Buffer에는 Draft로만</b> 저장 ③ Claude가 외부 도구를 쓸 때 뜨는 <b>Allow once / Always allow</b> 창을 직접 확인.</p>
    <div class="faq-q">36개 에이전트를 다 만들어야 하나요?</div>
    <p class="faq-a">아니요. <b>1일차 3개 → 2주차 7개 → 익숙해진 뒤 36개</b> 순서가 안전합니다. 36개는 같은 역할을 채널·업무 단위로 잘게 나눈 것이라, 규칙 파일과 승인 흐름이 자리 잡은 뒤에 늘려도 늦지 않습니다.</p>
    <div class="faq-q">얼마나 드나요?</div>
    <p class="faq-a"><b>Claude</b> Pro $20/월 · <b>Pixverse</b> Standard $10/월~ (무료: 매일 30 크레딧) · <b>ElevenLabs</b> Starter $6/월~ (무료: 월 1만 크레딧, 상업 이용 불가). 2026.12 공식 페이지 기준 · 세금 별도 · 결제 전 확인하세요.</p>
  </div>
</div>'''
    return page(3, "s11", "CHECKLIST · FAQ", "시작 전 체크리스트 & 트러블슈팅 FAQ — 인쇄해서 책상에 붙이세요",
                body, lead="인쇄해서 책상에 붙이세요 — 시작 전 한 번만 · 매주 월요일 · 매일 아침 · 발행 전 4초 점검 · 보안·비용.")


def l3_s12():
    body = '''
<div class="grid3">
  <div class="card blue" style="border-top:5px solid var(--b7);"><div style="font-size:12.5px; font-weight:800; color:#0066CC;">제1강</div><h3 class="mt8" style="font-size:18px;">전체 구조와 클로드 세팅</h3><p>6단계 순환 루프 · 대표 승인 게이트 · marketing-ai 폴더 · CLAUDE.md · 에이전트 3개</p></div>
  <div class="card blue" style="border-top:5px solid var(--b7);"><div style="font-size:12.5px; font-weight:800; color:#0066CC;">제2강</div><h3 class="mt8" style="font-size:18px;">시장조사·기획·제작·발행 실전</h3><p>P-01 ~ P-05 · Pixverse · ElevenLabs · Buffer MCP Draft → 직접 발행 · 댓글 초안</p></div>
  <div class="card blue" style="border-top:5px solid var(--b7);"><div style="font-size:12.5px; font-weight:800; color:#0066CC;">제3강</div><h3 class="mt8" style="font-size:18px;">성과 분석·아침 브리핑·3단계 도입</h3><p>data/ · P-06 환류 루프 · P-07 아침 브리핑 · 커넥터 9종 · 3 → 7 → 36 로드맵</p></div>
</div>
<div class="row mt16" style="gap:14px;">
  <div class="card green" style="flex:1;"><h3 style="font-size:17px;">오늘 시작하는 4가지</h3>
    <div style="display:flex; flex-direction:column; gap:4px; margin-top:4px;">
      <div style="font-size:14px;"><b style="color:#0d7a4b;">1</b> &nbsp;Claude Pro 확인 <span style="color:#7c8ba3;">(Free면 claude.ai 프로젝트로 1~2단계 먼저)</span></div>
      <div style="font-size:14px;"><b style="color:#0d7a4b;">2</b> &nbsp;marketing-ai 폴더 + CLAUDE.md</div>
      <div style="font-size:14px;"><b style="color:#0d7a4b;">3</b> &nbsp;claude 실행 → 에이전트 3개 요청</div>
      <div style="font-size:14px;"><b style="color:#0d7a4b;">4</b> &nbsp;P-01 복사 → /research 로 첫 조사 파일 받기</div>
    </div>
  </div>
  <div class="callout gate" style="flex:1; align-items:center;">
    <div>
      <div style="font-size:13px; font-weight:800; color:#D81E3F; letter-spacing:0.06em;">THE ONE RULE</div>
      <div style="font-size:22px; font-weight:900; color:#5c0a1b; line-height:1.35; margin-top:4px;">실행은 AI에게 맡기고,<br>승인과 방향·예산은 대표가 쥡니다.</div>
    </div>
  </div>
</div>
<div class="callout tip mt16" style="align-items:center;">
  <span class="ct">감사합니다</span>
  <div style="font-size:16.5px;"><b>KAIST 창업원 최명재 교수</b> · AI 마케팅 자동화 시스템 3강 시리즈 — 10페이지 실전 설명서 PDF와 강의 자료는 강의 페이지에서 내려받을 수 있습니다.</div>
</div>'''
    return page(3, "s12", "FINALE · 시리즈 마무리", "시리즈 마무리 — 실행은 AI에게, 승인은 대표가",
                body, lead="3강을 한 문장으로: <b>매주 도는 루프</b>를 만들고, <b>사람은 승인·방향·예산</b>만 쥡니다.")


SLIDE_BUILDERS = {
    (1, 1): cover, (1, 2): l1_s02, (1, 3): l1_s03, (1, 4): l1_s04, (1, 5): l1_s05, (1, 6): l1_s06,
    (1, 7): l1_s07, (1, 8): l1_s08, (1, 9): l1_s09, (1, 10): l1_s10, (1, 11): l1_s11, (1, 12): l1_s12,
    (2, 1): cover, (2, 2): l2_s02, (2, 3): l2_s03, (2, 4): l2_s04, (2, 5): l2_s05, (2, 6): l2_s06,
    (2, 7): l2_s07, (2, 8): l2_s08, (2, 9): l2_s09, (2, 10): l2_s10, (2, 11): l2_s11, (2, 12): l2_s12,
    (3, 1): cover, (3, 2): l3_s02, (3, 3): l3_s03, (3, 4): l3_s04, (3, 5): l3_s05, (3, 6): l3_s06,
    (3, 7): l3_s07, (3, 8): l3_s08, (3, 9): l3_s09, (3, 10): l3_s10, (3, 11): l3_s11, (3, 12): l3_s12,
}


def wrap(html):
    return f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<link rel="stylesheet" href="../slides.css">
<style>html,body{{margin:0;padding:0;width:1280px;height:720px;overflow:hidden;}}</style>
</head><body>{html}</body></html>'''


def build_html():
    out = []
    for lec in LECTURES:
        no = lec["no"]
        for s in lec["slides"]:
            key = (no, int(s["id"][1:]))
            fn = SLIDE_BUILDERS[key]
            html = fn(lec) if fn is cover else fn()
            path = OUT_HTML / f"lec{no}_{s['id']}.html"
            path.write_text(wrap(html), encoding="utf-8")
            out.append((no, s["id"], path))
    return out


def render_png(items, scale=1.0):
    from playwright.sync_api import sync_playwright
    with sync_playwright() as p:
        b = p.chromium.launch()
        ctx = b.new_context(viewport={"width": 1280, "height": 720}, device_scale_factor=scale)
        page = ctx.new_page()
        for no, sid, path in items:
            page.goto(path.as_uri())
            page.wait_for_timeout(450)
            dest = OUT_PNG / f"lec{no}" / f"{sid}.png"
            dest.parent.mkdir(parents=True, exist_ok=True)
            page.screenshot(path=str(dest), clip={"x": 0, "y": 0, "width": 1280, "height": 720})
        ctx.close(); b.close()


if __name__ == "__main__":
    items = build_html()
    print("html built:", len(items))
    if "--no-png" not in sys.argv:
        render_png(items, scale=1.0)
        print("png rendered")
