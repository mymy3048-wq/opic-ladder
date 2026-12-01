"""Generate Kmong (652x488) & SmartStore (1000x1000) thumbnails + PDF sample preview PNGs
for both OPIc (Main) and Foreign Interview editions.

Outputs into launch_pack/:
  - opic_kmong_652x488.png
  - opic_smartstore_1000x1000.png
  - opic_preview_stepA.png
  - opic_preview_stepB.png
  - interview_kmong_652x488.png
  - interview_smartstore_1000x1000.png
  - interview_preview_stepA.png
  - interview_preview_stepB.png
"""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
EBOOK_DIR = ROOT / "ebook"
OUT_DIR = ROOT / "launch_pack"
TMP_DIR = OUT_DIR / "_tmp"

CHROME_CANDIDATES = [
    Path(r"C:\Program Files\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe"),
    Path(r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe"),
    Path(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"),
]

THUMBS = [
    {
        "id": "opic",
        "bg": "linear-gradient(145deg, #063b35 0%, #0f7b6c 55%, #0a5248 100%)",
        "accent": "#5eead4",
        "badge": "PDF 27p 전자책 + 전용 음성인식 웹앱 평생 포함",
        "kicker": "2026 오픽(OPIc) IH · AL 15문제 실전 콤보",
        "title": "3초 만에 터지는<br/>오픽 어순 사다리",
        "bullets": [
            "Q1~Q15 출제 공식 · 서베이 주제별 11유닛",
            "짧은 핵심 문장(IM~IH) + 40초 긴 답변(AL)",
            "원어민 음성 + 🎙️ 직접 말하기 웹앱 무료 포함",
        ],
        "price_tag": "런칭 특가 9,900원",
    },
    {
        "id": "interview",
        "bg": "linear-gradient(145deg, #172554 0%, #1d4ed8 55%, #1e3a8a 100%)",
        "accent": "#93c5fd",
        "badge": "PDF 23p 전자책 + 전용 음성인식 웹앱 평생 포함",
        "kicker": "2026 외국계 영어 면접 · 실무 9단계",
        "title": "3초 만에 답하는<br/>영어 면접 STAR 공식",
        "bullets": [
            "1분 자기소개 · 지원동기 · STAR 성과 · 연봉 협상",
            "짧은 핵심 동사 + 45초 실전 모범 답변 & 꼬리질문",
            "원어민 음성 + 🎙️ 직접 말하기 웹앱 무료 포함",
        ],
        "price_tag": "런칭 특가 9,900원",
    },
]


def find_browser():
    for p in CHROME_CANDIDATES:
        if p.exists():
            return p
    return None


def thumb_html(spec, w, h):
    is_sq = w == h
    title_sz = 64 if is_sq else 44
    kicker_sz = 24 if is_sq else 16
    badge_sz = 20 if is_sq else 13.5
    bullet_sz = 24 if is_sq else 15.5
    pad = "64px 60px" if is_sq else "34px 38px"
    bullets_html = "".join(f"<li>{b}</li>" for b in spec["bullets"])
    return f"""<!doctype html>
<html lang="ko">
<head>
  <meta charset="utf-8" />
  <link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@500;700;800&family=Outfit:wght@700;800&display=swap" />
  <style>
    * {{ box-sizing: border-box; margin: 0; padding: 0; }}
    body {{
      width: {w}px;
      height: {h}px;
      overflow: hidden;
      background: {spec['bg']};
      color: #ffffff;
      font-family: "IBM Plex Sans KR", "Malgun Gothic", sans-serif;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      padding: {pad};
      position: relative;
    }}
    .glow {{
      position: absolute;
      right: -80px;
      top: -80px;
      width: {int(w * 0.55)}px;
      height: {int(w * 0.55)}px;
      border-radius: 999px;
      background: radial-gradient(circle, rgba(255,255,255,0.16) 0%, rgba(255,255,255,0) 70%);
      pointer-events: none;
    }}
    .badge {{
      align-self: flex-start;
      background: rgba(255,255,255,0.16);
      border: 1.5px solid rgba(255,255,255,0.35);
      border-radius: 999px;
      padding: { '10px 24px' if is_sq else '6px 15px' };
      font-size: {badge_sz}px;
      font-weight: 700;
      color: {spec['accent']};
    }}
    .kicker {{
      font-size: {kicker_sz}px;
      font-weight: 700;
      color: rgba(255,255,255,0.86);
      margin-top: { '28px' if is_sq else '14px' };
      letter-spacing: -0.01em;
    }}
    h1 {{
      font-size: {title_sz}px;
      font-weight: 800;
      line-height: 1.18;
      letter-spacing: -0.03em;
      margin-top: { '12px' if is_sq else '6px' };
    }}
    ul {{
      list-style: none;
      display: flex;
      flex-direction: column;
      gap: { '14px' if is_sq else '8px' };
      margin-top: { '34px' if is_sq else '18px' };
      background: rgba(0,0,0,0.22);
      border: 1px solid rgba(255,255,255,0.18);
      border-radius: 16px;
      padding: { '26px 28px' if is_sq else '14px 18px' };
    }}
    li {{
      font-size: {bullet_sz}px;
      font-weight: 600;
      line-height: 1.4;
      display: flex;
      align-items: center;
      gap: 10px;
    }}
    li::before {{
      content: "✓";
      color: {spec['accent']};
      font-weight: 800;
      flex-shrink: 0;
    }}
    .foot {{
      display: flex;
      justify-content: space-between;
      align-items: center;
      margin-top: { '26px' if is_sq else '14px' };
    }}
    .brand {{
      font-family: "Outfit", "IBM Plex Sans KR", sans-serif;
      font-size: { '22px' if is_sq else '14px' };
      font-weight: 800;
      color: rgba(255,255,255,0.85);
    }}
    .price {{
      background: {spec['accent']};
      color: #0f172a;
      font-weight: 800;
      font-size: { '24px' if is_sq else '15px' };
      padding: { '10px 24px' if is_sq else '6px 15px' };
      border-radius: 999px;
    }}
  </style>
</head>
<body>
  <div class="glow"></div>
  <div>
    <div class="badge">{spec['badge']}</div>
    <div class="kicker">{spec['kicker']}</div>
    <h1>{spec['title']}</h1>
    <ul>{bullets_html}</ul>
  </div>
  <div class="foot">
    <div class="brand">SPEAKING LADDER · 무료 10문장 체험 가능</div>
    <div class="price">{spec['price_tag']}</div>
  </div>
</body>
</html>"""


def screenshot(browser, html_path, out_png, w, h, scale=1):
    cmd = [
        str(browser),
        "--headless=new",
        "--disable-gpu",
        "--hide-scrollbars",
        f"--window-size={w},{h}",
        f"--force-device-scale-factor={scale}",
        f"--screenshot={out_png}",
        html_path.resolve().as_uri(),
    ]
    subprocess.check_call(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)


def extract_preview_page(src_html_path, page_index, out_html_path):
    """Extract a single .page section (0-based) from the generated ebook HTML for crisp PNG preview."""
    raw = src_html_path.read_text(encoding="utf-8")
    head_end = raw.index("</head>") + len("</head>")
    head = raw[:head_end]
    # Split sections
    marker = '<section class="page'
    parts = raw.split(marker)
    # parts[0] is before first section; parts[1] is page 0 (cover), parts[4] is page 3 (p.4 Step A), parts[5] is page 4 (p.5 Step B)
    target = marker + parts[page_index + 1]
    target = target[: target.index("</section>") + len("</section>")]
    # Wrap cleanly at 794x1123 (A4 @ 96dpi)
    extra_css = "<style>body{background:#e2e8f0;margin:0;} .page{width:794px!important;height:1123px!important;box-shadow:none;}</style>"
    out_html_path.write_text(head.replace("</head>", extra_css + "</head>") + "<body>" + target + "</body></html>", encoding="utf-8")


def main():
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    TMP_DIR.mkdir(parents=True, exist_ok=True)
    browser = find_browser()
    if not browser:
        print("Chrome/Edge not found.", file=sys.stderr)
        sys.exit(1)

    for spec in THUMBS:
        # Kmong 652x488 (rendered at 2x scale for crispness, or 1x exact 652x488)
        km_html = TMP_DIR / f"{spec['id']}_kmong.html"
        km_html.write_text(thumb_html(spec, 652, 488), encoding="utf-8")
        km_png = OUT_DIR / f"{spec['id']}_kmong_652x488.png"
        screenshot(browser, km_html, km_png, 652, 488, scale=1)
        print("Created:", km_png.name)

        # SmartStore 1000x1000
        ss_html = TMP_DIR / f"{spec['id']}_ss.html"
        ss_html.write_text(thumb_html(spec, 1000, 1000), encoding="utf-8")
        ss_png = OUT_DIR / f"{spec['id']}_smartstore_1000x1000.png"
        screenshot(browser, ss_html, ss_png, 1000, 1000, scale=1)
        print("Created:", ss_png.name)

    # Extract actual PDF sample pages (p.4 Step A & p.5 Step B)
    preview_jobs = [
        ("opic", EBOOK_DIR / "스피킹래더_오픽_IH_AL_15문제_실전콤보.html"),
        ("interview", EBOOK_DIR / "스피킹래더_외국계_영어면접_실무.html"),
    ]
    for pid, src in preview_jobs:
        for label, p_idx in [("stepA", 3), ("stepB", 4)]:
            p_html = TMP_DIR / f"{pid}_{label}.html"
            extract_preview_page(src, p_idx, p_html)
            p_png = OUT_DIR / f"{pid}_preview_{label}.png"
            screenshot(browser, p_html, p_png, 794, 1123, scale=1)
            print("Created:", p_png.name)


if __name__ == "__main__":
    main()
