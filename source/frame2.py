# frame2.py — "Mission Briefing" look for Planets, Pulls & Power decks.
# Light paper slides, dark "viewport" panels for space visuals, ring timers, SVG diagrams.
import base64, io, glob, html, math
from PIL import Image

def esc(s): return html.escape(str(s), quote=True)

_img_cache = {}
def img_uri(name, max_w=1400):
    key = (name, max_w)
    if key in _img_cache: return _img_cache[key]
    f = glob.glob(f"/home/claude/ppp/media/word/media/{name}*")[0]
    im = Image.open(f).convert("RGB")
    if im.width > max_w: im = im.resize((max_w, int(im.height*max_w/im.width)), Image.LANCZOS)
    b = io.BytesIO(); im.save(b, "JPEG", quality=88, optimize=True)
    _img_cache[key] = "data:image/jpeg;base64," + base64.b64encode(b.getvalue()).decode()
    return _img_cache[key]

# ---------------------------------------------------------------- small helpers
def p(t): return f"<p>{t}</p>"
def ul(items, cls=""): return f'<ul class="{cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ul>"
def ol(items, cls=""): return f'<ol class="{cls}">' + "".join(f"<li>{x}</li>" for x in items) + "</ol>"
def card(body, title=None, cls=""):
    t = f'<div class="ct">{title}</div>' if title else ""
    return f'<div class="card {cls}">{t}{body}</div>'
def cols(*parts, ratio=None):
    st = f' style="grid-template-columns:{ratio}"' if ratio else ""
    return f'<div class="cols"{st}>' + "".join(f'<div class="col">{x}</div>' for x in parts) + "</div>"
def rows(*parts, ratio=None):
    st = f' style="grid-template-rows:{ratio}"' if ratio else ""
    return f'<div class="rows"{st}>' + "".join(f'<div class="row">{x}</div>' for x in parts) + "</div>"
def stack(*parts, grow=-1, share=52):
    """Flex column; the part at index `grow` (default last) takes the remaining height, never less than `share` % of it."""
    n = len(parts); g = grow % n
    return '<div style="height:100%;display:flex;flex-direction:column;gap:8px">' + "".join(f'<div style="{f"flex:1;min-height:{share}%" if i == g else "flex:none"}">{x}</div>' for i, x in enumerate(parts)) + '</div>'
def viewport(inner, cls=""):
    """Dark space panel for visuals."""
    return f'<div class="vp {cls}">{inner}</div>'
def qa(q, a, num=None, label="Reveal answer"):
    n = f'<span class="qn">{num}</span>' if num is not None else ""
    return (f'<div class="qa">{n}<div class="q">{q}</div>'
            f'<button class="reveal" onclick="toggleAns(this)">{label}</button><div class="ans">{a}</div></div>')
def reveal(label, content, tag="MODEL ANSWER"):
    return f'<div class="qa noq"><button class="reveal" onclick="toggleAns(this)">{label}</button><div class="ans"><span class="tag">{tag}</span>{content}</div></div>'
def reveal_swap(label, before_html, after_html):
    """Reveal that swaps one visual for another (e.g., blank diagram -> labeled)."""
    return (f'<div class="swap"><div class="swap-a">{before_html}</div><div class="swap-b">{after_html}</div>'
            f'<button class="reveal swapbtn" onclick="toggleSwap(this)">{label}</button></div>')
def checklist(items, lead="Success checklist"):
    return f'<div class="check"><div class="ct">{lead}</div>' + "".join(f'<div class="ck">☐ {x}</div>' for x in items) + "</div>"
def table(headers, rows_, cls=""):
    h = "".join(f"<th>{x}</th>" for x in headers)
    b = "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows_)
    return f'<table class="tbl {cls}"><thead><tr>{h}</tr></thead><tbody>{b}</tbody></table>'
def img(name, max_w=1400, h=None, cls=""):
    st = f' style="max-height:{h}px"' if h else ""
    return f'<img class="pic {cls}" src="{img_uri(name, max_w)}"{st}>'
def big(t): return f'<div class="big">{t}</div>'
def fill(t): return f'<div class="fillin">{t}</div>'
def dyk(title, text, pic=None):
    im = f'<div class="dyk-pic">{pic}</div>' if pic else ""
    return f'<div class="dyk"><div class="dyk-t">DID YOU KNOW? · {title}</div><div class="dyk-b">{im}<div>{text}</div></div></div>'
def mode(m): return f'<span class="mode">{m}</span>'
def reading(text, title=None, m=None, booster=None, challenge=None, grow=True):
    t = f'<div class="rd-t">{title}{mode(m) if m else ""}</div>' if title else ""
    b = f'<p class="booster">★ Knight booster: {booster}</p>' if booster else ""
    c = f'<div class="challenge">⏱ If you have time: {challenge}</div>' if challenge else ""
    return f'<div class="read{"" if grow else " auto"}">{t}{text}{b}{c}</div>'
def film(video_id, title, length):
    thumb = f"https://img.youtube.com/vi/{video_id}/hqdefault.jpg"
    return (f'<div class="film" onclick="event.stopPropagation();playFilm(this,\'{video_id}\')" style="background-image:url({thumb})">'
            f'<div class="film-shade"></div><div class="play">▶</div>'
            f'<div class="film-cap"><b>{esc(title)}</b><span>{esc(length)} · click to play</span></div></div>'
            f'<a class="linkpill" target="_blank" href="https://www.youtube.com/watch?v={video_id}">youtube.com/watch?v={video_id}</a>')

# ---------------------------------------------------------------- word search
def wordsearch(grid_rows, words, cell=40):
    """SVG word search; reveal circles each word with a colored capsule."""
    G = [r.split() for r in grid_rows]
    R, C = len(G), len(G[0])
    dirs = [(0,1),(1,0),(1,1),(1,-1),(0,-1),(-1,0),(-1,-1),(-1,1)]
    found = []
    for w in words:
        ww = w.replace(" ", "")
        for r in range(R):
            for c in range(C):
                for dr, dc in dirs:
                    if all(0 <= r+dr*i < R and 0 <= c+dc*i < C and G[r+dr*i][c+dc*i] == ch for i, ch in enumerate(ww)):
                        found.append((w, r, c, dr, dc, len(ww)))
    colors = ["#F26B1D", "#2B6FD6", "#0E8C7F", "#D7263D", "#8E44AD", "#C9A227", "#E6007E", "#1F77B4", "#2CA02C", "#FF7F0E", "#9467BD", "#17BECF", "#8C564B", "#7F7F7F"]
    W, H = C*cell + 20, R*cell + 20
    out = [f'<svg class="ws" viewBox="0 0 {W} {H}" width="100%" height="100%">']
    out.append(f'<rect x="4" y="4" width="{W-8}" height="{H-8}" rx="14" fill="#fff" stroke="#E2DDD2"/>')
    for r in range(R):
        for c in range(C):
            out.append(f'<text x="{10+c*cell+cell/2}" y="{10+r*cell+cell/2+8}" text-anchor="middle" font-size="{cell*0.58}" font-family="Space Grotesk,Arial" font-weight="700" fill="#13203A">{G[r][c]}</text>')
    for i, (w, r, c, dr, dc, n) in enumerate(found):
        x1, y1 = 10+c*cell+cell/2, 10+r*cell+cell/2
        x2, y2 = 10+(c+dc*(n-1))*cell+cell/2, 10+(r+dr*(n-1))*cell+cell/2
        col = colors[i % len(colors)]
        mx, my = (x1+x2)/2, (y1+y2)/2
        L = math.hypot(x2-x1, y2-y1) + cell*0.86; Wd = cell*0.86
        ang = math.degrees(math.atan2(y2-y1, x2-x1))
        out.append(f'<rect class="ws-hit" x="{mx-L/2:.1f}" y="{my-Wd/2:.1f}" width="{L:.1f}" height="{Wd:.1f}" rx="{Wd/2:.1f}" fill="{col}" fill-opacity=".14" stroke="{col}" stroke-width="3.5" transform="rotate({ang:.1f} {mx:.1f} {my:.1f})" opacity="0"/>')
    # redraw letters on top so capsules sit beneath (use lower opacity capsule)
    out.append("</svg>")
    return "".join(out)
