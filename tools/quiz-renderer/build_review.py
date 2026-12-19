import json, shutil, os, html, datetime, glob
B = os.path.dirname(os.path.abspath(__file__))
R = os.path.join(os.path.dirname(B), 'review')
shutil.rmtree(R, ignore_errors=True); os.makedirs(R + '/m')
c = json.load(open(B + '/content.json'))
e = html.escape

def fmt_day(d):
    return datetime.date.fromisoformat(d).strftime('%a %b %-d')
def fmt_t(t):
    h, m = map(int, t.split(':')); return f"{(h-1)%12+1}:{m:02d} {'a.m.' if h<12 else 'p.m.'}"

days = sorted({r['date'] for r in c['reels']})
cards = {d: [] for d in days}
for r in c['reels']:
    shutil.copy(f"{B}/out/{r['id']}.mp4", f"{R}/m/{r['id']}.mp4")
    shutil.copy(f"{B}/out/{r['id']}-cover.jpg", f"{R}/m/{r['id']}.jpg")
    kind = 'True or false ×3' if r['kind'] == 'tf3' else 'A–D quiz'
    exam = 'Citizenship' if r['exam'] == 'cz' else 'CELPIP-General'
    if r['kind'] == 'tf3':
        facts = ''.join(f"<li>{e(i['statement'])} <b>{'True' if i['answer'] else 'False'}</b></li>" for i in r['items'])
    else:
        facts = f"<li>{e(r['question'])} <b>{'ABCD'[r['answer']]}: {e(r['options'][r['answer']])}</b></li>"
    cards[r['date']].append((r['time'], f"""
<article class="card {r['exam']}">
 <video src="m/{r['id']}.mp4" poster="m/{r['id']}.jpg" controls playsinline preload="none"></video>
 <div class="meta">
  <p class="tag">{fmt_t(r['time'])} · {exam} · {kind}</p>
  <p class="plat">IG reel · TikTok · FB reel · YouTube Short</p>
  <ul class="facts">{facts}</ul>
  <details><summary>Caption and YouTube title</summary><pre>{e(r['caption'])}</pre><p class="yt"><b>YouTube title:</b> {e(r['yt'])}</p></details>
 </div>
</article>"""))
for k in c['carousels']:
    os.makedirs(f"{R}/m/{k['id']}")
    slides = sorted(glob.glob(f"{B}/out/carousels/{k['id']}/*.jpg"))
    imgs = ''
    for s in slides:
        shutil.copy(s, f"{R}/m/{k['id']}/{os.path.basename(s)}")
        imgs += f'<img src="m/{k["id"]}/{os.path.basename(s)}" alt="Slide" loading="lazy">'
    exam = 'Citizenship' if k['exam'] == 'cz' else 'CELPIP-General'
    cards[k['date']].append((k['time'], f"""
<article class="card wide {k['exam']}">
 <div class="slides">{imgs}</div>
 <div class="meta">
  <p class="tag">{fmt_t(k['time'])} · {exam} · Carousel, {len(slides)} slides</p>
  <p class="plat">IG · FB · TikTok photo post</p>
  <details><summary>Caption</summary><pre>{e(k['caption_full'])}</pre></details>
 </div>
</article>"""))

nav = ''.join(f'<a href="#d{d[8:]}">{fmt_day(d)}</a>' for d in days)
body = ''
for d in days:
    items = ''.join(h for _, h in sorted(cards[d]))
    body += f'<section id="d{d[8:]}"><h2>{fmt_day(d)}</h2><div class="grid">{items}</div></section>'

