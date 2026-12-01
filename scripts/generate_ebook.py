"""Generate TWO separate commercial-grade A4 PDF ebooks from data.js:
  1. ebook/스피킹래더_오픽_IH_AL_15문제_실전콤보.pdf  (Main: OPIc 11 units / 55 sentences)
  2. ebook/스피킹래더_외국계_영어면접_실무.pdf         (Second: Interview 9 units / 45 sentences)

Usage:
  python scripts/generate_ebook.py
"""

import html
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EBOOK_DIR = ROOT / "ebook"

BUYER_CODE = "OPIC-PRO-2026"

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]

EDITION_SPECS = [
    {
        "id": "opic",
        "filename": "스피킹래더_오픽_IH_AL_15문제_실전콤보",
        "cover_gradient": "linear-gradient(155deg, #0b4f46 0%, #0f7b6c 55%, #134e4a 100%)",
        "accent": "#0f7b6c",
        "accent_dark": "#0b4f46",
        "accent_soft": "#e6f5f2",
        "en_kicker": "SPEAKING LADDER · OPIC IH / AL EDITION",
        "title_html": "오픽 IH·AL 15문제<br/>실전 콤보 3초 어순 확장",
        "subtitle_html": (
            "Q1 자기소개 → 서베이 3콤보 → 돌발 3콤보 → Q11~13 롤플레이 → Q14~15 AL 비교.<br/>"
            "실제 오픽 출제 번호 순서 그대로, PDF로 뼈대를 익히고 전용 웹앱으로 3초 체화하세요."
        ),
        "web_url": "https://opic-ladder.pages.dev",
        "intro": {
            "heading": "시작하기 전에 — 오픽(OPIc) 시험 안내 & 학습 목표",
            "what_title": "1. 오픽(OPIc)은 어떤 시험이고 어떻게 출제되나요?",
            "what_body": (
                "오픽은 원어민 가상 면접관(Ava)과 40분간 1:1로 대화하는 인터뷰형 영어 말하기 시험입니다. "
                "시험 전 Background Survey(배경 설문)에서 관심 주제를 고르면, 그 주제를 중심으로 총 15문제(난이도 5-5 / 6-6 기준)가 "
                "정해진 콤보 공식대로 출제됩니다. 국어책처럼 외운 스크립트보다 자연스러운 구어체·시제 일관성·돌발 대처력이 IH·AL 등급을 결정합니다."
            ),
            "rows": [
                ("Q1 고정", "자기소개 — 직장·전공·일상 30~40초 오프닝 (매 시험 동일)"),
                ("Q2~Q4", "서베이 3콤보 #1 — 선택한 주제(집·동네·카페 등)에서 묘사 → 루틴/변화 → 최근 경험"),
                ("Q5~Q7", "서베이 3콤보 #2 — 두 번째 주제(운동·취미·여행 등)에서 묘사 → 루틴 → 기억에 남는 경험"),
                ("Q8~Q10", "돌발 3콤보 — 서베이에 없던 주제(스마트폰·날씨·교통 등)에서 묘사 → 해프닝 → 해결"),
                ("Q11~Q13", "롤플레이 3콤보 — Q11 질문 3~4개 → Q12 문제 설명+대안 제시 → Q13 유사 과거 경험"),
                ("Q14~Q15", "IH·AL 결정타 — 과거 vs 현재 비교 또는 사회 트렌드·이슈 의견 제시"),
            ],
            "why_title": "2. 왜 '통암기'가 아니라 '3단계 어순 구조'로 학습해야 할까요?",
            "why_body": (
                "한국인은 주어 뒤에 수식어를 길게 붙이다가 3초 만에 말문이 막힙니다. 통암기 스크립트는 돌발 질문이나 한 단어만 까먹어도 백지가 됩니다. "
                "반면 STEP 1(2~3단어 핵심 동사·시제)을 1초 안에 뱉고, STEP 2~3(대상·장소·이유·시간)을 뒤로 이어 붙이는 구조가 입에 붙으면 "
                "주제가 바뀌어도 단어만 갈아 끼워 막힘없이 말할 수 있습니다."
            ),
            "goal_title": "3. 이 전자책과 전용 웹앱이 다루는 내용 & 최종 목표",
            "goal_points": [
                "최종 목표: 1주일 안에 오픽 15문제 전 구간(Q1~Q15)에서 3초 안에 첫 동사가 튀어나오는 IH·AL 실전 어순 체화",
                "전자책(PDF): 11개 유닛(55문장)의 출제 번호별 뼈대, 3단계 사다리 분해, 감점 방지 스피킹 포인트 정리",
                "전용 웹앱: 한국어 음성 리콜 → 🧩 블록 조립(함정 오답 제거) → 🎙️ 직접 말하기(음성인식)로 입 근육 완성",
            ],
        },
        "guide_title": "1. 오픽(5-5 / 6-6) 15문제 실전 출제 공식 & 서베이 전략",
        "guides": [
            ("Q1~Q7 · 자기소개 + 서베이 3콤보", "서베이 추천 조합(집·동네 / 카페 / 운동·취미 / 여행)으로 묘사 → 루틴 → 최근 경험 3콤보를 대비합니다."),
            ("Q8~Q13 · 돌발 3콤보 + 롤플레이", "스마트폰·날씨·교통 돌발과 Q11 질문하기 · Q12 문제+대안 · Q13 과거 유사 경험 틀을 그대로 씁니다."),
            ("Q14~Q15 · IH·AL 결정타 비교·이슈", "과거 vs 현재 비교(used to / far more)와 사회 트렌드 의견 표현으로 AL 등급을 확정합니다."),
        ],
        "routine": "1주 완성 권장 루틴: 하루 2유닛 (PDF 5분 + 전용 웹앱 🎙️ 직접 말하기 10분)",
    },
    {
        "id": "interview",
        "filename": "스피킹래더_외국계_영어면접_실무",
        "cover_gradient": "linear-gradient(155deg, #1e3a8a 0%, #1d4ed8 55%, #1e40af 100%)",
        "accent": "#1d4ed8",
        "accent_dark": "#1e3a8a",
        "accent_soft": "#eff6ff",
        "en_kicker": "SPEAKING LADDER · ENGLISH INTERVIEW EDITION",
        "title_html": "외국계 영어 면접 &amp; 실무<br/>3초 어순 확장 45문장",
        "subtitle_html": (
            "1분 자기소개 → 지원 동기 → STAR 정량 성과 → 리더십·약점·연봉 협상 → 영어 회의·이메일.<br/>"
            "외국계 면접관이 실제로 듣고 싶어 하는 핵심 동사 뼈대를 전용 웹앱 음성인식으로 체화하세요."
        ),
        "web_url": "https://opic-ladder.pages.dev/?track=interview",
        "intro": {
            "heading": "시작하기 전에 — 외국계 영어 면접 안내 & 학습 목표",
            "what_title": "1. 외국계 영어 면접은 무엇을 평가하고 어떻게 진행되나요?",
            "what_body": (
                "외국계 면접관은 원어민 같은 발음보다 결론 우선(두괄식) 전달력, 구체적 행동 동사, 정량 성과(STAR), 협업·오너십 태도를 평가합니다. "
                "실무 면접부터 임원·HR 면접까지 질문 주제는 달라도 평가하는 답변 구조는 아래 9단계 흐름 안에서 반복됩니다."
            ),
            "rows": [
                ("1~2단계", "1분 자기소개 & 지원 동기 — 핵심 강점과 직무·문화 적합성(Fit) 첫 30초 각인"),
                ("3~4단계", "STAR 정량 성과 & 리더십·협업 — 수치 성과(cut/saved)와 타 부서 조율·설득 경험"),
                ("5~6단계", "약점·갈등 & 실패 극복 — 조기 리스크 공유(flag early)와 재발 방지 시스템화 어필"),
                ("7단계", "커리어 목표 · 연봉 협상 — 3년 성장 계획, 시장 기준 패키지 협상, 최종 오너십 포부"),
                ("8~9단계", "실무 영어 회의 · 이메일 — 입사 직후 바로 쓰는 회의 안건 리딩, 일정 조율, 클라이언트 대응"),
            ],
            "why_title": "2. 왜 '통암기'가 아니라 '3단계 어순 구조'로 훈련해야 할까요?",
            "why_body": (
                "긴장되는 면접장에서 통암기 스크립트는 꼬리질문 하나에 바로 무너집니다. "
                "STEP 1(핵심 행동 동사: I automated / I aligned / I flagged early)부터 꺼내고 STEP 2~3(대상·수치·결과)을 뒤로 붙이는 "
                "어순 구조를 체화하면, 예상치 못한 압박 질문에도 즉석에서 논리적인 영어 답변을 조립할 수 있습니다."
            ),
            "goal_title": "3. 이 전자책과 전용 웹앱이 다루는 내용 & 최종 목표",
            "goal_points": [
                "최종 목표: 면접 직전 5일 만에 핵심 9단계(45문장)에서 3초 안에 프로페셔널한 동사 문장을 꺼내는 실전 대응력 완성",
                "전자책(PDF): 면접 단계별 핵심 뼈대, 3단계 사다리 분해, 감점 방지 비즈니스 표현 포인트 정리",
                "전용 웹앱: 한국어 음성 리콜 → 🧩 블록 조립(전치사·시제 함정 제거) → 🎙️ 직접 말하기(음성인식) 실전 연습",
            ],
        },
        "guide_title": "1. 외국계 영어 면접 합격 공식 (3초 어순 + STAR 구조)",
        "guides": [
            ("1~2단계 · 오프닝 & 지원 동기", "장황한 배경 대신 핵심 동사(turn / automate / align)로 첫 30초 안에 직무 적합성을 각인합니다."),
            ("3~6단계 · STAR 성과 · 협업 · 실패", "수치 성과(cut / saved)와 갈등·실패 극복(flagged early / built consensus)을 3단계로 압축합니다."),
            ("7~9단계 · 연봉 협상 & 실무 회의", "시장 기준 보상 패키지 협상부터 입사 후 영어 회의·이메일·클라이언트 대응까지 한 번에 끝냅니다."),
        ],
        "routine": "면접 직전 5일 완성 루틴: 하루 2유닛 (PDF 구조 암기 + 전용 웹앱 🎙️ 직접 말하기 반복)",
    },
]


