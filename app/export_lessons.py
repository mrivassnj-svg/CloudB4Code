"""
export_lessons.py
-----------------
Exports every lesson from the database to standalone HTML files
in an 'exported_lessons/' folder next to this script.

Usage:
    python3 export_lessons.py

Then open any file with:
    xdg-open exported_lessons/lesson-1.html
"""

import os
import sys
from pathlib import Path

# ── Bootstrap the app environment ─────────────────────────────────────────────
# We need SECRET_KEY and SHARED_PASSWORD set even for a DB-only read.
# Use dummy values since we're not running the web server.
os.environ.setdefault("SECRET_KEY", "export-dummy-key")
os.environ.setdefault("SHARED_PASSWORD", "export-dummy-password")

from database import SessionLocal, Lesson, init_db

# ── Output dir ────────────────────────────────────────────────────────────────
OUT_DIR = Path(__file__).resolve().parent / "exported_lessons"
OUT_DIR.mkdir(exist_ok=True)

# ── HTML template ─────────────────────────────────────────────────────────────
CSS = """
<style>
  *, *::before, *::after { box-sizing: border-box; margin: 0; padding: 0; }
  body {
    font-family: -apple-system, "Segoe UI", system-ui, sans-serif;
    font-size: 15px; line-height: 1.65; color: #1f2328; background: #fff;
    max-width: 760px; margin: 0 auto; padding: 32px 24px 64px;
  }
  h1 { font-size: 24px; font-weight: 700; margin-bottom: 6px; }
  h2 { font-size: 14px; font-weight: 700; text-transform: uppercase;
       letter-spacing: 0.06em; color: #57606a; margin: 32px 0 10px;
       border-bottom: 1px solid #e5e7eb; padding-bottom: 6px; }
  h3 { font-size: 14px; font-weight: 700; margin: 18px 0 6px; }
  p  { margin-bottom: 10px; color: #374151; }
  .meta { font-size: 12px; color: #57606a; margin-bottom: 24px; }
  .challenge {
    color: #57606a; font-size: 14px; margin-bottom: 28px;
    padding-left: 12px; border-left: 3px solid #3b82d4;
  }
  .box {
    background: #f7f8fa; border: 1px solid #e5e7eb; border-radius: 8px;
    padding: 16px 18px; margin-bottom: 20px; font-size: 14px;
  }
  .box-label {
    font-size: 11px; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.06em; color: #57606a; margin-bottom: 8px;
  }
  .story-box {
    background: #f7f8fa; border-left: 3px solid #3b82d4;
    padding: 16px 20px; border-radius: 0 8px 8px 0; margin-bottom: 24px;
    font-size: 14px;
  }
  .term-card {
    border: 1px solid #e5e7eb; border-radius: 8px;
    padding: 16px 18px; margin-bottom: 12px;
  }
  .term-word { font-size: 16px; font-weight: 700; margin-bottom: 4px; }
  .term-def  { font-size: 13px; color: #57606a; margin-bottom: 10px; }
  .term-row  {
    font-size: 12px; padding: 6px 0;
    border-top: 1px solid #f3f4f6;
    display: grid; grid-template-columns: 130px 1fr; gap: 8px;
  }
  .term-row-label { font-weight: 600; color: #57606a; }
  .term-limit {
    font-size: 11px; color: #b45309; background: #fef9c3;
    padding: 6px 10px; border-radius: 4px; margin-top: 8px;
  }
  .term-limit::before { content: "⚠ Analogy limit: "; font-weight: 700; }
  .stretch-label {
    font-size: 11px; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.06em; color: #57606a; margin-bottom: 8px;
    display: inline-block; background: #f3f4f6; padding: 2px 8px;
    border-radius: 20px;
  }
  .exit-q {
    padding: 12px 16px; border: 1px solid #e5e7eb; border-radius: 8px;
    margin-bottom: 8px; font-size: 14px;
  }
  .exit-num {
    display: inline-block; background: #1f2328; color: #fff;
    border-radius: 50%; width: 22px; height: 22px; text-align: center;
    line-height: 22px; font-size: 11px; font-weight: 700; margin-right: 8px;
  }
  .explain-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 12px; }
  .explain-box {
    background: #f7f8fa; border: 1px solid #e5e7eb;
    border-radius: 8px; padding: 14px 16px; font-size: 13px;
  }
  .explain-box-label {
    font-size: 11px; font-weight: 700; text-transform: uppercase;
    letter-spacing: 0.06em; color: #57606a; margin-bottom: 6px;
  }
  nav-hint {
    display: block; margin-top: 40px; padding-top: 16px;
    border-top: 1px solid #e5e7eb; font-size: 12px; color: #57606a;
    text-align: center;
  }
  a { color: #3b82d4; }
  @media print {
    body { max-width: 100%; padding: 20px; }
    .explain-grid { grid-template-columns: 1fr; }
  }
</style>
"""