n_tf = sum(r['kind'] == 'tf3' for r in c['reels']); n_ab = sum(r['kind'] == 'abcd' and r['exam'] == 'cz' for r in c['reels'])
page = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Examwise posts Dec 19–31</title>
<meta name="claude:search" content="A review board of social media posts planned for Dec 19 to 31: quiz reels and carousels for a Canadian citizenship and CELPIP-General practice site. Each day shows playable videos, slide previews, captions and posting times. Like a content calendar or approval sheet.">
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;600;800&display=swap" rel="stylesheet">
<style>
:root{{color-scheme:light dark;--bg:light-dark(#faf5ec,#0b1530);--ink:light-dark(#101f3f,#eef1f7);--mut:light-dark(#55607a,#a9b2c6);--card:light-dark(#fff,#13234a);--line:light-dark(#e6dfd2,#253662);--y:#fdd23e;--red:light-dark(#c8102e,#ff6b7d);--teal:light-dark(#0f6b5c,#5fd6c0)}}
:root[data-theme=light]{{color-scheme:light}}:root[data-theme=dark]{{color-scheme:dark}}
*{{box-sizing:border-box;min-width:0}}
body{{margin:0;background:var(--bg);color:var(--ink);font:16px/1.55 Inter,system-ui,sans-serif;overflow-x:clip}}
header{{background:#101f3f;color:#fff;padding:40px 20px 34px}}
.wrap{{max-width:1240px;margin:0 auto;padding:0 20px}}
header .wrap{{padding:0}}
h1{{font-size:clamp(32px,5vw,52px);line-height:1.05;margin:0 0 14px;font-weight:800;letter-spacing:-1px}}
h1 span{{color:var(--y)}}
.lead{{font-size:18px;max-width:70ch;color:#dfe4ee;margin:0}}
.stats{{display:flex;flex-wrap:wrap;gap:12px 36px;margin-top:26px}}
.stats div b{{display:block;font-size:40px;font-weight:800;color:var(--y);line-height:1}}
.stats div{{font-size:14px;color:#c9d0dd}}
.ask{{background:var(--y);color:#101f3f;padding:22px 20px}}
.ask p{{margin:0;max-width:80ch;font-weight:600}}
h2{{font-size:28px;margin:40px 0 16px;font-weight:800}}
h3{{font-size:20px;margin:28px 0 8px}}
.notes{{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,340px),1fr));gap:12px 28px}}
.notes li{{margin-bottom:8px}}
nav{{position:sticky;top:0;z-index:2;background:var(--bg);border-bottom:1px solid var(--line);display:flex;gap:6px;overflow-x:auto;padding:10px 20px}}
nav a{{flex:none;color:var(--ink);text-decoration:none;font-weight:600;font-size:14px;padding:10px 12px;border-radius:20px;background:var(--card)}}
.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,330px),1fr));gap:18px}}
.card{{background:var(--card);border-radius:18px;overflow:hidden;display:flex;flex-direction:column}}
.card.wide{{grid-column:1/-1}}
video{{width:100%;aspect-ratio:9/16;background:#101f3f;display:block;max-height:560px;object-fit:contain}}
.meta{{padding:14px 16px 16px}}
.tag{{margin:0;font-weight:800;font-size:15px}}
.cz .tag{{color:var(--red)}}.cp .tag{{color:var(--teal)}}
.plat{{margin:2px 0 8px;font-size:13px;color:var(--mut)}}
.facts{{margin:0;padding-left:18px;font-size:14px}}
.facts li{{margin-bottom:4px}}
details{{margin-top:10px;font-size:14px}}
summary{{cursor:pointer;font-weight:600;min-height:32px}}
pre{{white-space:pre-wrap;font:13px/1.5 Inter,sans-serif;background:light-dark(#f6f2ea,#0e1b3d);padding:12px;border-radius:10px;margin:8px 0}}
.yt{{font-size:13px;margin:4px 0 0}}
.slides{{display:flex;gap:10px;overflow-x:auto;scroll-snap-type:x mandatory;padding:14px}}
.slides img{{flex:none;width:min(300px,75vw);aspect-ratio:4/5;border-radius:10px;scroll-snap-align:start}}
footer{{padding:40px 20px 60px;color:var(--mut);font-size:14px}}
a{{color:inherit}}
</style></head><body>
<header><div class="wrap">
<h1>Examwise posts, <span>Dec 19–31</span></h1>
<p class="lead">2 reels a day (citizenship at 4:03 p.m., CELPIP-General at 5:03 p.m. PT) and a carousel every other day at 11:03 a.m. Nothing is scheduled yet.</p>
<div class="stats"><div><b>26</b>reels</div><div><b>{n_tf}</b>citizenship true-or-false ×3</div><div><b>{n_ab}</b>citizenship A–D</div><div><b>13</b>CELPIP-General quizzes</div><div><b>6</b>carousels</div></div>
</div></header>
<div class="ask"><div class="wrap" style="padding:0"><p>To schedule: reply "go" (or list the posts to change). I'll then upload the media to the examwise-media repo, as before, and schedule all 32 posts in Metricool.</p></div></div>
<div class="wrap">
<h2>What's different from the last batch</h2>
<div class="notes"><ul>
<li><b>Frame 1 shows all answer choices at full brightness.</b> Earlier reels faded options in over 2 s. This is the change recommended in every report since Dec 2; it has never been tested.</li>
<li><b>Citizenship leans on true-or-false ×3</b> (9 of 13), the best citizenship format on IG (79.5% skip) and YouTube (153 views). 4 A–D quizzes stay so the formats can still be compared.</li>
<li><b>CELPIP-General quizzes lean on scores and CLB</b> (6 of 13), the topic that travelled on TikTok (136) and YouTube (108). The rest are test-format facts.</li>
</ul><ul>
<li><b>No #celpip, #celpiptest or "CELPIP is a trademark…" line.</b> They break the "CELPIP-General, never CELPIP alone" rule. Trade-off: #celpip is the tag people search. Your call.</li>
<li><b>No voiceover hooks.</b> There's no ElevenLabs key in this session. On-screen text and the same music beds only.</li>
<li><b>Removed the "26 mock tests" count</b> from the end card. I couldn't open examwise.ca to re-check it, so offer wording is copied from posts that already went out.</li>
</ul></div>
<h3>Facts checked against</h3>
<p style="max-width:80ch">CELPIP-General figures (parts, questions, timings, task names, levels to CLB, 2–4 business days, 2-year validity): <a href="https://www.celpip.ca/celpip-general/">celpip.ca/celpip-general</a>, <a href="https://www.celpip.ca/take-celpip/test-results/">celpip.ca test results</a>, the July 2026 test taker guidebook, and IRCC's <a href="https://www.canada.ca/en/immigration-refugees-citizenship/corporate/publications-manuals/operational-bulletins-manuals/standard-requirements/language-requirements/test-equivalency-charts.html">equivalency chart</a>. Federal Skilled Worker CLB 7 in all 4 abilities: IRCC's <a href="https://www.canada.ca/en/immigration-refugees-citizenship/services/immigrate-canada/express-entry/documents/language-test.html">Express Entry language test page</a>. Citizenship facts follow Discover Canada, IRCC's study guide.</p>
</div>
<nav>{nav}</nav>
<div class="wrap">{body}</div>
<footer class="wrap">Built Dec 18, 2026. Videos 1080×1920, 30 fps. Carousels 1080×1350.</footer>
</body></html>"""
open(R + '/index.html', 'w').write(page)
print('files', sum(len(f) for _, _, f in os.walk(R)))
