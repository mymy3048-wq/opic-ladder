"""Generate TWO commercial-grade A4 PDF ebooks from data.js + ebook_expansions.py:
  1. ebook/스피킹래더_오픽_IH_AL_15문제_실전콤보.pdf  (27 pages: OPIc 11 units × 2p + front/cheat/back)
  2. ebook/스피킹래더_외국계_영어면접_실무.pdf         (23 pages: Interview 9 units × 2p + front/cheat/back)

Each unit spans 2 full A4 pages:
  - Page A (IM~IH): 5 short core sentences + 3-step ladder + speaking points
  - Page B (IH~AL): Real exam prompt + 4~5 sentence long-form model answer + substitution table

Usage:
  python scripts/generate_ebook.py
"""

import html
import json
import subprocess
import sys
from pathlib import Path

from ebook_expansions import UNIT_EXPANSIONS
from ebook_expansions_extra import UNIT_EXTRAS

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
        "en_kicker": "SPEAKING LADDER · OPIC IH / AL COMPLETE EDITION",
        "title_html": "오픽 IH·AL 15문제<br/>주제별 3초 어순 &amp; 실전 확장",
        "subtitle_html": (
            "짧은 핵심 문장(IM~IH)부터 원어민 필러를 붙인 긴 실전 답변(IH~AL)까지 한 권에.<br/>"
            "내가 고른 서베이 주제별·출제 번호별 구성 + 전용 음성인식 웹앱 평생 이용권 포함."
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
            "why_title": "2. 왜 '짧은 3초 어순(IM~IH)' + '긴 실전 확장(IH~AL)' 2단계로 배우나요?",
            "why_body": (
                "처음부터 긴 문단을 통암기하면 한 단어만 막혀도 머리가 하얘집니다. "
                "먼저 각 유닛의 앞 페이지에서 2~3단어 핵심 동사로 시작하는 짧은 문장 5개를 3초 안에 꺼내는 훈련을 하고, "
                "바로 뒤 페이지에서 그 문장들에 원어민 필러와 디테일을 붙여 40초짜리 IH·AL 실전 답변으로 확장하는 2단계 구조로 설계했습니다."
            ),
            "goal_title": "3. 이 전자책과 전용 웹앱의 구성 & 최종 목표",
            "goal_points": [
                "최종 목표: 1주일 안에 오픽 15문제 전 구간(Q1~Q15)에서 짧은 핵심 문장 → 40초 실전 답변까지 막힘없이 말하기",
                "전자책(PDF): 내가 고른 주제별 4개 파트 구성 · 각 유닛 2페이지(짧은 핵심 어순 + IH·AL 긴 실전 답변 + 단어 교체표)",
                "전용 웹앱: 한국어 음성 리콜 → 🧩 블록 조립(함정 오답 제거) → 🎙️ 직접 말하기(음성인식)로 입 근육 완성",
            ],
        },
        "guide_title": "주제별 학습 로드맵 & 전체 목차",
        "toc_groups": [
            ("PART 1 · Q1 고정 자기소개", ["u01"]),
            ("PART 2 · 내가 고른 서베이 주제별 챕터 (Q2~Q7 · 10유닛)", ["u03", "u11", "u04", "u21", "u22", "u23", "u13", "u05", "u24", "u25"]),
            ("PART 3 · 돌발 주제 & 문제 해결 챕터 (Q8~Q10 · 6유닛)", ["u12", "u14", "u26", "u27", "u28", "u06"]),
            ("PART 4 · 롤플레이 & AL 비교·이슈 (Q11~Q15 · 3유닛)", ["u07", "u29", "u15"]),
        ],
        "cheat_title": "부록 · 오픽 IH·AL 원어민 필러 & 문장 확장 치트시트",
        "cheat_sub": "짧은 핵심 문장 사이에 아래 필러·연결어만 붙여도 답변 길이가 2배로 늘어나고 AL 원어민 톤이 살아납니다.",
        "cheat_sections": [
            ("① 말문 열기 (3초 생각 시간 벌기)", [
                ("Actually, ...", "사실은요, ... (자연스럽게 본론 진입)"),
                ("To be honest, ...", "솔직히 말하면, ... (감정·의견 도입)"),
                ("That's a great question—let me think.", "좋은 질문이네요—생각해 볼게요. (돌발·14~15번 시간 벌기)"),
                ("One thing that really stands out is ...", "정말 기억에 남는 건 ...예요. (경험담 오프닝)"),
            ]),
            ("② 짧은 문장 이어 붙이기 (확장 연결어)", [
                ("On top of that, ...", "게다가, ... (장점·이유 하나 더 추가)"),
                ("Funny enough, ...", "재밌게도, ... (예상 밖 해프닝 전환)"),
                ("That said, ... / Even so, ...", "그렇긴 해도, ... (장점 뒤 단점/반전)"),
                ("Since then, ...", "그 이후로, ... (과거 경험 → 현재 습관 연결)"),
            ]),
            ("③ 답변 깔끔하게 마무리하기 (클로징)", [
                ("Overall, it feels really comfortable.", "전반적으로 정말 편하게 느껴져요."),
                ("Looking back, it was unforgettable.", "돌아보면 잊지 못할 추억이었어요."),
                ("All in all, I'm really happy with it.", "종합하면 정말 만족하고 있어요."),
                ("Looking ahead, I expect it to grow.", "앞으로는 더 커질 거라고 예상해요."),
            ]),
        ],
        "routine": "1주 완성 권장 루틴: 내가 고른 서베이 주제부터 하루 2유닛 (PDF 짧은 문장+긴 답변 10분 → 웹앱 직접 말하기 10분)",
    },
    {
        "id": "interview",
        "filename": "스피킹래더_외국계_영어면접_실무",
        "cover_gradient": "linear-gradient(155deg, #1e3a8a 0%, #1d4ed8 55%, #1e40af 100%)",
        "accent": "#1d4ed8",
        "accent_dark": "#1e3a8a",
        "accent_soft": "#eff6ff",
        "en_kicker": "SPEAKING LADDER · ENGLISH INTERVIEW COMPLETE EDITION",
        "title_html": "외국계 영어 면접 &amp; 실무<br/>단계별 3초 어순 &amp; STAR 확장",
        "subtitle_html": (
            "짧은 핵심 동사 문장부터 45초 STAR 실전 모범 답변까지 한 권에.<br/>"
            "면접 진행 순서별 9개 챕터 구성 + 전용 음성인식 웹앱 평생 이용권 포함."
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
            "why_title": "2. 왜 '짧은 핵심 문장' + '45초 STAR 확장 답변' 2단계로 훈련하나요?",
            "why_body": (
                "긴장되는 면접장에서 긴 스크립트를 통암기하면 꼬리질문 하나에 바로 무너집니다. "
                "먼저 각 챕터 앞 페이지에서 핵심 행동 동사 5개(I automated / I aligned / I flagged early)를 3초 안에 꺼내는 훈련을 하고, "
                "뒤 페이지에서 실제 면접 질문에 맞춘 45초 STAR 실전 답변과 직무별 단어 교체표로 내 경력에 맞게 완성합니다."
            ),
            "goal_title": "3. 이 전자책과 전용 웹앱의 구성 & 최종 목표",
            "goal_points": [
                "최종 목표: 면접 직전 5일 만에 핵심 9단계에서 3초 핵심 동사 → 45초 STAR 실전 답변까지 막힘없이 대응",
                "전자책(PDF): 면접 단계별 9개 챕터 · 각 유닛 2페이지(핵심 어순 사다리 + 45초 STAR 모범 답변 + 직무 교체표)",
                "전용 웹앱: 한국어 음성 리콜 → 🧩 블록 조립(전치사·시제 함정 제거) → 🎙️ 직접 말하기(음성인식) 실전 연습",
            ],
        },
        "guide_title": "면접 단계별 학습 로드맵 & 전체 목차",
        "toc_groups": [
            ("PART 1 · 첫인상 & 직무 핏 (1~2단계)", ["u02", "u16"]),
            ("PART 2 · 핵심 역량 & STAR 스토리 (3~4단계)", ["u08", "u17"]),
            ("PART 3 · 압박 질문 · 실패 극복 · 연봉 협상 (5~7단계)", ["u09", "u18", "u19"]),
            ("PART 4 · 입사 후 실무 영어 회의 & 이메일 (8~9단계)", ["u10", "u20"]),
        ],
        "cheat_title": "부록 · 외국계 면접 압박·꼬리질문 대응 치트시트",
        "cheat_sub": "예상치 못한 꼬리질문이 나와도 당황하지 않고 시간을 벌며 STAR 구조로 전환하는 실전 표현입니다.",
        "cheat_sections": [
            ("① 어려운 질문에 3초 시간 벌기", [
                ("That's a great question—let me share a specific example.", "좋은 질문입니다—구체적인 사례로 말씀드리겠습니다."),
                ("To give you the short version first, ...", "결론부터 짧게 말씀드리면, ... (두괄식 전환)"),
                ("Just to make sure I understood correctly, ...", "제가 정확히 이해했는지 확인하자면, ... (질문 재확인)"),
                ("Looking at the big picture, ...", "큰 그림에서 보면, ... (전략적 시야 어필)"),
            ]),
            ("② STAR 성과·결과 강조 연결어", [
                ("As a result, we cut ~ by 30%.", "그 결과, ~를 30% 절감했습니다."),
                ("Rather than waiting, I took initiative to ...", "기다리기보다 주도적으로 ~를 실행했습니다."),
                ("That setback taught me to ...", "그 좌절을 통해 ~하는 법을 배웠습니다."),
                ("To prevent repeats, I built ...", "재발을 막기 위해 ~를 시스템화했습니다."),
            ]),
            ("③ 면접관에게 강한 인상을 남기는 역질문", [
                ("What does success look like in the first 90 days?", "입사 후 첫 90일간 기대하시는 성공의 모습은 무엇인가요?"),
                ("What is the biggest challenge the team faces right now?", "현재 팀이 직면한 가장 큰 과제는 무엇인가요?"),
                ("How does this role collaborate with global teams?", "이 직무는 글로벌 팀과 어떻게 협업하게 되나요?"),
                ("Is there anything in my background I can clarify?", "제 경력 중 추가로 설명드릴 부분이 있을까요?"),
            ]),
        ],
        "routine": "면접 직전 5일 완성 루틴: 하루 2유닛 (PDF 핵심 문장+STAR 답변 10분 → 웹앱 직접 말하기 10분)",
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
    unit_map = {u["id"]: u for u in units}
    total_pages = 3 + len(units) * 2 + 2  # Cover + Intro + TOC + 2p/unit + Cheat + Back

    # Grouped TOC
    toc_blocks = []
    page_cursor = 4
    for grp_title, uids in spec["toc_groups"]:
        rows = []
        for uid in uids:
            u = unit_map[uid]
            rows.append(
                f"""<div class="toc-item">
                  <span class="toc-code">{esc(u['code'])}</span>
                  <span class="toc-slot">{esc(u.get('examSlot') or u['track'])}</span>
                  <span class="toc-title">{esc(u['title'])}</span>
                  <span class="toc-pg">p.{page_cursor}~{page_cursor + 1}</span>
                </div>"""
            )
            page_cursor += 2
        toc_blocks.append(
            f"""<div class="toc-group">
              <div class="toc-group-title">{esc(grp_title)}</div>
              {''.join(rows)}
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

    # 2 pages per unit
    unit_pages = []
    cur_p = 4
    for idx, u in enumerate(units, start=1):
        exp = UNIT_EXPANSIONS[u["id"]]
        slot = u.get("examSlot") or u["track"]

        # Page A: 5 short core sentences (IM~IH)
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

        unit_pages.append(
            f"""<section class="page unit-page">
              <div class="chapter-pill">{esc(exp['chapter'])}</div>
              <header class="unit-head">
                <div>
                  <div class="unit-kicker">{esc(u['code'])} · {esc(slot)} · STEP A (IM~IH 3초 핵심 문장)</div>
                  <h2 class="unit-title">{esc(u['title'])}</h2>
                </div>
                <div class="unit-num">p. {cur_p}</div>
              </header>
              <div class="cards">{''.join(cards)}</div>
              <footer class="page-foot">
                <span>스피킹 래더 — {esc(exp['chapter'])}</span>
                <span>p. {cur_p} / {total_pages}</span>
              </footer>
            </section>"""
        )
        cur_p += 1

        # Page B: IH~AL Long-Form Real Exam Expansion + Visual Flow + Traps + Follow-ups
        extra = UNIT_EXTRAS[u["id"]]
        swap_rows = "".join(
            f"""<div class="swap-row">
              <span class="swap-orig">{esc(orig)}</span>
              <span class="swap-arrow">→</span>
              <span class="swap-alts">{esc(alts)}</span>
            </div>"""
            for orig, alts in exp["swaps"]
        )
        trap_rows = "".join(
            f"""<div class="trap-item">
              <div class="trap-bad">✕ {esc(bad)}</div>
              <div class="trap-good">✓ {esc(good)}</div>
            </div>"""
            for bad, good in extra["traps"]
        )
        followup_rows = "".join(
            f"""<div class="fu-item">
              <div class="fu-q"><strong>Q{fi}.</strong> {esc(q)}</div>
              <div class="fu-a"><strong>A.</strong> {esc(a)}</div>
            </div>"""
            for fi, (q, a) in enumerate(extra["followups"], start=1)
        )
        long_en_html = esc(exp["long_en"]).replace("\n", "<br/>")
        long_ko_html = esc(exp["long_ko"]).replace("\n", "<br/>")

        unit_pages.append(
            f"""<section class="page expand-page">
              <div class="chapter-pill">{esc(exp['chapter'])}</div>
              <header class="unit-head">
                <div>
                  <div class="unit-kicker">{esc(u['code'])} · {esc(slot)} · STEP B ({esc(exp['level_tag'])})</div>
                  <h2 class="unit-title">{esc(u['title'])} — 실전 긴 답변 확장</h2>
                </div>
                <div class="unit-num">p. {cur_p}</div>
              </header>

              <div class="prompt-box">
                <div class="box-label">실전 기출형 질문 (EXAM PROMPT)</div>
                <div class="prompt-en">“{esc(exp['prompt_en'])}”</div>
                <div class="prompt-ko">{esc(exp['prompt_ko'])}</div>
              </div>

              <div class="flow-bar">
                <div class="flow-step"><strong>① 오프닝 필러</strong><span>3초 말문 열기</span></div>
                <div class="flow-arr">▶</div>
                <div class="flow-step"><strong>② 핵심 동사 뼈대</strong><span>앞 페이지 5문장 연결</span></div>
                <div class="flow-arr">▶</div>
                <div class="flow-step"><strong>③ 이유·디테일</strong><span>경험·감정 살 붙이기</span></div>
                <div class="flow-arr">▶</div>
                <div class="flow-step"><strong>④ 클로징 마무리</strong><span>Overall / Looking back</span></div>
              </div>

              <div class="long-box">
                <div class="box-label">IH ~ AL 실전 긴 답변 모범 스크립트</div>
                <div class="long-en">{long_en_html}</div>
                <div class="long-ko">{long_ko_html}</div>
              </div>

              <div class="mid-grid">
                <div class="swap-box">
                  <div class="box-label">내 상황에 맞게 단어 교체 (SWAP)</div>
                  <div class="swap-list">{swap_rows}</div>
                </div>
                <div class="trap-box">
                  <div class="box-label">한국인 감점 주의보 (콩글리시 → 원어민)</div>
                  <div class="trap-list">{trap_rows}</div>
                </div>
              </div>

              <div class="fu-box">
                <div class="box-label">실전 꼬리질문 &amp; 10초 즉석 대응 (FOLLOW-UP Q&amp;A)</div>
                <div class="fu-list">{followup_rows}</div>
              </div>

              <div class="check-strip">
                <span><strong>실전 3회독 체크:</strong></span>
                <span>☐ 1회독: 원어민처럼 소리 내어 읽기</span>
                <span>☐ 2회독: 한글만 보고 40초 말하기</span>
                <span>☐ 3회독: 내 단어 갈아 끼워 녹음</span>
              </div>

              <footer class="page-foot">
                <span>스피킹 래더 — {esc(exp['chapter'])}</span>
                <span>p. {cur_p} / {total_pages}</span>
              </footer>
            </section>"""
        )
        cur_p += 1

    # Cheat Sheet Page
    cheat_blocks = []
    for c_title, pairs in spec["cheat_sections"]:
        c_rows = "".join(
            f"""<div class="cheat-row">
              <span class="cheat-en">{esc(en)}</span>
              <span class="cheat-ko">{esc(ko)}</span>
            </div>"""
            for en, ko in pairs
        )
        cheat_blocks.append(
            f"""<div class="cheat-card">
              <h3>{esc(c_title)}</h3>
              <div class="cheat-list">{c_rows}</div>
            </div>"""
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
      padding: 14mm 16mm 13mm;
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
    .cover-main {{ margin-top: 16mm; }}
    .cover-en {{
      font-family: "Outfit", sans-serif;
      font-size: 14px;
      font-weight: 700;
      letter-spacing: 0.14em;
      color: #bfdbfe;
      margin-bottom: 10px;
    }}
    .cover h1 {{
      margin: 0;
      font-size: 37px;
      line-height: 1.24;
      font-weight: 800;
      letter-spacing: -0.03em;
    }}
    .cover-sub {{
      margin-top: 16px;
      font-size: 15.5px;
      line-height: 1.65;
      color: rgba(255,255,255,0.92);
      max-width: 158mm;
    }}
    .cover-box {{
      margin-top: 20mm;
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
      font-size: 22px;
      font-weight: 800;
      color: #99f6e4;
    }}
    .cover-stat span {{ font-size: 11.5px; color: rgba(255,255,255,0.88); }}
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
    .intro-block {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 12px;
      padding: 12px 14px;
      margin-bottom: 10px;
    }}
    .intro-block h3 {{ margin: 0 0 6px; font-size: 13.5px; font-weight: 800; color: {accent}; }}
    .intro-block p {{ margin: 0; font-size: 11.5px; line-height: 1.6; color: #1e293b; }}
    .intro-table {{ display: flex; flex-direction: column; gap: 5px; margin-top: 8px; }}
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
    .intro-goals {{ margin: 4px 0 0; padding-left: 16px; font-size: 11.5px; line-height: 1.65; color: #1e293b; }}

    /* Grouped TOC */
    .toc-group {{ margin-bottom: 6px; }}
    .toc-group-title {{
      font-size: 11px;
      font-weight: 800;
      color: #ffffff;
      background: {accent};
      padding: 4px 9px;
      border-radius: 6px;
      margin-bottom: 2px;
    }}
    .toc-item {{
      display: flex;
      align-items: center;
      gap: 7px;
      padding: 3.3px 8px;
      border-bottom: 1px solid #e2e8f0;
      font-size: 10.5px;
    }}
    .toc-code {{ font-family: "Outfit", sans-serif; font-weight: 800; color: {accent}; width: 52px; flex-shrink: 0; }}
    .toc-slot {{
      background: {accent_soft};
      color: {accent};
      font-weight: 700;
      font-size: 10px;
      padding: 2px 6px;
      border-radius: 5px;
      width: 112px;
      text-align: center;
      flex-shrink: 0;
    }}
    .toc-title {{ flex: 1; font-weight: 600; color: #0f172a; }}
    .toc-pg {{ font-family: "Outfit", sans-serif; font-size: 10.5px; font-weight: 700; color: #64748b; flex-shrink: 0; }}

    /* Unit Pages */
    .chapter-pill {{
      align-self: flex-start;
      font-size: 10px;
      font-weight: 800;
      color: {accent};
      background: {accent_soft};
      padding: 2.5px 9px;
      border-radius: 999px;
      margin-bottom: 5px;
    }}
    .unit-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      border-bottom: 2.5px solid {accent};
      padding-bottom: 6px;
      margin-bottom: 9px;
    }}
    .unit-kicker {{ font-size: 10px; font-weight: 700; color: {accent}; }}
    .unit-title {{ margin: 2px 0 0; font-size: 18px; font-weight: 800; letter-spacing: -0.02em; }}
    .unit-num {{ font-family: "Outfit", sans-serif; font-size: 12px; font-weight: 800; color: #64748b; }}
    .cards {{ display: flex; flex-direction: column; gap: 7.5px; flex: 1; }}
    .sent-card {{
      border: 1px solid #dce5e3;
      border-radius: 10px;
      padding: 8px 11px;
      background: #fbfdfc;
    }}
    .sent-head {{ display: flex; align-items: baseline; gap: 7px; }}
    .sent-no {{
      font-family: "Outfit", sans-serif;
      font-size: 10.5px;
      font-weight: 800;
      color: #ffffff;
      background: {accent};
      padding: 1px 6px;
      border-radius: 5px;
      flex-shrink: 0;
    }}
    .sent-ko {{ font-size: 12px; font-weight: 700; color: #1e293b; }}
    .sent-en {{
      font-family: "Outfit", sans-serif;
      font-size: 13.5px;
      font-weight: 700;
      color: {accent_dark};
      margin: 3.5px 0 5.5px;
    }}
    .ladder-grid {{ display: flex; gap: 5px; margin-bottom: 5px; }}
    .ladder-step {{ flex: 1; min-width: 0; background: #f1f5f9; border-radius: 6px; padding: 4px 6px; display: flex; flex-direction: column; gap: 1px; }}
    .st-num {{ font-family: "Outfit", sans-serif; font-size: 8.5px; font-weight: 800; color: {accent}; }}
    .st-ko {{ font-size: 9.5px; color: #475569; }}
    .st-en {{ font-family: "Outfit", sans-serif; font-size: 10px; font-weight: 700; color: #0f172a; }}
    .sent-pt {{ font-size: 9.8px; color: #334155; background: {accent_soft}; border-radius: 5px; padding: 3px 7px; }}
    .sent-pt strong {{ font-family: "Outfit", sans-serif; color: {accent}; margin-right: 4px; }}

    /* Page B: Long-form Expansion (Dense Magazine Layout) */
    .box-label {{
      font-family: "Outfit", "IBM Plex Sans KR", sans-serif;
      font-size: 9.5px;
      font-weight: 800;
      color: {accent};
      letter-spacing: 0.03em;
      margin-bottom: 4px;
    }}
    .prompt-box {{
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-left: 4px solid {accent};
      border-radius: 9px;
      padding: 8px 11px;
      margin-bottom: 8px;
    }}
    .prompt-en {{ font-family: "Outfit", sans-serif; font-size: 12.5px; font-weight: 700; color: #0f172a; line-height: 1.4; }}
    .prompt-ko {{ font-size: 11px; color: #475569; margin-top: 2px; }}
    .flow-bar {{
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 4px;
      margin-bottom: 8px;
    }}
    .flow-step {{
      flex: 1;
      background: {accent_soft};
      border: 1px solid {accent};
      border-radius: 8px;
      padding: 5px 6px;
      text-align: center;
    }}
    .flow-step strong {{ display: block; font-size: 10px; font-weight: 800; color: {accent_dark}; }}
    .flow-step span {{ display: block; font-size: 8.8px; color: #475569; margin-top: 1px; }}
    .flow-arr {{ font-size: 10px; color: {accent}; font-weight: 800; flex-shrink: 0; }}
    .long-box {{
      background: #ffffff;
      border: 1.5px solid {accent};
      border-radius: 10px;
      padding: 10px 12px;
      margin-bottom: 8px;
    }}
    .long-en {{
      font-family: "Outfit", sans-serif;
      font-size: 12.2px;
      font-weight: 600;
      line-height: 1.56;
      color: #0f172a;
      margin-bottom: 7px;
    }}
    .long-ko {{
      font-size: 11px;
      line-height: 1.54;
      color: #334155;
      background: {accent_soft};
      border-radius: 7px;
      padding: 7.5px 10px;
    }}
    .mid-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 8px;
      margin-bottom: 8px;
    }}
    .swap-box, .trap-box {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 9px;
      padding: 8px 10px;
    }}
    .swap-list, .trap-list {{ display: flex; flex-direction: column; gap: 5px; }}
    .swap-row {{ font-size: 10px; line-height: 1.4; }}
    .swap-orig {{
      font-family: "Outfit", sans-serif;
      font-weight: 700;
      color: {accent_dark};
      background: {accent_soft};
      padding: 1px 5px;
      border-radius: 4px;
    }}
    .swap-arrow {{ color: #94a3b8; font-weight: 700; margin: 0 3px; }}
    .swap-alts {{ font-family: "Outfit", "IBM Plex Sans KR", sans-serif; color: #334155; }}
    .trap-item {{
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 6px;
      padding: 4.5px 7px;
      font-family: "Outfit", sans-serif;
      font-size: 9.8px;
      line-height: 1.4;
    }}
    .trap-bad {{ color: #dc2626; text-decoration: line-through; }}
    .trap-good {{ color: #0f7b6c; font-weight: 700; margin-top: 1px; }}
    .fu-box {{
      background: #f8fafc;
      border: 1px solid #cbd5e1;
      border-radius: 9px;
      padding: 8px 11px;
      margin-bottom: 8px;
    }}
    .fu-list {{ display: flex; flex-direction: column; gap: 6px; }}
    .fu-item {{
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 7px;
      padding: 6px 9px;
      font-family: "Outfit", "IBM Plex Sans KR", sans-serif;
      font-size: 10.6px;
      line-height: 1.45;
    }}
    .fu-q {{ color: #0f172a; font-weight: 700; }}
    .fu-q strong {{ color: {accent}; }}
    .fu-a {{ color: #334155; margin-top: 2px; }}
    .fu-a strong {{ color: {accent_dark}; }}
    .check-strip {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      background: #0f172a;
      color: #f8fafc;
      border-radius: 8px;
      padding: 6.5px 12px;
      font-size: 10px;
      margin-bottom: 6px;
    }}
    .check-strip strong {{ color: #5eead4; }}

    /* Cheat Sheet Page */
    .cheat-card {{
      background: #f8fafc;
      border: 1px solid #e2e8f0;
      border-radius: 11px;
      padding: 11px 14px;
      margin-bottom: 10px;
    }}
    .cheat-card h3 {{ margin: 0 0 7px; font-size: 13px; font-weight: 800; color: {accent}; }}
    .cheat-list {{ display: flex; flex-direction: column; gap: 5px; }}
    .cheat-row {{
      display: flex;
      justify-content: space-between;
      align-items: baseline;
      gap: 10px;
      background: #ffffff;
      border: 1px solid #e2e8f0;
      border-radius: 7px;
      padding: 6px 10px;
    }}
    .cheat-en {{ font-family: "Outfit", sans-serif; font-size: 12px; font-weight: 700; color: #0f172a; }}
    .cheat-ko {{ font-size: 11px; color: #475569; text-align: right; }}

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
  <!-- p.1 COVER -->
  <section class="page cover">
    <div>
      <span class="cover-badge">전용 3초 스피킹 훈련 웹앱(원어민 음성 + 음성인식) 평생 포함</span>
      <div class="cover-main">
        <div class="cover-en">{esc(spec['en_kicker'])}</div>
        <h1>{spec['title_html']}</h1>
        <p class="cover-sub">{spec['subtitle_html']}</p>
        <div class="cover-box">
          <div class="cover-stat"><strong>{total_sent}문장 + {len(units)}편</strong><span>짧은 3초 어순 + 긴 AL 답변</span></div>
          <div class="cover-stat"><strong>총 {total_pages}페이지</strong><span>주제별 2페이지 확장 구성</span></div>
          <div class="cover-stat"><strong>전용 웹앱</strong><span>원어민 음성 + 직접 말하기</span></div>
        </div>
      </div>
    </div>
    <div class="cover-foot">
      <div>100% 자체 제작 오리지널 예문 · 2026 완전판</div>
      <div style="font-family:'Outfit',sans-serif;font-weight:700;">{esc(spec['web_url'])}</div>
    </div>
  </section>

  <!-- p.2 FRONT INTRO -->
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
      <span>p. 2 / {total_pages}</span>
    </footer>
  </section>

  <!-- p.3 TOPIC-GROUPED TOC -->
  <section class="page">
    <h2 class="sec-title" style="font-size:20px;">{esc(spec['guide_title'])}</h2>
    <p style="font-size:12px;color:#475569;margin:0 0 12px;">
      각 주제는 <strong>① IM~IH 짧은 3초 어순 사다리(5문장)</strong>와 <strong>② IH~AL 실전 긴 답변 확장 + 단어 교체표</strong>의 2페이지 세트로 구성되어 있습니다.
    </p>
    {''.join(toc_blocks)}
    <footer class="page-foot">
      <span>{esc(spec['routine'])}</span>
      <span>p. 3 / {total_pages}</span>
    </footer>
  </section>

  <!-- 2 PAGES PER UNIT -->
  {''.join(unit_pages)}

  <!-- CHEAT SHEET PAGE -->
  <section class="page">
    <h2 class="sec-title" style="font-size:20px;">{esc(spec['cheat_title'])}</h2>
    <p style="font-size:12px;color:#475569;margin:0 0 12px;">{esc(spec['cheat_sub'])}</p>
    {''.join(cheat_blocks)}
    <footer class="page-foot">
      <span>스피킹 래더 — 실전 만능 치트시트</span>
      <span>p. {total_pages - 1} / {total_pages}</span>
    </footer>
  </section>

  <!-- FINAL PAGE: COMPANION WEB APP -->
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
            <p>짧은 3초 문장을 웹앱으로 체화한 뒤, 전자책의 IH·AL 긴 답변 페이지로 40초 실전 말하기를 완성하세요.</p>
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
        total_p = 3 + len(units) * 2 + 2
        print(f"Generated [{spec['id']}]: {pdf_out.name} ({total_p} pages, {kb:.1f} KB)")


if __name__ == "__main__":
    main()