def wordsearch_block(grid_rows, words, cell=40):
    return (f'<div class="wswrap">{wordsearch(grid_rows, words, cell)}'
            f'<button class="reveal" onclick="revealWS(this)">Reveal: circle the words</button></div>')

# ---------------------------------------------------------------- interactive helpers
def drag_order(items, order):
    """items: list of (name, chip_html). order: comma list of correct names."""
    chips = "".join(f'<div class="dchip" data-n="{n}">{h}<div>{n}</div><div class="slot">POSITION</div></div>' for n, h in items)
    return (f'<div class="drag" data-order="{order}">{chips}</div>'
            f'<div class="center" style="margin-top:6px"><button class="reveal" onclick="dragCheck(this)">Check the order</button> '
            f'<button class="reveal" style="background:#46536E" onclick="dragShuffle(this)">Shuffle again</button></div>')
def drop_zones(words, zones, cols_=3):
    """words: list of (text, zone_key or 'a|b'). zones: list of (key, title)."""
    bank = '<div class="bank">' + "".join(f'<span class="wchip" data-z="{z}">{w}</span>' for w, z in words) + '</div>'
    zs = f'<div class="zones" style="grid-template-columns:repeat({cols_},1fr)">' + "".join(f'<div class="zone" data-z="{k}"><div class="zone-t">{t}</div></div>' for k, t in zones) + '</div>'
    btns = '<div class="center" style="margin-top:8px"><button class="reveal" onclick="zoneCheck(this)">Check</button> <button class="reveal" style="background:#46536E" onclick="zoneSolve(this)">Show the answer</button></div>'
    return f'<div style="height:100%;display:flex;flex-direction:column;gap:10px">{bank}<div style="flex:1;min-height:0">{zs}</div>{btns}</div>'
def vote_tally(options):
    """options: list of (name, icon_html)."""
    return '<div class="vote">' + "".join(f'<div class="vopt">{ic}<div class="vn">{n}</div><div class="vbar"><div class="vfill"></div></div><div class="vcount">0</div><div><button class="reveal" onclick="vote(this,1)">+1</button> <button class="reveal" style="background:#46536E" onclick="vote(this,-1)">−1</button></div></div>' for n, ic in options) + '</div>'
def spin_machine():
    letters = "MVEMJSUN"
    return ('<div class="spin">' + "".join(f'<div class="sw"><b>{L}</b><span class="word">?</span></div>' for L in letters) + '</div>'
            '<div class="sent"></div><div class="center"><button class="reveal" onclick="spinMnemonic(this)">Spin the mnemonic machine</button></div>')
def quiz_block(qs, tables=6):
    import json
    tb = "".join(f'<button class="tbtn" onclick="quizPoint(this)">Table {i+1}<small>first and right</small></button>' for i in range(tables))
    return (f'<div class="quiz" data-q="{esc(json.dumps(qs))}"><div class="qcard"><div class="qnum">PRESS START</div><div class="qtext">Whiteboards ready. Twenty seconds a question. The first table with the right answer earns the class a point.</div>'
            f'<div class="qbar"><div class="qfill"></div></div><div class="qans"></div>'
            f'<div class="qctl"><button class="reveal" onclick="quizNext(this)">Start / next question</button><button class="reveal" style="background:#46536E" onclick="quizReveal(this)">Show answer</button></div></div>'
            f'<div><div class="score"><div class="n">0</div><div class="l">CLASS SCORE</div></div><div class="tables">{tb}</div><div class="badge">🛡 KNIGHT ROUND · the class earned its badge</div></div></div>')

# ---------------------------------------------------------------- slide builders
def slide(title, body, kicker="", page=None, timer=None, timer_label="TIME", strat=None, bloom=None, notes="", cls="", gp=False):
    out = [f'<section class="slide {cls}{" has-timer" if timer else ""}"{" data-gp=1" if gp else ""}>']
    out.append('<div class="hdr">')
    out.append(f'<div class="hdr-l"><div class="kicker">{kicker}</div><h1>{title}</h1></div>')
    out.append('<div class="hdr-r">')
    if page is not None: out.append(f'<div class="pg">WORKBOOK<br><b>p. {page}</b></div>')
    if timer:
        mm, ss = divmod(int(timer), 60)
        out.append(f'<div class="timer" data-seconds="{int(timer)}" onclick="startTimer(this)">'
                   f'<svg viewBox="0 0 100 100"><circle class="t-bg" cx="50" cy="50" r="44"/><circle class="t-ring" cx="50" cy="50" r="44"/></svg>'
                   f'<div class="t-in"><div class="t-digits">{mm:02d}:{ss:02d}</div><div class="t-hint">{timer_label} · T</div></div></div>')
    out.append('</div></div>')
    out.append(f'<div class="body">{body}</div>')
    if strat or bloom:
        out.append('<div class="bars">')
        if strat:
            sans = strat[2] if len(strat) > 2 else ""
            out.append(f'<div class="bar strat{" has" if sans else ""}" onclick="toggleBar(this)"><span class="bl">{strat[0]}</span><span class="bq">{strat[1]}</span>' + (f'<span class="bh">▸ answer</span><div class="bans">{sans}</div>' if sans else '') + '</div>')
        if bloom:
            ans = bloom[2] if len(bloom) > 2 else ""
            out.append(f'<div class="bar bloom{" has" if ans else ""}" onclick="toggleBar(this)"><span class="bl">BLOOM\'S · {bloom[0]}</span><span class="bq">{bloom[1]}</span>' + (f'<span class="bh">▸ answer</span><div class="bans">{ans}</div>' if ans else '') + '</div>')
        out.append('</div>')
    if notes: out.append(f'<div class="notes"><b>TEACHER NOTES</b> {notes}</div>')
    out.append('</section>')
    return "".join(out)

def title_slide(n, title, lo, std, hero=""):
    body = (f'<div class="title-wrap"><div class="title-l"><div class="lesson-no">LESSON {n}</div><div class="unit">Planets, Pulls &amp; Power · Grade 5 Science · TASIS Portugal</div>'
            f'<h1 class="title-h">{title}</h1>'
            f'<div class="lo"><span class="lo-tag">L.O.</span>{lo}</div>'
            f'<div class="std"><span class="lo-tag grey">STANDARD</span>{std}</div>'
            f'<div class="music"><button class="mbtn" onclick="musicToggle(this)">♪ Play music</button>'
            f'<span class="mlabel">Holst · <i>Jupiter, the Bringer of Jollity</i> · U.S. Air Force Heritage of America Band, 1998 (public domain)</span>'
            f'<audio id="music" preload="none" loop><source src="https://upload.wikimedia.org/wikipedia/commons/transcoded/e/e2/Holst_The_Planets_Jupiter.ogg/Holst_The_Planets_Jupiter.ogg.mp3" type="audio/mpeg">'
            f'<source src="https://upload.wikimedia.org/wikipedia/commons/e/e2/Holst_The_Planets_Jupiter.ogg" type="audio/ogg"></audio></div>'
            f'</div>'
            f'<div class="title-r">{hero}</div></div>')
    return f'<section class="slide title">{body}</section>'

def vocab_slide(n, items, page=None, bloom=("REMEMBER", "Which two words are already in your head from Matter Matters?")):
    cards = "".join(f'<div class="vc">{("<div class=vi>"+ic+"</div>") if ic else ""}<div><div class="vw">{w}</div><div class="vd">{d}</div></div></div>' for w, d, ic in items)
    return slide("Scientific vocabulary · say it, hear it, use it", f'<div class="vgrid">{cards}</div>',
                 kicker=f"LESSON {n} · WORDS FIRST", page=page,
                 strat=("CALL AND RESPONSE", "Teacher says the word, class says it back twice. Then: 'Which word means…?' Cold Call three.", "Read a definition, students give the word. Listen for the exact science word, not a near miss: 'orbit' not 'go round', 'moon' not 'small planet'."),
                 bloom=bloom)