def escape(text: str) -> str:
    return (
        text.replace("&", "&amp;")
            .replace("<", "&lt;")
            .replace(">", "&gt;")
            .replace('"', "&quot;")
    )


def nl2p(text: str) -> str:
    """Wrap each non-empty line in <p>."""
    lines = text.strip().split("\n")
    return "".join(f"<p>{escape(l.strip())}</p>" for l in lines if l.strip())


def render_lesson(lesson) -> str:
    essential = [t for t in lesson.terms if t.essential == 1]
    stretch   = [t for t in lesson.terms if t.essential == 0]

    # ── terms HTML ──
    def term_html(terms, is_stretch=False):
        out = []
        for t in terms:
            style = 'border-style:dashed;' if is_stretch else ''
            out.append(f"""
<div class="term-card" style="{style}">
  <div class="term-word">{escape(t.word)}</div>
  <div class="term-def">{escape(t.definition)}</div>
  <div class="term-row">
    <span class="term-row-label">In plain language</span>
    <span>{escape(t.plain)}</span>
  </div>
  <div class="term-row">
    <span class="term-row-label">At LunchRush</span>
    <span>{escape(t.lunchrush)}</span>
  </div>
  <div class="term-limit">{escape(t.analogy_limit)}</div>
</div>""")
        return "\n".join(out)

    stretch_section = ""
    if stretch:
        stretch_section = f"""
<h2>Optional Stretch Terms</h2>
<p class="meta">Going deeper — not required for the core lesson.</p>
{term_html(stretch, is_stretch=True)}
"""

    nav_links = []
    if lesson.number > 1:
        nav_links.append(f'<a href="lesson-{lesson.number - 1}.html">← Lesson {lesson.number - 1}</a>')
    if lesson.number < 8:
        nav_links.append(f'<a href="lesson-{lesson.number + 1}.html">Lesson {lesson.number + 1} →</a>')
    nav = f'<p style="margin-top:40px;padding-top:16px;border-top:1px solid #e5e7eb;font-size:12px;color:#57606a;text-align:center;">{" &nbsp;·&nbsp; ".join(nav_links)}</p>'

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>Lesson {lesson.number}: {escape(lesson.title)} — Cloud Before Code</title>
  {CSS}
</head>
<body>

<p class="meta">Cloud Before Code &nbsp;·&nbsp; Lesson {lesson.number} of 8</p>
<h1>{escape(lesson.title)}</h1>
<p class="challenge">{escape(lesson.challenge)}</p>

<h2>The Scene</h2>
<div class="story-box">{nl2p(lesson.story)}</div>

<h2>Step 1 — Before the Vocabulary</h2>
<div class="box">
  <div class="box-label">🔍 Think First</div>
  {nl2p(lesson.exploratory)}
</div>

<h2>Vocabulary</h2>
{term_html(essential)}

{stretch_section}

<h2>Step 2 — Activity</h2>
<div class="box">
  <div class="box-label">✏️ Practice</div>
  {nl2p(lesson.activity)}
</div>

<h2>Step 3 — Explain It Twice</h2>
<div class="explain-grid">
  <div class="explain-box">
    <div class="explain-box-label">To Jordan (no jargon)</div>
    <p>{escape(lesson.explain_plain)}</p>
  </div>
  <div class="explain-box">
    <div class="explain-box-label">To Alex (use the vocabulary)</div>
    <p>{escape(lesson.explain_tech)}</p>
  </div>
</div>

<h2>Exit Questions</h2>
<div class="exit-q"><span class="exit-num">1</span>{escape(lesson.exit_q1)}</div>
<div class="exit-q"><span class="exit-num">2</span>{escape(lesson.exit_q2)}</div>
<div class="exit-q"><span class="exit-num">3</span>{escape(lesson.exit_q3)}</div>

{nav}

</body>
</html>"""


def main():
    init_db()
    db = SessionLocal()
    lessons = db.query(Lesson).order_by(Lesson.number).all()

    if not lessons:
        print("No lessons found. Run the app first to seed the database.")
        sys.exit(1)

    for lesson in lessons:
        html = render_lesson(lesson)
        out_path = OUT_DIR / f"lesson-{lesson.number}.html"
        out_path.write_text(html, encoding="utf-8")
        print(f"  Exported: {out_path}")

    db.close()

    print(f"\nDone. {len(lessons)} lessons exported to: {OUT_DIR}")
    print("\nOpen them with:")
    print(f"  xdg-open {OUT_DIR}/lesson-1.html")
    print(f"\nOr open all at once:")
    print(f"  for f in {OUT_DIR}/lesson-*.html; do xdg-open \"$f\"; done")


if __name__ == "__main__":
    main()
