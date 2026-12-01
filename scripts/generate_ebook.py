"""Generate a commercial-grade printable A4 PDF ebook from data.js.

Outputs:
  ebook/speaking-ladder-100.html
  ebook/스피킹래더_오픽_영어면접_100문장.pdf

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
HTML_OUT = EBOOK_DIR / "speaking-ladder-100.html"
PDF_OUT = EBOOK_DIR / "스피킹래더_오픽_영어면접_100문장.pdf"

WEB_APP_URL = "https://opic-ladder.pages.dev"
BUYER_CODE = "OPIC-PRO-2026"

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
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


def build_html(data):
    units = data["units"]
    total_sent = sum(len(u["sentences"]) for u in units)

    toc_rows = []
    for u in units:
        toc_rows.append(
            f"""<div class="toc-item">
              <span class="toc-code">{esc(u['code'])}</span>
              <span class="toc-track">{esc(u['track'])}</span>
              <span class="toc-title">{esc(u['title'])}</span>
              <span class="toc-lvl">{esc(u['level'])}</span>
            </div>"""
        )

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
        unit_pages.append(
            f"""<section class="page unit-page">
              <header class="unit-head">
                <div>
                  <div class="unit-kicker">{esc(u['code'])} · {esc(u['track'])} · {esc(u['level'])}</div>
                  <h2 class="unit-title">{esc(u['title'])}</h2>
                </div>
                <div class="unit-num">{idx:02d} / {len(units):02d}</div>
              </header>
              <div class="cards">{''.join(cards)}</div>
              <footer class="page-foot">
                <span>스피킹 래더 100 — 오픽 IH·AL &amp; 외국계 영어 면접</span>
                <span>전용 훈련 웹앱: {WEB_APP_URL}</span>
              </footer>
            </section>"""
        )

    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <title>스피킹 래더 100 — 오픽 IH·AL &amp; 외국계 영어 면접 3초 어순 확장</title>
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@400;500;600;700&family=Outfit:wght@600;700;800&display=swap" />
  <style>
    @page {{
      size: A4 portrait;
      margin: 0;
    }}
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

    /* Cover */
    .cover {{
      background: linear-gradient(155deg, #0b4f46 0%, #0f7b6c 55%, #134e4a 100%);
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
      letter-spacing: 0.04em;
    }}
    .cover-main {{
      margin-top: 18mm;
    }}
    .cover-en {{
      font-family: "Outfit", sans-serif;
      font-size: 16px;
      font-weight: 700;
      letter-spacing: 0.16em;
      color: #99f6e4;
      margin-bottom: 10px;
    }}
    .cover h1 {{
      margin: 0;
      font-size: 40px;
      line-height: 1.2;
      font-weight: 800;
      letter-spacing: -0.03em;
    }}
    .cover-sub {{
      margin-top: 16px;
      font-size: 17px;
      line-height: 1.6;
      color: #e2f5f2;
      max-width: 155mm;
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
      font-size: 24px;
      font-weight: 800;
      color: #5eead4;
    }}
    .cover-stat span {{
      font-size: 12px;
      color: #e2f5f2;
    }}
    .cover-foot {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      border-top: 1px solid rgba(255,255,255,0.24);
      padding-top: 14px;
      font-size: 12px;
      color: #ccfbf1;
    }}

    /* Guide & TOC Page */
    .sec-title {{
      font-size: 20px;
      font-weight: 800;
      color: #0f7b6c;
      margin: 0 0 10px;
      letter-spacing: -0.02em;
    }}
    .guide-grid {{
      display: grid;
      grid-template-columns: repeat(3, 1fr);
      gap: 10px;
      margin-bottom: 14px;
    }}
    .guide-card {{
      background: #f4f7f6;
      border: 1px solid #d9e6e3;
      border-radius: 10px;
      padding: 11px 12px;
    }}
    .guide-card strong {{
      display: block;
      font-size: 12.5px;
      color: #0f7b6c;
      margin-bottom: 4px;
    }}
    .guide-card p {{
      margin: 0;
      font-size: 11px;
      line-height: 1.5;
      color: #334155;
    }}
    .toc-grid {{
      display: grid;
      grid-template-columns: 1fr 1fr;
      gap: 6px 12px;
    }}
    .toc-item {{
      display: flex;
      align-items: center;
      gap: 6px;
      padding: 5.5px 8px;
      border-bottom: 1px solid #e2e8f0;
      font-size: 11px;
    }}
    .toc-code {{
      font-family: "Outfit", sans-serif;
      font-weight: 800;
      color: #0f7b6c;
      width: 48px;
      flex-shrink: 0;
    }}
    .toc-track {{
      background: #e6f5f2;
      color: #0f7b6c;
      font-weight: 700;
      font-size: 9.5px;
      padding: 1px 5px;
      border-radius: 4px;
      flex-shrink: 0;
    }}
    .toc-title {{
      flex: 1;
      font-weight: 600;
      color: #0f172a;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }}
    .toc-lvl {{
      font-size: 9.5px;
      color: #64748b;
      flex-shrink: 0;
    }}

    /* Unit Pages */
    .unit-head {{
      display: flex;
      justify-content: space-between;
      align-items: flex-end;
      border-bottom: 2.5px solid #0f7b6c;
      padding-bottom: 7px;
      margin-bottom: 10px;
    }}
    .unit-kicker {{
      font-size: 10.5px;
      font-weight: 700;
      color: #0f7b6c;
      letter-spacing: 0.02em;
    }}
    .unit-title {{
      margin: 2px 0 0;
      font-size: 19px;
      font-weight: 800;
      letter-spacing: -0.02em;
    }}
    .unit-num {{
      font-family: "Outfit", sans-serif;
      font-size: 13px;
      font-weight: 800;
      color: #64748b;
    }}
    .cards {{
      display: flex;
      flex-direction: column;
      gap: 8px;
      flex: 1;
    }}
    .sent-card {{
      border: 1px solid #dce5e3;
      border-radius: 10px;
      padding: 8.5px 11px;
      background: #fbfdfc;
    }}
    .sent-head {{
      display: flex;
      align-items: baseline;
      gap: 7px;
    }}
    .sent-no {{
      font-family: "Outfit", sans-serif;
      font-size: 11px;
      font-weight: 800;
      color: #ffffff;
      background: #0f7b6c;
      padding: 1px 6px;
      border-radius: 5px;
      flex-shrink: 0;
    }}
    .sent-ko {{
      font-size: 12.5px;
      font-weight: 700;
      color: #1e293b;
    }}
    .sent-en {{
      font-family: "Outfit", sans-serif;
      font-size: 14px;
      font-weight: 700;
      color: #0b4f46;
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
    .st-num {{
      font-family: "Outfit", sans-serif;
      font-size: 8.5px;
      font-weight: 800;
      color: #1d4ed8;
    }}
    .st-ko {{
      font-size: 9.5px;
      color: #475569;
    }}
    .st-en {{
      font-family: "Outfit", sans-serif;
      font-size: 10.5px;
      font-weight: 700;
      color: #0f172a;
    }}
    .sent-pt {{
      font-size: 10px;
      color: #334155;
      background: #e6f5f2;
      border-radius: 5px;
      padding: 3.5px 7px;
    }}
    .sent-pt strong {{
      font-family: "Outfit", sans-serif;
      color: #0f7b6c;
      margin-right: 4px;
    }}
    .page-foot {{
      margin-top: auto;
      padding-top: 7px;
      border-top: 1px solid #e2e8f0;
      display: flex;
      justify-content: space-between;
      font-size: 9.5px;
      color: #64748b;
    }}

    /* Back Cover / Companion Web App Guide */
    .webapp-page {{
      justify-content: space-between;
    }}
    .code-card {{
      background: #0f172a;
      color: #ffffff;
      border-radius: 16px;
      padding: 22px 24px;
      margin: 14px 0;
      text-align: center;
    }}
    .code-card .label {{
      font-size: 12px;
      color: #94a3b8;
      margin-bottom: 6px;
    }}
    .code-card .code {{
      font-family: "Outfit", sans-serif;
      font-size: 32px;
      font-weight: 800;
      letter-spacing: 0.1em;
      color: #5eead4;
      margin: 4px 0 8px;
    }}
    .code-card .url {{
      font-family: "Outfit", sans-serif;
      font-size: 15px;
      color: #e2e8f0;
    }}
    .step-list {{
      display: flex;
      flex-direction: column;
      gap: 10px;
      margin: 12px 0;
    }}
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
      background: #0f7b6c;
      color: #fff;
      font-family: "Outfit", sans-serif;
      font-weight: 800;
      font-size: 13px;
      display: grid;
      place-items: center;
      flex-shrink: 0;
    }}
    .step-row strong {{
      display: block;
      font-size: 13px;
      margin-bottom: 2px;
    }}
    .step-row p {{
      margin: 0;
      font-size: 11.5px;
      color: #475569;
      line-height: 1.5;
    }}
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
  <!-- COVER -->
  <section class="page cover">
    <div>
      <span class="cover-badge">전용 3초 스피킹 훈련 웹앱 평생 이용권 포함</span>
      <div class="cover-main">
        <div class="cover-en">SPEAKING LADDER 100</div>
        <h1>오픽 IH·AL &amp; 외국계 면접<br/>3초 어순 확장 100문장</h1>
        <p class="cover-sub">
          머릿속 한국어를 3초 안에 원어민 어순으로 꺼내는 3단계 문장 사다리 훈련서.<br/>
          PDF로 뼈대를 이해하고, 전용 웹앱의 원어민 음성과 음성인식 모드로 입에 바로 붙이세요.
        </p>
        <div class="cover-box">
          <div class="cover-stat"><strong>100문장</strong><span>오픽 50 + 면접·실무 50</span></div>
          <div class="cover-stat"><strong>3단계 사다리</strong><span>동사 핵심 → 뒤로 확장</span></div>
          <div class="cover-stat"><strong>전용 웹앱</strong><span>원어민 음성 + 직접 말하기</span></div>
        </div>
      </div>
    </div>
    <div class="cover-foot">
      <div>100% 자체 제작 오리지널 예문 · 2026 개정판</div>
      <div style="font-family:'Outfit',sans-serif;font-weight:700;">{WEB_APP_URL}</div>
    </div>
  </section>

  <!-- GUIDE & TOC -->
  <section class="page">
    <h2 class="sec-title">1. 왜 3단계 어순 확장 사다리인가?</h2>
    <div class="guide-grid">
      <div class="guide-card">
        <strong>STEP 1 · 핵심 동사 먼저</strong>
        <p>한국인은 주어 뒤에 수식어를 붙이다 말문이 막힙니다. 2~3단어 동사 뼈대(I've worked / I analyze)부터 1초 만에 꺼냅니다.</p>
      </div>
      <div class="guide-card">
        <strong>STEP 2~3 · 뒤로 이어 붙이기</strong>
        <p>앞 문장은 고정한 채 장소·대상·이유·시간을 왼쪽에서 오른쪽으로만 덧붙여, 긴 문장도 끊기지 않고 말하게 만듭니다.</p>
      </div>
      <div class="guide-card">
        <strong>전용 웹앱 · 3초 음성인식 체화</strong>
        <p>눈으로만 읽으면 시험장에서 안 나옵니다. 전용 웹앱의 3초 카운트다운 + 🎙️ 직접 말하기 모드로 입 근육을 훈련하세요.</p>
      </div>
    </div>

    <h2 class="sec-title" style="margin-top:4px;">2. 전체 목차 (20유닛 · {total_sent}문장)</h2>
    <div class="toc-grid">
      {''.join(toc_rows)}
    </div>

    <footer class="page-foot">
      <span>스피킹 래더 100 — 2주 완성 권장 루틴: 하루 2유닛 (PDF 5분 + 전용 웹앱 말하기 10분)</span>
      <span>p. 2</span>
    </footer>
  </section>

  <!-- 20 UNIT PAGES -->
  {''.join(unit_pages)}

  <!-- COMPANION WEB APP ACCESS -->
  <section class="page webapp-page">
    <div>
      <h2 class="sec-title" style="font-size:23px;">구매자 전용 3초 스피킹 훈련 웹앱 이용 안내</h2>
      <p style="font-size:13px;color:#334155;line-height:1.65;margin:0 0 12px;">
        이 전자책을 구매하신 분께는 책에 수록된 <strong>100문장 전체의 원어민 Neural 음성(한국어·미국 영어)</strong>과
        <strong>블록 조립 / 🎙️ 직접 말하기(음성인식)</strong> 훈련을 평생 무제한으로 사용할 수 있는 전용 웹앱이 함께 제공됩니다.
      </p>

      <div class="code-card">
        <div class="label">전용 훈련 웹앱 접속 주소</div>
        <div class="url">{WEB_APP_URL}</div>
        <div class="label" style="margin-top:14px;">구매자 전용 전체 해제 인증 코드</div>
        <div class="code">{BUYER_CODE}</div>
        <div class="label" style="margin-bottom:0;">PC · 아이폰 · 안드로이드 별도 설치 없이 브라우저에서 바로 실행</div>
      </div>

      <div class="step-list">
        <div class="step-row">
          <div class="step-circle">1</div>
          <div>
            <strong>웹앱 접속 후 우측 상단 [📘 전자책 인증] 클릭</strong>
            <p>크롬(Chrome), 엣지(Edge), 사파리(Safari)에서 위 주소로 접속해 우측 상단의 인증 버튼을 누릅니다.</p>
          </div>
        </div>
        <div class="step-row">
          <div class="step-circle">2</div>
          <div>
            <strong>인증 코드 입력 → 20유닛(100문장) 즉시 평생 해제</strong>
            <p>위 인증 코드를 입력하면 기기에 자동 저장되어 다음 방문 시에도 로그인 없이 바로 이어서 훈련할 수 있습니다.</p>
          </div>
        </div>
        <div class="step-row">
          <div class="step-circle">3</div>
          <div>
            <strong>1회독은 [🧩 블록 조립], 2회독은 [🎙️ 직접 말하기] 추천</strong>
            <p>처음에는 함정 단어를 피하며 어순을 익히고, 익숙해지면 [🎙️ 직접 말하기] 모드로 전환해 3초 안에 입으로 뱉어보세요.</p>
          </div>
        </div>
      </div>
    </div>

    <div class="copyright">
      <strong>저작권 및 이용 안내</strong><br/>
      본 전자책에 수록된 100문장과 해설, 전용 웹앱의 모든 콘텐츠는 저작권법의 보호를 받는 오리지널 저작물입니다.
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
    HTML_OUT.write_text(build_html(data), encoding="utf-8")
    print(f"Wrote HTML: {HTML_OUT}")

    browser = find_browser()
    if not browser:
        print("Chrome/Edge not found for PDF rendering.", file=sys.stderr)
        sys.exit(1)

    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--no-pdf-header-footer",
        f"--print-to-pdf={PDF_OUT}",
        HTML_OUT.resolve().as_uri(),
    ]
    subprocess.check_call(cmd)
    kb = PDF_OUT.stat().st_size / 1024
    print(f"Generated PDF: {PDF_OUT} ({kb:.1f} KB)")


if __name__ == "__main__":
    main()