def goals_slide(n, lo, criteria, page=None):
    sc = "".join(f'<div class="sc"><span class="box">☐</span><span>{c}</span></div>' for c in criteria)
    body = (f'<div class="goals"><div class="lo-big"><span class="lo-tag">L.O.</span>{lo}</div>'
            f'<div class="ct" style="margin-top:14px">SUCCESS CRITERIA · tick each one when you can honestly say yes</div>{sc}</div>')
    return slide("How I will know I have been successful today", body, kicker=f"LESSON {n} · SUCCESS CRITERIA", page=page,
                 strat=("CHECK FOR UNDERSTANDING", "Read the list aloud. 'Which one will be hardest? Thumbs.' Return to it in the exit game and tick together.", "No right answer here. Note which criterion gets the most thumbs and give it the most time; check it again on the exit slide."),
                 bloom=("UNDERSTAND", "Put the hardest criterion in your own words."))

def gameplan_slide(phases, total, trim=""):
    mx = max(m for _, m in phases)
    rows_ = "".join(f'<div class="gp-r"><div class="gp-n">{nm}</div><div class="gp-bar"><div class="gp-fill" style="width:{100*m/mx:.0f}%"></div></div><div class="gp-m">{m} min</div></div>' for nm, m in phases)
    body = (f'<div class="gp"><div class="gp-list">{rows_}</div>'
            f'<div class="gp-side"><div class="gp-tot">{total}<span>MINUTES</span></div><div class="gp-tot2">{len(phases)}<span>PHASES</span></div>'
            f'<div class="card sand"><div class="ct">100% rule</div>Every timer ends with pens down, eyes up. Press G from any slide to return here.</div>'
            f'<div class="card light"><div class="ct">If you only have 60</div>{trim}</div></div></div>')
    return slide("Every minute counts · the game plan", body, kicker="PACING · PRESS G TO RETURN HERE", gp=True,
                 strat=("BRIGHTEN LINES", "Clear starts and clear finishes. Name the phase, start the timer, end on the bell."),
                 bloom=("APPLY", "Which phase is the lesson's heart? Protect it if time runs short."))

def film_slide(title, video_id, length, job, bloom, kicker="FILM · WATCH WITH A JOB", page=None, notes="", links=None, timer=90):
    more = ""
    if links: more = '<div class="more">MORE: ' + " · ".join(f'<a target="_blank" href="{u}">{t}</a>' for t, u in links) + "</div>"
    body = cols('<div style="height:100%;display:flex;flex-direction:column"><div style="flex:1;min-height:0">' + viewport(film(video_id, title, length)) + '</div>' + more + '</div>',
                card(f'<div class="ct">YOUR JOB WHILE WATCHING</div>{job}', cls="sand") +
                card('<div class="ct">SLANT</div>Sit up · Lean forward · Ask and answer · Nod · Track the speaker', cls="light"), ratio="1.35fr 1fr")
    return slide(title, body, kicker=kicker, page=page, timer=timer, timer_label="TURN AND TALK",
                 strat=("TURN AND TALK", "After the film: 90 seconds with a partner on the job, then Cold Call two pairs.", "Listen for the answer to the watching job on the right-hand card, in a full sentence, with one detail from the film as evidence."),
                 bloom=bloom, notes=notes or "The film opens in its own window over the slides (YouTube will not play inside a file opened from disk). Press F in that window for full screen; close it to return here. Films are the hook or the payoff, never the teaching.")