def load_data():
    cmd = [
        "node",
        "-e",
        "global.window={};require('./data.js');console.log(JSON.stringify(window.SPEAKING_LADDER_DATA));",
    ]
    out = subprocess.check_output(cmd, cwd=str(ROOT), text=True, encoding="utf-8")
    return json.loads(out)


def esc(text):
    return html.escape(str(text))


def build_html(spec, units):
    total_sent = sum(len(u["sentences"]) for u in units)

    toc_rows = []
    for u in units:
        toc_rows.append(
            f"""<div class="toc-item">
              <span class="toc-code">{esc(u['code'])}</span>
              <span class="toc-slot">{esc(u.get('examSlot') or u['track'])}</span>
              <span class="toc-title">{esc(u['title'])}</span>
              <span class="toc-lvl">{esc(u['level'])}</span>
            </div>"""
        )

    guide_cards = []
    for g_title, g_body in spec["guides"]:
        guide_cards.append(
            f"""<div class="guide-card">
              <strong>{esc(g_title)}</strong>
              <p>{esc(g_body)}</p>
            </div>"""
        )

    intro = spec["intro"]
    intro_rows = "".join(
        f"""<div class="intro-row">
          <span class="intro-q">{esc(q)}</span>
          <span class="intro-desc">{esc(desc)}</span>
        </div>"""
        for q, desc in intro["rows"]
    )
    intro_goals = "".join(f"<li>{esc(pt)}</li>" for pt in intro["goal_points"])

    unit_pages = []
    for idx, u in enumerate(units, start=1):
        cards = []
        for s in u["sentences"]:
            step_pills = []
            for si, st in enumerate(s["steps"]):
                prefix = "" if si == 0 else "+ "
                step_pills.append(
                    f"""<div class="ladder-step">
                      <span class="st-num">STEP {si + 1}</span>
                      <span class="st-ko">{esc(st['ko'])}</span>
                      <span class="st-en">{esc(prefix + st['add'])}</span>
                    </div>"""
                )
            cards.append(
                f"""<div class="sent-card">
                  <div class="sent-head">
                    <span class="sent-no">{idx:02d}-{s['no']}</span>
                    <span class="sent-ko">{esc(s['ko'])}</span>
                  </div>
                  <div class="sent-en">{esc(s['en'])}</div>
                  <div class="ladder-grid">{''.join(step_pills)}</div>
                  <div class="sent-pt"><strong>POINT</strong> {esc(s['point'])}</div>
                </div>"""
            )
        slot = u.get("examSlot") or u["track"]
        unit_pages.append(
            f"""<section class="page unit-page">
              <header class="unit-head">
                <div>
                  <div class="unit-kicker">{esc(u['code'])} · {esc(slot)} · {esc(u['level'])}</div>
                  <h2 class="unit-title">{esc(u['title'])}</h2>
                </div>
                <div class="unit-num">{idx:02d} / {len(units):02d}</div>
              </header>
              <div class="cards">{''.join(cards)}</div>
              <footer class="page-foot">
                <span>스피킹 래더 — {esc(spec['filename'].replace('_', ' '))}</span>
                <span>전용 웹앱: {esc(spec['web_url'])}</span>
              </footer>
            </section>"""
        )

    accent = spec["accent"]
    accent_dark = spec["accent_dark"]
    accent_soft = spec["accent_soft"]

    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <title>{esc(spec['filename'])}</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=Outfit:wght@600;700;800&display=swap" />
  <style>
    @page {{ size: A4 portrait; margin: 0; }}
    * {{ box-sizing: border-box; }}
    body {{
      margin: 0;
      font-family: "IBM Plex Sans KR", "Malgun Gothic", sans-serif;
      color: #0f172a;
      background: #ffffff;
      -webkit-print-color-adjust: exact;
      print-color-adjust: exact;
    }}
    .page {{
      width: 210mm;
      height: 297mm;
      padding: 15mm 16mm 14mm;
      page-break-after: always;
      position: relative;
      display: flex;
      flex-direction: column;
      overflow: hidden;
    }}
    .page:last-child {{ page-break-after: auto; }}
    .cover {{
      background: {spec['cover_gradient']};
      color: #ffffff;
      justify-content: space-between;
      padding: 24mm 20mm 22mm;
    }}
    .cover-badge {{
      display: inline-block;
      background: rgba(255,255,255,0.16);
      border: 1px solid rgba(255,255,255,0.32);
      border-radius: 999px;
      padding: 6px 16px;
      font-size: 12px;
      font-weight: 700;
    }}
    .cover-main {{ margin-top: 18mm; }}
    .cover-en {{
      font-family: "Outfit", sans-serif;
      font-size: 15px;
      font-weight: 700;
      letter-spacing: 0.14em;
      color: #bfdbfe;
      margin-bottom: 10px;
    }}
    .cover h1 {{
      margin: 0;
      font-size: 38px;
      line-height: 1.22;
      font-weight: 800;
      letter-spacing: -0.03em;
    }}
    .cover-sub {{
      margin-top: 16px;
      font-size: 16px;
      line-height: 1.65;
      color: rgba(255,255,255,0.9);
      max-width: 158mm;
    }}
    .cover-box {{
      margin-top: 22mm;
      background: rgba(255,255,255,0.12);
      border: 1px solid rgba(255,255,255,0.25);
      border-radius: 16px;
      padding: 18px 20px;
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 14px;
    }}
    .cover-stat strong {{
      display: block;
      font-family: "Outfit", sans-serif;
      font-size: 23px;
      font-weight: 800;
      color: #99f6e4;
    }}
    .cover-stat span {{ font-size: 12px; color: rgba(255,255,255,0.88); }}
    .cover-foot {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      border-top: 1px solid rgba(255,255,255,0.24);
      padding-top: 14px;
      font-size: 12px;
      color: rgba(255,255,255,0.88);
    }}
    .sec-title {{
      font-size: 19px;
      font-weight: 800;
      color: {accent};
      margin: 0 0 10px;
      letter-spacing: -0.02em;
    }}
    .guide-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      margin-bottom: 16px;
    }}
    .guide-card {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
      padding: 11px 12px;
    }}
    .guide-card strong {{
      display: block;
      font-size: 12px;
      color: {accent};
      margin-bottom: 4px;
    }}
    .guide-card p {{ margin: 0; font-size: 11px; line-height: 1.55; color: #334155; }}
    .intro-block {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 12px;
      padding: 12px 14px;
      margin-bottom: 10px;
    }}
    .intro-block h3 {{
      margin: 0 0 6px;
      font-size: 13.5px;
      font-weight: 800;
      color: {accent};
    }}
    .intro-block p {{
      margin: 0;
      font-size: 11.5px;
      line-height: 1.6;
      color: #1e293b;
    }}
    .intro-table {{
      display: flex;
      flex-direction: column;
      gap: 5px;
      margin-top: 8px;
    }}
    .intro-row {{
      display: flex;
      align-items: center;
      gap: 8px;
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 7px;
      padding: 5.5px 9px;
      font-size: 11px;
    }}
    .intro-q {{
      font-family: "Outfit", "IBM Plex Sans KR", sans-serif;
      font-weight: 800;
      font-size: 10px;
      color: {accent};
      background: {accent_soft};
      padding: 2px 7px;
      border-radius: 5px;
      min-width: 72px;
      text-align: center;
      flex-shrink: 0;
    }}
    .intro-desc {{ color: #1e293b; font-weight: 500; }}
    .intro-goals {{
      margin: 4px 0 0;
      padding-left: 16px;
      font-size: 11.5px;
      line-height: 1.65;
      color: #1e293b;
    }}
    .toc-list {{ display: flex; flex-direction: column; gap: 5px; }}
    .toc-item {{
      display: flex;
      align-items: center;
      gap: 8px;
      padding: 7px 10px;
      border-bottom: 1px solid #e2e8f0;
      font-size: 12px;
    }}
    .toc-code {{
      font-family: "Outfit", sans-serif;
      font-weight: 800;
      color: {accent};
      width: 54px;
      flex-shrink: 0;
    }}
    .toc-slot {{
      background: {accent_soft};
      color: {accent};
      font-weight: 700;
      font-size: 10.5px;
      padding: 2px 7px;
      border-radius: 5px;
      width: 118px;
      text-align: center;
      flex-shrink: 0;
    }}
    .toc-title {{ flex: 1; font-weight: 600; color: #0f172a; }}
    .toc-lvl {{ font-size: 10.5px; color: #64748b; flex-shrink: 0; }}
    .unit-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      border-bottom: 2.5px solid {accent};
      padding-bottom: 7px;
      margin-bottom: 10px;
    }}
    .unit-kicker {{ font-size: 10.5px; font-weight: 700; color: {accent}; }}
    .unit-title {{ margin: 2px 0 0; font-size: 19px; font-weight: 800; letter-spacing: -0.02em; }}
    .unit-num {{ font-family: "Outfit", sans-serif; font-size: 13px; font-weight: 800; color: #64748b; }}
    .cards {{ display: flex; flex-direction: column; gap: 8px; flex: 1; }}
    .sent-card {{
      border: 1px solid #dce5e3;
      border-radius: 10px;
      padding: 8.5px 11px;
      background: #fbfdfc;
    }}
    .sent-head {{ display: flex; align-items: baseline; gap: 7px; }}
    .sent-no {{
      font-family: "Outfit", sans-serif;
      font-size: 11px;
      font-weight: 800;
      color: #ffffff;
      background: {accent};
      padding: 1px 6px;
      border-radius: 5px;
      flex-shrink: 0;
    }}
    .sent-ko {{ font-size: 12.5px; font-weight: 700; color: #1e293b; }}
    .sent-en {{
      font-family: "Outfit", sans-serif;
      font-size: 14px;
      font-weight: 700;
      color: {accent_dark};
      margin: 4px 0 6px;
    }}
    .ladder-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 6px;
      margin-bottom: 5px;
    }}
    .ladder-step {{
      background: #f1f5f9;
      border-radius: 6px;
      padding: 4.5px 7px;
      display: flex;
      flex-direction: column;
      gap: 1px;
    }}
    .st-num {{ font-family: "Outfit", sans-serif; font-size: 8.5px; font-weight: 800; color: {accent}; }}
    .st-ko {{ font-size: 9.5px; color: #475569; }}
    .st-en {{ font-family: "Outfit", sans-serif; font-size: 10.5px; font-weight: 700; color: #0f172a; }}
    .sent-pt {{
      font-size: 10px;
      color: #334155;
      background: {accent_soft};
      border-radius: 5px;
      padding: 3.5px 7px;
    }}
    .sent-pt strong {{ font-family: "Outfit", sans-serif; color: {accent}; margin-right: 4px; }}
    .page-foot {{
      margin-top: auto;
      padding-top: 7px;
      border-top: 1px solid #e2e8f0;
      display: flex;
      justify-content: space-between;
      font-size: 9.5px;
      color: #64748b;
    }}
    .webapp-page {{ justify-content: space-between; }}
    .code-card {{
      background: #0f172a;
      color: #ffffff;
      border-radius: 16px;
      padding: 22px 24px;
      margin: 14px 0;
      text-align: center;
    }}
    .code-card .label {{ font-size: 12px; color: #94a3b8; margin-bottom: 6px; }}
    .code-card .code {{
      font-family: "Outfit", sans-serif;
      font-size: 32px;
      font-weight: 800;
      letter-spacing: 0.1em;
      color: #5eead4;
      margin: 4px 0 8px;
    }}
    .code-card .url {{ font-family: "Outfit", sans-serif; font-size: 14.5px; color: #e2e8f0; }}
    .step-list {{ display: flex; flex-direction: column; gap: 10px; margin: 12px 0; }}
    .step-row {{
      display: flex;
      gap: 12px;
      align-items: flex-start;
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 10px;
      padding: 12px 14px;
    }}
    .step-circle {{
      width: 26px;
      height: 26px;
      border-radius: 999px;
      background: {accent};
      color: #fff;
      font-family: "Outfit", sans-serif;
      font-weight: 800;
      font-size: 13px;
      display: grid;
      place-items: center;
      flex-shrink: 0;
    }}
    .step-row strong {{ display: block; font-size: 13px; margin-bottom: 2px; }}
    .step-row p {{ margin: 0; font-size: 11.5px; color: #475569; line-height: 1.5; }}
    .copyright {{
      font-size: 10px;
      color: #64748b;
      line-height: 1.6;
      background: #f8fafc;
      border-radius: 8px;
      padding: 10px 12px;
    }}
  </style>
</head>
<body>
  <section class="page cover">
    <div>
      <span class="cover-badge">전용 3초 스피킹 훈련 웹앱(원어민 음성 + 음성인식) 평생 포함</span>
      <div class="cover-main">
        <div class="cover-en">{esc(spec['en_kicker'])}</div>
        <h1>{spec['title_html']}</h1>
        <p class="cover-sub">{spec['subtitle_html']}</p>
        <div class="cover-box">
          <div class="cover-stat"><strong>{total_sent}문장</strong><span>{len(units)}개 실전 핵심 유닛</span></div>
          <div class="cover-stat"><strong>3단계 사다리</strong><span>동사 핵심 → 뒤로 확장</span></div>
          <div class="cover-stat"><strong>직접 말하기</strong><span>원어민 음성 + 음성인식</span></div>
        </div>
      </div>
    </div>
    <div class="cover-foot">
      <div>100% 자체 제작 오리지널 예문 · 2026 개정판</div>
      <div style="font-family:'Outfit',sans-serif;font-weight:700;">{esc(spec['web_url'])}</div>
    </div>
  </section>

  <!-- FRONT INTRO PAGE -->
  <section class="page">
    <h2 class="sec-title" style="font-size:21px;margin-bottom:12px;">{esc(intro['heading'])}</h2>
    <div class="intro-block">
      <h3>{esc(intro['what_title'])}</h3>
      <p>{esc(intro['what_body'])}</p>
      <div class="intro-table">{intro_rows}</div>
    </div>
    <div class="intro-block">
      <h3>{esc(intro['why_title'])}</h3>
      <p>{esc(intro['why_body'])}</p>
    </div>
    <div class="intro-block" style="background:{accent_soft};border-color:{accent};">
      <h3>{esc(intro['goal_title'])}</h3>
      <ul class="intro-goals">{intro_goals}</ul>
    </div>
    <footer class="page-foot">
      <span>스피킹 래더 — {esc(spec['filename'].replace('_', ' '))}</span>
      <span>p. 2</span>
    </footer>
  </section>

  <!-- STRATEGY & TOC PAGE -->
  <section class="page">
    <h2 class="sec-title">{esc(spec['guide_title'])}</h2>
    <div class="guide-grid">{''.join(guide_cards)}</div>
    <h2 class="sec-title">2. 전체 목차 ({len(units)}유닛 · {total_sent}문장)</h2>
    <div class="toc-list">{''.join(toc_rows)}</div>
    <footer class="page-foot">
      <span>{esc(spec['routine'])}</span>
      <span>p. 3</span>
    </footer>
  </section>

  {''.join(unit_pages)}

  <section class="page webapp-page">
    <div>
      <h2 class="sec-title" style="font-size:23px;">구매자 전용 3초 스피킹 훈련 웹앱 이용 안내</h2>
      <p style="font-size:13px;color:#334155;line-height:1.65;margin:0 0 12px;">
        이 전자책을 구매하신 분께는 책에 수록된 <strong>{total_sent}문장 전체의 원어민 Neural 음성</strong>과
        <strong>블록 조립 / 🎙️ 직접 말하기(음성인식)</strong> 훈련을 평생 무제한으로 사용할 수 있는 전용 웹앱이 함께 제공됩니다.
      </p>
      <div class="code-card">
        <div class="label">전용 훈련 웹앱 접속 주소</div>
        <div class="url">{esc(spec['web_url'])}</div>
        <div class="label" style="margin-top:14px;">구매자 전용 전체 해제 인증 코드</div>
        <div class="code">{BUYER_CODE}</div>
        <div class="label" style="margin-bottom:0;">PC · 아이폰 · 안드로이드 별도 설치 없이 브라우저에서 바로 실행</div>
      </div>
      <div class="step-list">
        <div class="step-row">
          <div class="step-circle">1</div>
          <div>
            <strong>위 전용 주소로 접속 후 우측 상단 [📘 전자책 인증] 클릭</strong>
            <p>크롬(Chrome), 엣지(Edge), 사파리(Safari)에서 바로 열리며 별도 회원가입이 필요 없습니다.</p>
          </div>
        </div>
        <div class="step-row">
          <div class="step-circle">2</div>
          <div>
            <strong>인증 코드 입력 → 전체 {len(units)}유닛({total_sent}문장) 즉시 평생 해제</strong>
            <p>입력한 인증은 기기에 자동 저장되어 다음 방문 시에도 바로 이어서 훈련할 수 있습니다.</p>
          </div>
        </div>
        <div class="step-row">
          <div class="step-circle">3</div>
          <div>
            <strong>1회독은 [🧩 블록 조립], 2회독은 [🎙️ 직접 말하기] 추천</strong>
            <p>처음에는 함정 단어를 피하며 어순을 익히고, 익숙해지면 [🎙️ 직접 말하기] 모드로 3초 안에 입으로 뱉어보세요.</p>
          </div>
        </div>
      </div>
    </div>
    <div class="copyright">
      <strong>저작권 및 이용 안내</strong><br/>
      본 전자책에 수록된 문장과 해설, 전용 웹앱의 모든 콘텐츠는 저작권법의 보호를 받는 오리지널 저작물입니다.
      구매자 개인의 학습 목적으로만 이용해 주시고, PDF 파일 및 인증 코드의 무단 공유·재배포·상업적 도용을 금지합니다.
    </div>
  </section>
</body>
</html>
"""


def find_browser():
    for p in CHROME_CANDIDATES:
        if p.exists():
            return p
    return None


def main():
    EBOOK_DIR.mkdir(parents=True, exist_ok=True)
    data = load_data()
    browser = find_browser()
    if not browser:
        print("Chrome/Edge not found for PDF rendering.", file=sys.stderr)
        sys.exit(1)

    for spec in EDITION_SPECS:
        units = [u for u in data["units"] if u.get("edition") == spec["id"]]
        html_out = EBOOK_DIR / f"{spec['filename']}.html"
        pdf_out = EBOOK_DIR / f"{spec['filename']}.pdf"
        html_out.write_text(build_html(spec, units), encoding="utf-8")
        cmd = [
            str(browser),
            "--headless=new",
            "--disable-gpu",
            "--no-pdf-header-footer",
            f"--print-to-pdf={pdf_out}",
            html_out.resolve().as_uri(),
        ]
        subprocess.check_call(cmd)
        kb = pdf_out.stat().st_size / 1024
        print(f"Generated [{spec['id']}]: {pdf_out.name} ({len(units)} units, {kb:.1f} KB)")


if __name__ == "__main__":
    main()