# ---------------------------------------------------------------- document
CSS = r"""
@import url('https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,700;9..144,800&family=Nunito:wght@400;600;700;800&display=swap');
*{box-sizing:border-box}
:root{--display:'Fraunces',Georgia,'Times New Roman',serif;--body:'Nunito','Segoe UI',Arial,sans-serif;--paper:#F6EFE3;--paper2:#EFE5D3;--ink:#2E2A26;--ink2:#6B5F55;--accent:#C25E3C;--accent-d:#9E4A2E;--sage:#6F8468;--sage-d:#55664F;--ochre:#D9A441;--clay:#F3E2D2;--mint:#E9EEE3;--light:#EEF0E8;--line:#E3D8C6;--night:#1F2233;--red:#B5433A;--indigo:#6F8468;--sand:#F3EAD9;--blue:#4E7C7A;--teal:#4E7C7A}
html,body{margin:0;height:100%;background:#D8CDBB;font-family:var(--body);color:var(--ink);overflow:hidden}
body.fsmode{background:var(--paper)}body.fsmode #stage{box-shadow:none}
#stage{position:fixed;left:50%;top:50%;width:1280px;height:720px;transform-origin:center;transform:translate(-50%,-50%);background:var(--paper);background-image:radial-gradient(rgba(120,90,60,.045) 1px,transparent 1.2px);background-size:7px 7px;box-shadow:0 20px 80px rgba(60,40,20,.35);overflow:hidden}
#stage:before{content:"";position:absolute;left:0;top:0;bottom:0;width:12px;background:linear-gradient(var(--accent),var(--ochre) 55%,var(--sage));z-index:5}
.slide{position:absolute;inset:0;padding:24px 36px 36px 46px;display:none;flex-direction:column}
.slide.active{display:flex}
.hdr{display:flex;justify-content:space-between;align-items:flex-start;gap:16px;margin-bottom:12px}
.kicker{color:var(--accent);font-weight:800;letter-spacing:2.5px;font-size:11.5px;text-transform:uppercase;margin-bottom:4px}
.kicker:before{content:"";display:inline-block;width:22px;height:2px;background:var(--accent);margin-right:8px;vertical-align:middle}
h1{font-family:var(--display);font-size:33px;line-height:1.1;margin:0;letter-spacing:-.2px;font-weight:700;color:var(--ink)}
.hdr-r{display:flex;gap:12px;align-items:center;flex-shrink:0}
.pg{background:var(--ink);color:#F6EFE3;border-radius:10px;padding:6px 12px;font-size:10px;letter-spacing:1.5px;text-align:center;line-height:1.2}.pg b{font-size:15px;letter-spacing:0;font-family:var(--display)}
.timer{position:relative;width:92px;height:92px;cursor:pointer}
.timer svg{position:absolute;inset:0;transform:rotate(-90deg)}
.t-bg{fill:#fff;stroke:var(--line);stroke-width:8}.t-ring{fill:none;stroke:var(--accent);stroke-width:8;stroke-dasharray:276.5;stroke-dashoffset:0;transition:stroke-dashoffset 1s linear}
.timer.final .t-ring{stroke:var(--red)}.timer.final .t-digits{color:var(--red)}
.t-in{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center}
.t-digits{font-family:var(--display);font-weight:700;font-size:22px;line-height:1}.t-hint{font-size:8px;letter-spacing:1.5px;color:var(--ink2);margin-top:3px;text-transform:uppercase}
.timer.done .t-digits{font-size:11px;color:var(--red)}
.body{flex:1;min-height:0;overflow:hidden;font-size:17px;line-height:1.4}
.cols{display:grid;grid-template-columns:1fr 1fr;grid-template-rows:minmax(0,1fr);gap:18px;height:100%}.col{min-width:0;min-height:0}
.rows{display:grid;grid-template-rows:1fr 1fr;grid-template-columns:minmax(0,1fr);gap:12px;height:100%}.row{min-height:0}
.card{background:rgba(255,255,255,.72);border:1px solid var(--line);border-radius:16px;padding:13px 17px;margin-bottom:10px}
.card.sand{background:var(--sand);border-color:#E6D7BC}.card.light{background:var(--mint);border-color:#D7DFCB}.card.ink{background:var(--ink);color:#F6EFE3;border:none}.card.ink .ct{color:var(--ochre)}
.ct{color:var(--accent);font-weight:800;letter-spacing:1.8px;font-size:11.5px;text-transform:uppercase;margin-bottom:6px;font-family:var(--body)}
.vp{background:var(--night);border-radius:18px;height:100%;padding:10px;display:flex;flex-direction:column;align-items:center;justify-content:center;position:relative;overflow:hidden;box-shadow:inset 0 0 80px rgba(0,0,0,.35)}
.vp svg{max-width:100%;max-height:100%}.vp .pic{max-height:100%}
.pic{display:block;max-width:100%;max-height:100%;border-radius:10px;margin:0 auto;background:#fff}
.qa{background:rgba(255,255,255,.72);border:1px solid var(--line);border-radius:14px;padding:11px 15px;margin-bottom:8px;position:relative}
.qa .q{font-weight:700;font-size:16.5px;margin-bottom:7px;padding-right:4px;font-family:var(--body)}.qa.noq .q{display:none}
.qn{display:inline-block;background:var(--accent);color:#fff;border-radius:50%;width:22px;height:22px;line-height:22px;text-align:center;font-size:12px;font-weight:800;margin-right:6px}
.reveal{background:var(--accent);color:#fff;border:none;border-radius:999px;padding:6px 15px;font-family:var(--body);font-weight:800;font-size:13px;cursor:pointer;letter-spacing:.3px}
.reveal:hover{background:var(--accent-d)}
.ans{display:none;margin-top:8px;background:var(--clay);border-left:4px solid var(--accent);border-radius:10px;padding:9px 13px;font-size:15.5px;line-height:1.4}
.ans.open{display:block}.ans .tag{display:block;color:var(--accent-d);font-weight:800;font-size:10.5px;letter-spacing:1.5px;margin-bottom:3px}
.swap{position:relative;height:100%;display:flex;flex-direction:column}.swap-a,.swap-b{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}.swap-b{display:none}.swap.open .swap-a{display:none}.swap.open .swap-b{display:flex}
.swapbtn{align-self:center;margin-top:8px}
.check{background:rgba(255,255,255,.6);border:1px dashed #CDBFA6;border-radius:14px;padding:9px 15px;margin-bottom:8px}.ck{font-size:15.5px;margin:3px 0}
.tbl{border-collapse:collapse;width:100%;background:#fff;font-size:14px;border-radius:12px;overflow:hidden}
.tbl th{background:var(--sage-d);color:#F6EFE3;padding:7px 8px;text-align:center;font-weight:700}.tbl td{border:1px solid var(--line);padding:6px 8px;text-align:center}.tbl td:first-child{font-weight:700;text-align:left}
.tbl.small{font-size:13px}.tbl.small td,.tbl.small th{padding:4px 6px}.tbl.kwl td{height:270px;vertical-align:top;width:33%}
.big{font-family:var(--display);font-size:25px;line-height:1.3;font-weight:700}
.fillin{background:var(--mint);border-left:4px solid var(--sage);border-radius:10px;padding:10px 14px;margin:8px 0;font-size:16.5px}
.dyk{background:#FBF1DC;border:1px solid #EBD9A8;border-radius:14px;padding:11px 15px;margin-bottom:8px;font-size:14.5px;line-height:1.4}
.dyk-t{color:#8A6418;font-weight:800;letter-spacing:1.2px;font-size:11px;margin-bottom:4px}.dyk-b{display:flex;gap:12px;align-items:flex-start}.dyk-pic{flex:0 0 150px}.dyk-pic .pic{border-radius:8px}
.mode{display:inline-block;background:var(--sage-d);color:#F6EFE3;font-size:10.5px;letter-spacing:1.5px;border-radius:999px;padding:3px 10px;margin-left:10px;vertical-align:middle;font-weight:800;font-family:var(--body)}
.read{background:rgba(255,255,255,.8);border:1px solid var(--line);border-radius:16px;padding:16px 22px;font-size:18.5px;line-height:1.55;height:100%;overflow:hidden;font-family:var(--body)}
.read.auto{height:auto;margin-bottom:10px}.read p{margin:0 0 10px}.rd-t{font-family:var(--display);font-weight:700;font-size:18px;margin-bottom:8px;color:var(--ink)}
.booster{font-size:15.5px;color:#8A6418;background:#FBF1DC;padding:7px 11px;border-radius:10px}
.challenge{font-size:14px;color:var(--ink2);background:var(--mint);padding:7px 11px;border-radius:10px;margin-top:6px}
.bars{display:flex;gap:10px;margin-top:10px}.bar{flex:1;border-radius:12px;padding:9px 15px;font-size:13.5px;line-height:1.3}
.bar.strat{background:var(--sage-d);color:#F6EFE3}.bar.strat .bl{color:#D9E3C8}.bar.bloom{background:var(--accent);color:#fff}.bar.bloom .bl{color:#FBD9C9}
.bl{font-weight:800;letter-spacing:1.5px;font-size:11px;margin-right:10px;text-transform:uppercase}
.bar.has{cursor:pointer;position:relative;padding-right:70px}.bh{position:absolute;right:12px;top:9px;font-size:10.5px;letter-spacing:1px;font-weight:800;color:#FBD9C9;opacity:.9}.bar.open .bh{display:none}
.bans{display:none;margin-top:7px;background:rgba(255,255,255,.2);border-radius:8px;padding:7px 11px;font-size:13.5px;line-height:1.35}.bar.open .bans{display:block}
.notes{display:none;position:absolute;left:46px;right:36px;bottom:70px;background:#FFFBE6;border:1px solid #E8D98A;border-radius:12px;padding:12px 16px;font-size:14px;z-index:9;box-shadow:0 10px 30px rgba(0,0,0,.2)}.notes.open{display:block}
.vgrid{display:grid;grid-template-columns:repeat(3,1fr);gap:12px;height:100%;align-content:stretch}
.vc{background:rgba(255,255,255,.72);border:1px solid var(--line);border-radius:16px;padding:12px 14px;display:flex;gap:12px;align-items:center}.vi{flex:0 0 78px}
.vw{font-family:var(--display);font-weight:700;font-size:23px;color:var(--accent-d);margin-bottom:4px}.vd{font-size:16.5px;line-height:1.35;color:var(--ink)}
.goals{height:100%;display:flex;flex-direction:column;justify-content:center;gap:4px}.goals .lo-big{background:var(--ink);color:#F6EFE3;border-radius:16px;padding:16px 20px;font-size:26px;font-family:var(--display)}.goals .lo-tag{margin-right:12px;vertical-align:middle}
.sc{display:flex;gap:14px;align-items:flex-start;font-size:21px;margin:6px 0;background:rgba(255,255,255,.72);border:1px solid var(--line);border-radius:14px;padding:10px 16px}.sc .box{font-size:26px;line-height:1;color:var(--accent)}
.gp{height:100%;display:grid;grid-template-columns:1.5fr 1fr;gap:20px}.gp-list{display:flex;flex-direction:column;justify-content:space-between;height:100%}
.gp-r{display:grid;grid-template-columns:200px 1fr 64px;align-items:center;gap:10px;font-size:14.5px}.gp-n{font-weight:700;white-space:nowrap;overflow:hidden;text-overflow:ellipsis}
.gp-bar{height:16px;background:#fff;border:1px solid var(--line);border-radius:8px;overflow:hidden}.gp-fill{height:100%;background:linear-gradient(90deg,var(--accent),var(--ochre))}
.gp-m{font-family:var(--display);font-weight:700;color:var(--accent-d);text-align:right}
.gp-side{display:flex;flex-direction:column;gap:10px}.gp-tot,.gp-tot2{font-family:var(--display);font-weight:700;font-size:44px;line-height:1;color:var(--ink)}.gp-tot span,.gp-tot2 span{display:block;font-size:11px;letter-spacing:3px;color:var(--ink2);font-family:var(--body)}
.film{position:relative;width:100%;aspect-ratio:16/9;max-height:calc(100% - 34px);border-radius:12px;overflow:hidden;background:#000 center/cover no-repeat;cursor:pointer;display:flex;align-items:center;justify-content:center}
.film iframe{position:absolute;inset:0;width:100%;height:100%;border:0}.film-shade{position:absolute;inset:0;background:linear-gradient(transparent 40%,rgba(0,0,0,.85))}
.play{position:relative;width:96px;height:96px;border-radius:50%;background:var(--accent);color:#fff;font-size:40px;display:flex;align-items:center;justify-content:center;box-shadow:0 10px 30px rgba(0,0,0,.5);padding-left:8px}
.film-cap{position:absolute;left:18px;right:18px;bottom:14px;color:#fff;font-size:17px}.film-cap span{display:block;font-size:12px;opacity:.85;margin-top:3px}
.linkpill{display:inline-block;margin-top:8px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:4px 12px;font-size:12px;color:var(--accent-d);text-decoration:none}
.more{font-size:12px;color:var(--ink2);margin-top:6px}.more a{color:var(--accent-d)}
.wswrap{height:100%;display:flex;flex-direction:column;align-items:center;gap:8px}.wswrap svg{flex:1;min-height:0}
.ws-hit{transition:opacity .4s}.ws.on .ws-hit{opacity:1}
.title{padding:0;background:var(--night)}.title-wrap{display:grid;grid-template-columns:1.1fr 1fr;height:100%}
.title-l{padding:40px 36px 40px 64px;color:#F6EFE3;display:flex;flex-direction:column;justify-content:center}
.lesson-no{color:var(--ochre);font-weight:800;letter-spacing:4px;font-size:16px}.unit{color:#B9B3A6;font-size:13px;letter-spacing:1px;margin:6px 0 20px}
.title-h{font-family:var(--display);font-size:46px;line-height:1.05;margin:0 0 24px;color:#F6EFE3;font-weight:800}
.lo{background:rgba(255,255,255,.07);border-left:6px solid var(--ochre);padding:18px 22px;border-radius:12px;font-size:30px;line-height:1.3;margin-bottom:16px;font-family:var(--display);font-weight:700}
.std{font-size:14px;color:#C9C2B4;padding:0 22px}.lo-tag{display:inline-block;background:var(--accent);color:#fff;font-size:11px;letter-spacing:1.5px;font-weight:800;border-radius:6px;padding:3px 8px;margin-right:10px;vertical-align:middle;font-family:var(--body)}.lo-tag.grey{background:#5B5650}
.music{margin-top:26px;display:flex;align-items:center;gap:12px}.mbtn{background:var(--ochre);color:#1F2233;border:none;border-radius:999px;padding:9px 18px;font-weight:800;font-size:14px;letter-spacing:.5px;cursor:pointer;font-family:var(--body)}.mbtn.on{background:#F6EFE3}.mlabel{font-size:11.5px;color:#B9B3A6;line-height:1.3;max-width:360px}
.title-r{position:relative;overflow:hidden;background:radial-gradient(circle at 30% 40%,#2E3150,var(--night) 60%)}.title-r svg{width:100%;height:100%}
.chili{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;height:100%}.lvl{border-radius:16px;padding:16px 18px;background:rgba(255,255,255,.75);border:1px solid var(--line);border-top:10px solid;font-size:18px;line-height:1.4;overflow:hidden}
.lvl.g{border-top-color:#5E9A5C}.lvl.o{border-top-color:#E0872E}.lvl.r{border-top-color:#C7352E}.lvl-h{margin-bottom:8px;height:88px}
.hud{position:absolute;left:46px;right:36px;bottom:8px;display:flex;align-items:center;gap:12px;font-size:11px;color:var(--ink2);z-index:4}
.pbar{flex:1;height:4px;background:#E3D8C6;border-radius:2px;overflow:hidden}#pfill{height:100%;background:var(--accent);width:0}
.hud button{background:#fff;border:1px solid var(--line);border-radius:6px;padding:2px 8px;font-size:11px;cursor:pointer}
#timeup{position:fixed;inset:0;background:rgba(46,42,38,.95);color:#F6EFE3;display:none;align-items:center;justify-content:center;flex-direction:column;z-index:99;font-family:var(--display)}
#timeup.show{display:flex}#timeup b{font-size:120px;line-height:1}#timeup span{font-size:40px;letter-spacing:4px}
ul,ol{margin:4px 0 4px 20px;padding:0}li{margin:3px 0}
.drag{display:flex;gap:10px;flex-wrap:wrap;justify-content:center;padding:14px 4px}.dchip{display:flex;flex-direction:column;align-items:center;gap:8px;background:#fff;border:2px solid var(--line);border-radius:16px;padding:16px 12px;width:136px;cursor:grab;user-select:none;font-weight:800;font-size:18px;transition:transform .15s}
.dchip .dot{width:72px;height:72px}.dchip .slot{font-size:11px;letter-spacing:1.5px;color:var(--ink2)}.dchip.over{transform:scale(1.06);border-color:var(--accent)}.dchip.ok{border-color:#5E9A5C;background:#EEF5EC}.dchip.bad{border-color:#C7352E;background:#FBECEA}
.spin{display:grid;grid-template-columns:repeat(8,1fr);gap:8px;margin:8px 0}.sw{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px 4px;text-align:center;font-family:var(--display);font-weight:700;font-size:17px;min-height:64px;display:flex;flex-direction:column;align-items:center;justify-content:center}.sw b{color:var(--accent-d);font-size:22px}.sw.rolling{color:#A89D8F}
.sent{font-family:var(--display);font-size:24px;font-weight:700;text-align:center;margin:8px 0;min-height:34px}
#photon{display:none;align-items:center;gap:6px}#photon.on{display:flex}#ptrack{width:120px;height:8px;background:#E3D8C6;border-radius:4px;position:relative}#pdot{position:absolute;top:-3px;left:0;width:14px;height:14px;border-radius:50%;background:var(--ochre);box-shadow:0 0 8px var(--ochre)}
#flash{position:fixed;inset:0;background:rgba(194,94,60,.95);color:#fff;display:none;align-items:center;justify-content:center;flex-direction:column;z-index:98;font-family:var(--display);text-align:center;padding:40px}#flash.show{display:flex}#flash b{font-size:64px;line-height:1.1}#flash span{font-size:26px;margin-top:14px}
.quiz{display:grid;grid-template-columns:1.4fr 1fr;gap:16px;height:100%}.qcard{background:rgba(255,255,255,.8);border:1px solid var(--line);border-radius:18px;padding:18px 22px;display:flex;flex-direction:column}.qnum{color:var(--accent);font-weight:800;letter-spacing:2px;font-size:12px}.qtext{font-family:var(--display);font-size:30px;font-weight:700;line-height:1.2;margin:8px 0 12px;flex:1}
.qbar{height:12px;background:#E3D8C6;border-radius:6px;overflow:hidden;margin-bottom:10px}.qfill{height:100%;background:var(--accent);width:100%;transition:width 1s linear}.qans{background:var(--clay);border-left:4px solid var(--accent);border-radius:10px;padding:10px 14px;font-size:20px;display:none}.qans.open{display:block}
.qctl{display:flex;gap:8px;flex-wrap:wrap;margin-top:8px}.score{background:var(--ink);color:#F6EFE3;border-radius:18px;padding:16px 18px;text-align:center}.score .n{font-family:var(--display);font-size:64px;font-weight:700;line-height:1}.score .l{font-size:11px;letter-spacing:3px;color:#B9B3A6}
.tables{display:grid;grid-template-columns:1fr 1fr;gap:8px;margin-top:10px}.tbtn{background:#fff;border:1px solid var(--line);border-radius:12px;padding:10px;font-weight:800;cursor:pointer;font-family:var(--body);font-size:15px}.tbtn:hover{border-color:var(--accent)}.tbtn small{display:block;color:var(--ink2);font-weight:600}
.badge{display:none;margin-top:10px;background:#FBF1DC;border:1px solid #EBD9A8;border-radius:12px;padding:10px;text-align:center;font-weight:800}.badge.show{display:block}
.zones{display:grid;gap:10px;height:100%}.zone{background:rgba(255,255,255,.65);border:2px dashed #CDBFA6;border-radius:16px;padding:10px;min-height:90px;display:flex;flex-wrap:wrap;gap:6px;align-content:flex-start}.zone.over{border-color:var(--accent);background:var(--clay)}.zone-t{width:100%;font-weight:800;letter-spacing:1.5px;font-size:11.5px;color:var(--accent);text-transform:uppercase}
.wchip{background:#fff;border:2px solid var(--line);border-radius:999px;padding:5px 12px;font-weight:700;font-size:15px;cursor:grab;user-select:none}.wchip.ok{border-color:#5E9A5C;background:#EEF5EC}.wchip.bad{border-color:#C7352E;background:#FBECEA}
.bank{background:var(--sand);border-radius:16px;padding:10px;display:flex;flex-wrap:wrap;gap:6px;align-content:flex-start}
.vote{display:grid;grid-template-columns:repeat(4,1fr);gap:12px;height:100%}.vopt{background:rgba(255,255,255,.75);border:1px solid var(--line);border-radius:16px;padding:12px;display:flex;flex-direction:column;align-items:center;gap:8px}.vopt .vn{font-family:var(--display);font-weight:700;font-size:18px}.vbar{width:100%;flex:1;background:#EFE5D3;border-radius:10px;position:relative;overflow:hidden;min-height:80px}.vfill{position:absolute;left:0;right:0;bottom:0;height:0%;background:linear-gradient(var(--accent),var(--ochre));transition:height .4s}.vcount{font-family:var(--display);font-weight:700;font-size:30px;color:var(--accent-d)}
.predict{cursor:crosshair}.predict .truth{display:none}.predict.open .truth{display:block}
.small{font-size:14px}.center{text-align:center}
.two{display:grid;grid-template-columns:1fr 1fr;gap:10px}
.planet-chip{display:inline-flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:6px 16px 6px 8px;font-weight:800;margin:5px;font-size:19px}.planet-chip b{color:var(--accent-d)!important}
.dot{width:28px;height:28px;border-radius:50%;display:inline-block}
"""

JS = r"""
const slides=[...document.querySelectorAll('.slide')];let cur=0;const total=slides.length;
function show(i){slides[cur].classList.remove('active');cur=(i+total)%total;if(cur!==0)musicStop();slides[cur].classList.add('active');document.getElementById('pfill').style.width=(100*(cur+1)/total)+'%';document.getElementById('ctr').textContent=(cur+1)+' / '+total;location.hash='s'+(cur+1);}
let stageW=1280,fitT=null;
function fit(){const st=document.getElementById('stage');const a=innerWidth/Math.max(1,innerHeight);const W=Math.max(1100,Math.min(1600,Math.round(720*a)));if(W!==stageW){stageW=W;st.style.width=W+'px';clearTimeout(fitT);fitT=setTimeout(()=>{if(typeof fitAll==='function')fitAll();},120);}const s=Math.min(innerWidth/W,innerHeight/720);st.style.transform='translate(-50%,-50%) scale('+s+')';}
addEventListener('resize',fit);fit();setTimeout(fit,300);
function toggleAns(b){const a=b.nextElementSibling;a.classList.toggle('open');b.textContent=a.classList.contains('open')?'Hide':(b.dataset.l||(b.dataset.l=b.textContent));fitSlide(b.closest('.slide'));}
function toggleSwap(b){const s=b.closest('.swap');s.classList.toggle('open');b.textContent=s.classList.contains('open')?'Hide':(b.dataset.l||(b.dataset.l=b.textContent));fitSlide(b.closest('.slide'));}
function revealWS(b){const s=b.parentElement.querySelector('.ws');s.classList.toggle('on');b.textContent=s.classList.contains('on')?'Hide the circles':'Reveal: circle the words';}
function revealAll(){slides[cur].querySelectorAll('.reveal').forEach(b=>{if(b.classList.contains('swapbtn')){if(!b.closest('.swap').classList.contains('open'))toggleSwap(b);}else if(b.onclick&&b.getAttribute('onclick').startsWith('revealWS')){const s=b.parentElement.querySelector('.ws');if(!s.classList.contains('on'))revealWS(b);}else{const a=b.nextElementSibling;if(a&&!a.classList.contains('open'))toggleAns(b);}});fitSlide(slides[cur]);}
let tInt=null;
function startTimer(el){if(el.classList.contains('running'))return;if(el.classList.contains('done')){resetTimer(el);return;}
 el.classList.add('running');let left=+el.dataset.seconds;const tot=left;const d=el.querySelector('.t-digits'),r=el.querySelector('.t-ring');
 const tick=()=>{left--;d.textContent=String(Math.floor(left/60)).padStart(2,'0')+':'+String(left%60).padStart(2,'0');r.style.strokeDashoffset=(276.5*(1-left/tot))+'';
  if(left<=10)el.classList.add('final');
  if(left<=0){clearInterval(tInt);tInt=null;el.classList.remove('running');el.classList.add('done');d.textContent="TIME'S UP";timeUp();}};
 tInt=setInterval(tick,1000);}
function resetTimer(el){clearInterval(tInt);tInt=null;el.classList.remove('running','final','done');const s=+el.dataset.seconds;el.querySelector('.t-digits').textContent=String(Math.floor(s/60)).padStart(2,'0')+':'+String(s%60).padStart(2,'0');el.querySelector('.t-ring').style.strokeDashoffset='0';}
function timeUp(){beep(880,0.2,3);const o=document.getElementById('timeup');o.classList.add('show');setTimeout(()=>o.classList.remove('show'),4000);}
function playFilm(el,id){if(location.protocol==='http:'||location.protocol==='https:'){el.innerHTML='<iframe src="https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0&modestbranding=1" referrerpolicy="strict-origin-when-cross-origin" allow="autoplay; fullscreen; encrypted-media" allowfullscreen style="position:absolute;inset:0;width:100%;height:100%;border:0"></iframe>';el.onclick=null;el.style.cursor='default';return;}const u='https://www.youtube.com/watch?v='+id+'&autoplay=1';const W=screen.availWidth,H=screen.availHeight;let w=null;try{w=window.open(u,'ppp_film','popup=yes,width='+W+',height='+H+',left=0,top=0');}catch(e){}if(!w){w=window.open(u,'_blank');}const cap=el.querySelector('.film-cap span');if(cap)cap.textContent='Film is open in its own window · press F there for full screen · close that window to come back here';if(w){const t=setInterval(()=>{if(w.closed){clearInterval(t);if(cap)cap.textContent='Click to open the film again';}},800);}}
function fs(){if(!document.fullscreenElement){const r=document.documentElement.requestFullscreen();if(r&&r.catch)r.catch(()=>{});}else document.exitFullscreen();}
document.addEventListener('fullscreenchange',()=>{document.body.classList.toggle('fsmode',!!document.fullscreenElement);setTimeout(fit,50);setTimeout(fit,400);});
function musicToggle(b){const a=document.getElementById('music');if(!a)return;if(a.paused){a.volume=0.9;a.play().then(()=>{b.textContent='❚❚ Pause music';b.classList.add('on');}).catch(()=>{b.textContent='♪ No connection';});}else{a.pause();b.textContent='♪ Play music';b.classList.remove('on');}}
function musicStop(){const a=document.getElementById('music');if(a&&!a.paused){a.pause();const b=document.querySelector('.mbtn');if(b){b.textContent='♪ Play music';b.classList.remove('on');}}}
function toggleBar(el){el.classList.toggle('open');if(typeof fitSlide==='function')fitSlide(slides[cur]);}
addEventListener('keydown',e=>{const k=e.key;
 if(k==='ArrowRight'||k===' '||k==='PageDown'){show(cur+1);e.preventDefault();}
 else if(k==='ArrowLeft'||k==='PageUp'){show(cur-1);e.preventDefault();}
 else if(k==='Home'){show(0);}else if(k==='End'){show(total-1);}
 else if(k==='t'||k==='T'){const t=slides[cur].querySelector('.timer');if(t)startTimer(t);}
 else if(k==='r'||k==='R'){const t=slides[cur].querySelector('.timer');if(t)resetTimer(t);}
 else if(k==='a'||k==='A'){revealAll();}
 else if(k==='n'||k==='N'){const n=slides[cur].querySelector('.notes');if(n)n.classList.toggle('open');}
 else if(k==='f'||k==='F'){fs();}
 else if(k==='g'||k==='G'){const i=slides.findIndex(s=>s.dataset.gp);if(i>=0)show(i);}
 else if(k==='p'||k==='P'){startPhoton();}
 else if(k==='Escape'){document.getElementById('timeup').classList.remove('show');document.getElementById('flash').classList.remove('show');}});
document.getElementById('stage').addEventListener('click',e=>{if(e.composedPath().some(n=>n.matches&&n.matches('.timer,.reveal,.film,a,button,.notes,.vp,.ws,.hud,.drag,.spin,.quiz,svg,.bar,.zones,.bank,.vote,.music,iframe,audio')))return;const r=document.getElementById('stage').getBoundingClientRect();show((e.clientX-r.left)/r.width>0.5?cur+1:cur-1);});
// orbit animation (any .orbits svg)
(function(){const svgs=[...document.querySelectorAll('svg.orbits')];if(!svgs.length)return;let t=0,paused=false;
 svgs.forEach(s=>s.addEventListener('click',()=>paused=!paused));
 function step(){if(!paused)t+=1/60;svgs.forEach(s=>{s.querySelectorAll('[data-r]').forEach(g=>{const r=+g.dataset.r,T=+g.dataset.t,a0=+g.dataset.a;const a=a0+t*2*Math.PI/T;const cx=+s.dataset.cx,cy=+s.dataset.cy;g.setAttribute('transform','translate('+(cx+r*Math.cos(a))+','+(cy+r*Math.sin(a))+')');});});requestAnimationFrame(step);}step();})();

// ---- auto-fit: grow text to fill each slide, shrink if a reveal overflows
function overflows(s){const b=s.querySelector('.body');if(!b)return false;const br=b.getBoundingClientRect();let o=false;
 b.querySelectorAll('*').forEach(e=>{if(o)return;if(e.closest('svg')&&e.tagName.toLowerCase()!=='svg')return;if(e.closest('.notes'))return;
  const r=e.getBoundingClientRect();if(r.height>0&&(r.bottom>br.bottom+1||r.right>br.right+1))o=true;});return o;}
function fitSlide(s){const b=s.querySelector('.body');if(!b)return;const was=s.classList.contains('active');if(!was)s.classList.add('active');
 let lo=0.7,hi=+(s.dataset.maxzoom||1.4),best=lo;for(let i=0;i<9;i++){const mid=(lo+hi)/2;b.style.zoom=mid;if(overflows(s))hi=mid;else{best=mid;lo=mid;}}
 b.style.zoom=best;if(!was)s.classList.remove('active');}
function fitAll(){slides.forEach(fitSlide);}
if(document.fonts&&document.fonts.ready){document.fonts.ready.then(fitAll);}fitAll();

// ---- sound
function beep(f=880,d=0.18,n=1){try{const ac=new (window.AudioContext||window.webkitAudioContext)();for(let i=0;i<n;i++){const o=ac.createOscillator(),g=ac.createGain();o.frequency.value=f;o.connect(g);g.connect(ac.destination);const t=ac.currentTime+i*(d+0.08);g.gain.setValueAtTime(0.0001,t);g.gain.exponentialRampToValueAtTime(0.25,t+0.02);g.gain.exponentialRampToValueAtTime(0.0001,t+d);o.start(t);o.stop(t+d+0.02);}}catch(e){}}
// ---- drag to order
let dragSrc=null;
function dragInit(c){c.querySelectorAll('.dchip').forEach(ch=>{ch.draggable=true;
 ch.addEventListener('dragstart',e=>{dragSrc=ch;e.dataTransfer.effectAllowed='move';});
 ch.addEventListener('dragover',e=>{e.preventDefault();ch.classList.add('over');});
 ch.addEventListener('dragleave',()=>ch.classList.remove('over'));
 ch.addEventListener('drop',e=>{e.preventDefault();ch.classList.remove('over');if(!dragSrc||dragSrc===ch)return;const kids=[...c.children];const a=kids.indexOf(dragSrc),b=kids.indexOf(ch);if(a<b)c.insertBefore(dragSrc,ch.nextSibling);else c.insertBefore(dragSrc,ch);relabel(c);});});relabel(c);}
function relabel(c){[...c.children].forEach((ch,i)=>{ch.querySelector('.slot').textContent='POSITION '+(i+1);ch.classList.remove('ok','bad');});}
function dragCheck(btn){const c=btn.closest('.slide').querySelector('.drag');const order=c.dataset.order.split(',');let all=true;[...c.children].forEach((ch,i)=>{const ok=ch.dataset.n===order[i];ch.classList.add(ok?'ok':'bad');if(!ok)all=false;});if(all)beep(1046,0.15,3);else beep(220,0.25,1);}
function dragShuffle(btn){const c=btn.closest('.slide').querySelector('.drag');const kids=[...c.children];kids.sort(()=>Math.random()-0.5).forEach(k=>c.appendChild(k));relabel(c);}
document.querySelectorAll('.drag').forEach(c=>{dragInit(c);dragShuffle({closest:()=>c.closest('.slide')});});
// ---- drag words into zones
let zSrc=null;
document.querySelectorAll('.wchip').forEach(ch=>{ch.draggable=true;ch.addEventListener('dragstart',()=>{zSrc=ch;});});
document.querySelectorAll('.zone,.bank').forEach(z=>{z.addEventListener('dragover',e=>{e.preventDefault();z.classList.add('over');});z.addEventListener('dragleave',()=>z.classList.remove('over'));
 z.addEventListener('drop',e=>{e.preventDefault();z.classList.remove('over');if(zSrc){z.appendChild(zSrc);zSrc.classList.remove('ok','bad');fitSlide(z.closest('.slide'));}});});
function zoneCheck(btn){const sl=btn.closest('.slide');sl.querySelectorAll('.zone').forEach(z=>{z.querySelectorAll('.wchip').forEach(ch=>{const ok=(ch.dataset.z||'').split('|').includes(z.dataset.z);ch.classList.add(ok?'ok':'bad');});});sl.querySelectorAll('.bank .wchip').forEach(ch=>ch.classList.add('bad'));beep(988,0.12,2);}
function zoneSolve(btn){const sl=btn.closest('.slide');sl.querySelectorAll('.wchip').forEach(ch=>{const z=sl.querySelector('.zone[data-z="'+(ch.dataset.z||'').split('|')[0]+'"]');if(z)z.appendChild(ch);ch.classList.remove('bad');ch.classList.add('ok');});fitSlide(sl);}
// ---- class vote tally
function vote(btn,d){const o=btn.closest('.vopt');const c=o.querySelector('.vcount');let n=Math.max(0,(+c.textContent)+d);c.textContent=n;const all=[...o.parentElement.querySelectorAll('.vopt')];const mx=Math.max(1,...all.map(x=>+x.querySelector('.vcount').textContent));all.forEach(x=>{x.querySelector('.vfill').style.height=(100*(+x.querySelector('.vcount').textContent)/mx)+'%';});if(d>0)beep(880,0.06,1);}
// ---- predict by clicking on an svg
document.querySelectorAll('svg.predict').forEach(sv=>{sv.addEventListener('click',e=>{if(sv.classList.contains('open'))return;const pt=sv.createSVGPoint();pt.x=e.clientX;pt.y=e.clientY;const p=pt.matrixTransform(sv.getScreenCTM().inverse());let g=sv.querySelector('.marks');const n=g.childElementCount+1;g.insertAdjacentHTML('beforeend','<g><circle cx="'+p.x+'" cy="'+p.y+'" r="9" fill="#FFB627" stroke="#fff" stroke-width="2"/><text x="'+p.x+'" y="'+(p.y+4)+'" text-anchor="middle" font-size="10" font-weight="800" fill="#0B1430">'+n+'</text></g>');});});
function predictReveal(btn){const sv=btn.closest('.slide').querySelector('svg.predict');sv.classList.toggle('open');btn.textContent=sv.classList.contains('open')?'Hide the truth':'Reveal the truth';}
// ---- spin the mnemonic
const SPIN=[["My","Many","Mighty","Muddy","Magic","Monkeys","Messy","Marvin's"],["Very","Vicious","Vegetarian","Velvet","Violet","Vampire","Volcano","Vanilla"],["Elephants","Eagles","Elves","Emus","Eggs","Engines","Earwigs","Experts"],["Make","Munch","Mostly","Marshmallow","Mustard","Meatball","Mango","Mud"],["Just","Juggling","Jelly","Jumping","Jam","Jolly","Jigsaw","Jet"],["Seven","Sticky","Silly","Sausages","Spaghetti","Socks","Sunday","Slippers"],["Under","Upside-down","Umbrellas","Unicorns","Until","Using","Usually","Upstairs"],["Nightly","Noodles","Napkins","Noses","Never","Nachos","Nervously","Noisily"]];
function spinMnemonic(btn){const sl=btn.closest('.slide');const ws=[...sl.querySelectorAll('.sw')];const out=sl.querySelector('.sent');out.textContent='';let step=0;ws.forEach(w=>w.classList.add('rolling'));
 const iv=setInterval(()=>{step++;ws.forEach((w,i)=>{if(step<10+i*2){w.querySelector('.word').textContent=SPIN[i][Math.floor(Math.random()*SPIN[i].length)];}else{w.classList.remove('rolling');}});
  if(step>=26){clearInterval(iv);out.textContent=ws.map(w=>w.querySelector('.word').textContent).join(' ')+'.';beep(784,0.12,2);}},70);}
// ---- photon clock (8 min 20 s from Sun to Earth)
let photonT0=null,photonIv=null;
function startPhoton(){if(photonT0)return;photonT0=Date.now();document.getElementById('photon').classList.add('on');beep(660,0.1,1);
 photonIv=setInterval(()=>{const el=(Date.now()-photonT0)/1000,tot=500;const f=Math.min(1,el/tot);document.getElementById('pdot').style.left=(f*106)+'px';const left=Math.max(0,tot-el);document.getElementById('pleft').textContent=String(Math.floor(left/60)).padStart(2,'0')+':'+String(Math.floor(left%60)).padStart(2,'0');
  if(f>=1){clearInterval(photonIv);const fl=document.getElementById('flash');fl.innerHTML='<b>The light has arrived.</b><span>The sunlight that left the Sun when we started has just reached Earth: 150 million km in 8 minutes 20 seconds.</span>';fl.classList.add('show');beep(880,0.2,3);setTimeout(()=>fl.classList.remove('show'),9000);}},1000);}
// ---- exit quiz with class score
let Q=null;
function quizInit(sl){const data=JSON.parse(sl.querySelector('.quiz').dataset.q);Q={data,i:-1,score:0,iv:null,sl};quizNext(sl.querySelector('.qctl button'));}
function quizNext(btn){const sl=btn.closest('.slide');if(!Q||Q.sl!==sl)return quizInit(sl);clearInterval(Q.iv);Q.i++;const c=sl.querySelector('.qcard');
 if(Q.i>=Q.data.length){c.querySelector('.qnum').textContent='ROUND COMPLETE';c.querySelector('.qtext').textContent='Class score: '+Q.score+' / '+Q.data.length*1+'. '+(Q.score>=Q.data.length?'Every table earned its Knight.':'Which question beat us? Say it before you leave.');c.querySelector('.qans').classList.remove('open');c.querySelector('.qfill').style.width='100%';if(Q.score>=Q.data.length-1)sl.querySelector('.badge').classList.add('show');beep(1046,0.15,3);return;}
 const [q,a]=Q.data[Q.i];c.querySelector('.qnum').textContent='QUESTION '+(Q.i+1)+' OF '+Q.data.length+' · 20 SECONDS';c.querySelector('.qtext').textContent=q;const ans=c.querySelector('.qans');ans.textContent=a;ans.classList.remove('open');
 const f=c.querySelector('.qfill');f.style.transition='none';f.style.width='100%';let left=20;setTimeout(()=>{f.style.transition='width 1s linear';},50);
 Q.iv=setInterval(()=>{left--;f.style.width=(left/20*100)+'%';if(left<=0){clearInterval(Q.iv);beep(440,0.3,1);}},1000);}
function quizReveal(btn){const c=btn.closest('.qcard');c.querySelector('.qans').classList.toggle('open');clearInterval(Q&&Q.iv);}
function quizPoint(btn){if(!Q)return;Q.score++;const sl=btn.closest('.slide');sl.querySelector('.score .n').textContent=Q.score;btn.querySelector('small').textContent='+1 · '+((+btn.dataset.w||0)+1)+' wins';btn.dataset.w=(+btn.dataset.w||0)+1;beep(988,0.1,1);}
const m=location.hash.match(/s(\d+)/);show(m?+m[1]-1:0);
"""

THEMES = {
    "astronomy": """:root{--paper:#EEF0F7;--paper2:#E2E6F1;--ink:#1B2238;--ink2:#55607A;--accent:#6A4C9C;--accent-d:#51387C;--sage:#3B4A78;--sage-d:#263253;--ochre:#E6B547;--clay:#ECE6F5;--mint:#E6EAF4;--light:#E6EAF4;--line:#D3D6E6;--night:#0F1630;--sand:#ECEAF4;--blue:#3B4A78;--teal:#3B4A78}
html,body{background:#B9BDD1}#stage{background-image:radial-gradient(rgba(60,70,120,.07) 1px,transparent 1.2px)}#stage:before{background:linear-gradient(var(--sage),var(--accent) 55%,var(--ochre))}
.card.sand{border-color:#D9D5EA}.card.light{border-color:#CFD5E6}.bar.strat .bl,.bar.strat .bh{color:#C9D2EA}.bar.bloom .bl,.bar.bloom .bh{color:#DCD2F0}.title-r{background:radial-gradient(circle at 30% 40%,#2A2F5A,var(--night) 60%)}#ptrack,.qbar{background:#D3D6E6}""",
}

def build(lesson_no, lesson_title, slides_html, theme=None):
    tcss = THEMES.get(theme, "")
    doc = f"""<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><title>Planets, Pulls &amp; Power · Lesson {lesson_no} · {esc(lesson_title)}</title>
<meta name="viewport" content="width=device-width,initial-scale=1"><style>{CSS}{tcss}</style></head><body>
<div id="stage">{slides_html}
<div class="hud"><span>Planets, Pulls &amp; Power · Lesson {lesson_no} · {esc(lesson_title)}</span><div class="pbar"><div id="pfill"></div></div><span id="ctr"></span><div id="photon"><span>☀ light</span><div id="ptrack"><div id="pdot"></div></div><span id="pleft">08:20</span><span>🌍</span></div><span>→ next · T timer · A reveal all · N notes · G game plan · P photon</span><button onclick="fs()">⛶ Full screen (F)</button></div>
</div>
<div id="timeup"><b>TIME'S UP!</b><span>PENS DOWN · EYES UP</span></div><div id="flash"></div>
<script>{JS}</script></body></html>"""
    return doc

def write(path, html_doc):
    open(path, "w").write(html_doc); return len(html_doc.encode())
