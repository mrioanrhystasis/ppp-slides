# diagrams.py — hand-built SVG science diagrams for Planets, Pulls & Power
import math, random
from bodies import body as _body
random.seed(7)
NIGHT = "#1F2233"
GOLD = "#E9C46A"
SKY = "#9BC1E6"
MUTED = "#B9B3A6"
GRID = "#3F4360"

PLANETS = [  # name, distance Mkm, diameter thousand km, year (Earth years), colors (light, dark)
    ("Mercury", 57.9, 4.9, 0.24, ("#B9B2A8", "#6E675F")),
    ("Venus", 108.2, 12.1, 0.62, ("#F1D9A6", "#B98A3B")),
    ("Earth", 149.6, 12.8, 1.00, ("#5DA9F5", "#1E4F9B")),
    ("Mars", 227.9, 6.8, 1.88, ("#E07A4F", "#8F3A1C")),
    ("Jupiter", 778.5, 139.8, 11.86, ("#E9C9A0", "#A66A3B")),
    ("Saturn", 1432.0, 116.5, 29.45, ("#F0DDA8", "#B59651")),
    ("Uranus", 2867.0, 50.7, 84.02, ("#A8E6EA", "#3C9DA8")),
    ("Neptune", 4515.0, 49.2, 164.79, ("#6C8CF5", "#223E9E")),
]
DEFS_DONE = set()

def grad_defs(prefix=""):
    out = ["<defs>"]
    for n, _, _, _, (lt, dk) in PLANETS:
        out.append(f'<radialGradient id="{prefix}g{n}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{lt}"/><stop offset="1" stop-color="{dk}"/></radialGradient>')
    out.append(f'<radialGradient id="{prefix}gSun" cx="40%" cy="40%" r="70%"><stop offset="0" stop-color="#FFF4C2"/><stop offset=".55" stop-color="#FFB627"/><stop offset="1" stop-color="#E8591B"/></radialGradient>')
    out.append(f'<filter id="{prefix}glow" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="6" result="b"/><feMerge><feMergeNode in="b"/><feMergeNode in="SourceGraphic"/></feMerge></filter>')
    out.append("</defs>")
    return "".join(out)

def planet_circle(n, cx, cy, r, prefix="", ring=False, flip=False):
    return _body(n, cx, cy, r, ring=ring, flip=flip)

def sun(cx, cy, r):
    return _body("Sun", cx, cy, r)

def stars(w, h, n=90):
    return "".join(f'<circle cx="{random.uniform(0,w):.0f}" cy="{random.uniform(0,h):.0f}" r="{random.uniform(.4,1.4):.1f}" fill="#fff" opacity="{random.uniform(.3,.9):.2f}"/>' for _ in range(n))

def label(x, y, text, size=13, fill="#fff", anchor="middle", weight=600, opacity=1, halo="#1F2233"):
    st = "" if halo == "none" else f' stroke="{halo}" stroke-width="{2.5 if halo != "#fff" else 1.5}" paint-order="stroke" stroke-linejoin="round"'
    return f'<text x="{x}" y="{y}" font-family="Nunito,Inter,Arial" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" opacity="{opacity}"{st}>{text}</text>'

def callout(x1, y1, x2, y2, text, size=12, fill=GOLD):
    return (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{fill}" stroke-width="1.2" opacity=".9"/>'
            f'<circle cx="{x2}" cy="{y2}" r="2.5" fill="{fill}"/>' + label(x1, y1-6, text, size, fill, "middle", 700))

# ---------------------------------------------------------------- 1. animated orbits
def solar_system_orbits(w=980, h=660, animate=True):
    cx, cy = 490, 318
    radii = [62, 92, 120, 148, 205, 240, 272, 300]
    sizes = [5, 8, 8.5, 6.5, 20, 17, 12, 12]
    T = [3.5, 5.6, 7.1, 9.8, 24, 38, 65, 91]   # seconds per orbit on screen (sqrt of real ratio ×7)
    out = [f'<svg class="{"orbits" if animate else ""}" data-cx="{cx}" data-cy="{cy}" viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("o")]
    out.append(f'<rect width="{w}" height="{h}" fill="#1F2233"/>' + stars(w, h, 120))
    for i, r in enumerate(radii):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{"#5C6A8C" if i < 4 else "#4A5578"}" stroke-width="1" stroke-dasharray="3 4"/>')
    for _ in range(300):
        a = random.uniform(0, 2*math.pi); r = random.uniform(166, 186)
        out.append(f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="{random.uniform(.6,1.5):.1f}" fill="#C9B79C" opacity=".8"/>')
    out.append(f'{sun(cx, cy, 30)}')
    for i, (n, d, dia, yr, _) in enumerate(PLANETS):
        a0 = (i*0.9) % (2*math.pi)
        r, s_ = radii[i], sizes[i]
        attrs = f' data-r="{r}" data-t="{T[i]}" data-a="{a0:.3f}"' if animate else ""
        x, y = cx + r*math.cos(a0), cy + r*math.sin(a0)
        out.append(f'<g{attrs} transform="translate({x:.1f},{y:.1f})">')
        out.append(planet_circle(n, 0, 0, s_, "o", ring=(n == "Saturn")))
        out.append(label(0, -s_-6, n.upper(), 10.5 if i < 4 else 12, "#fff", "middle", 800))
        out.append("</g>")
    out.append(label(20, 30, "OUR SOLAR SYSTEM · top view", 17, "#fff", "start", 800))
    out.append(label(20, 50, "Orbits: nearly circular, counterclockwise seen from above the North Pole.", 12.5, "#CFC9BC", "start"))
    out.append(label(cx, cy+48, "THE SUN", 11, "#E9C46A", "middle", 800))
    # legend strip
    ly = h-62
    out.append(f'<rect x="20" y="{ly-16}" width="{w-40}" height="56" rx="10" fill="#2A2E45" opacity=".9"/>')
    out.append(f'<line x1="40" y1="{ly}" x2="70" y2="{ly}" stroke="#5C6A8C" stroke-width="2" stroke-dasharray="3 4"/>' + label(80, ly+4, "INNER PLANETS · the four small, rocky worlds close to the Sun", 12, "#9BC1E6", "start", 700))
    out.append(f'<line x1="40" y1="{ly+22}" x2="70" y2="{ly+22}" stroke="#4A5578" stroke-width="2" stroke-dasharray="3 4"/>' + label(80, ly+26, "OUTER PLANETS · the four giants, far apart beyond the asteroid belt", 12, "#9BC1E6", "start", 700))
    out.append(f'<circle cx="{w-380}" cy="{ly}" r="2" fill="#C9B79C"/><circle cx="{w-374}" cy="{ly-3}" r="1.5" fill="#C9B79C"/><circle cx="{w-386}" cy="{ly+3}" r="1.5" fill="#C9B79C"/>' + label(w-362, ly+4, "ASTEROID BELT · millions of rocky objects", 12, "#E9C46A", "start", 700))
    out.append(label(w-362, ly+26, "Sizes to scale with each other; distances compressed.", 11.5, "#CFC9BC", "start"))
    if animate: out.append(label(w-20, 30, "click to pause · speeds in proportion to the real years", 11, "#B9B3A6", "end"))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 2. sizes to scale
def planet_sizes(h=460):
    k = 230/139.8  # px per thousand km
    # lay out first
    pos = []; x = 120
    for i, (n, d, dia, yr, _) in enumerate(PLANETS):
        r = dia*k/2; gap = 30 if i < 4 else 40
        if n == "Saturn": gap += 115
        x += r + gap; pos.append((n, dia, x, r)); x += r + (gap if n != "Saturn" else 40)
    w = int(x + 40)
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("s"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 80)]
    sunR = 1392*k/2
    out.append(f'<defs><radialGradient id="sgSunEdge" cx="50%" cy="50%" r="50%"><stop offset=".80" stop-color="#FFE08A"/><stop offset=".93" stop-color="#FFB627"/><stop offset=".985" stop-color="#F08A1E"/><stop offset="1" stop-color="#C9561A"/></radialGradient><filter id="sglowE" x="-10%" y="-10%" width="120%" height="120%"><feGaussianBlur stdDeviation="18"/></filter></defs>')
    out.append(f'<circle cx="{-sunR+64}" cy="{h/2}" r="{sunR+26}" fill="#FFB627" opacity=".28" filter="url(#sglowE)"/>')
    out.append(f'<circle cx="{-sunR+64}" cy="{h/2}" r="{sunR}" fill="url(#sgSunEdge)"/>')
    out.append(f'<circle cx="{-sunR+64}" cy="{h/2}" r="{sunR}" fill="url(#sgSunEdge)" filter="url(#sgrain)" opacity=".5"/>')
    out.append('<defs><filter id="sgrain" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency=".09" numOctaves="3" seed="7" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .6  0 0 0 0 .6  0 0 0 0 .6  0 0 0 .5 0" result="g"/><feBlend in="SourceGraphic" in2="g" mode="multiply" result="m"/><feComposite in="m" in2="SourceGraphic" operator="in"/></filter></defs>')
    out.append(label(80, 36, "← THE SUN'S EDGE, same scale", 12, "#E9C46A", "start", 800))
    out.append(label(80, 52, "1,392 thousand km across · 109 Earths wide", 11, "#E9C46A", "start"))
    cy = h/2 + 20
    dys = [-70, -120, -70, -120]
    for i, (n, dia, x, r) in enumerate(pos):
        out.append(planet_circle(n, x, cy, r, "s", ring=(n == "Saturn")))
        if i < 4:
            dy = dys[i]
            out.append(f'<line x1="{x}" y1="{cy-r-3}" x2="{x}" y2="{cy+dy+8}" stroke="#8A93B0" stroke-width="1"/>')
            out.append(label(x, cy+dy, n.upper(), 11.5, "#fff", "middle", 800) + label(x, cy+dy+14, f"{dia:g} thousand km", 10.5, "#CFC9BC"))
        else:
            ly = cy + r + 22
            out.append(label(x, ly, n.upper(), 12, "#fff", "middle", 800) + label(x, ly+15, f"{dia:g} thousand km", 11, "#CFC9BC"))
    out.append(label(w-16, 36, "PLANET SIZES TO SCALE", 16, "#fff", "end", 800))
    out.append(label(w-16, 54, "Jupiter is 11 Earths wide. Earth is 2.6 Mercurys wide.", 11.5, "#CFC9BC", "end"))
    x1, x2 = pos[0][2]-20, pos[3][2]+20
    out.append(f'<rect x="{x1}" y="{h-40}" width="{x2-x1}" height="2" fill="#9BC1E6"/>' + label((x1+x2)/2, h-18, "the four rocky INNER planets", 11.5, "#9BC1E6", "middle", 700))
    x1, x2 = pos[4][2]-pos[4][3], pos[7][2]+pos[7][3]
    out.append(f'<rect x="{x1}" y="{h-40}" width="{x2-x1}" height="2" fill="#E9C46A"/>' + label((x1+x2)/2, h-18, "the four giant OUTER planets", 11.5, "#E9C46A", "middle", 700))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 3. distances to scale
def distance_bar(w=1100, h=400):
    k = 1000/4515
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("d"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 70)]
    y = 290; x0 = 60
    out.append(f'<line x1="{x0}" y1="{y}" x2="{x0+1000}" y2="{y}" stroke="#4A5578" stroke-width="2"/>')
    out.append(f'{sun(x0, y, 16)}' + label(x0, y+40, "SUN", 11, "#E9C46A", "middle", 800))
    for i, (n, d, dia, yr, _) in enumerate(PLANETS):
        x = x0 + d*k
        if i < 4:
            out.append(f'<circle cx="{x}" cy="{y}" r="2.5" fill="#fff"/>'); continue
        out.append(planet_circle(n, x, y, 7, "d", ring=(n == "Saturn")))
        out.append(label(x, y+40, n.upper(), 11, "#fff", "middle", 800) + label(x, y+54, f"{d:g} million km", 10.5, "#CFC9BC"))
    for mk in (1000, 2000, 3000, 4000):
        x = x0 + mk*k
        out.append(f'<line x1="{x}" y1="{y-6}" x2="{x}" y2="{y+6}" stroke="#B9B3A6"/>' + label(x, y-14, f"{mk:,} million km", 10, "#B9B3A6"))
    # inset for the inner planets (×8)
    ix, iy, iw, ih = 60, 90, 560, 110; kk = iw/260
    out.append(f'<rect x="{x0-8}" y="{y-14}" width="{260*k+16}" height="28" rx="6" fill="none" stroke="#E9C46A" stroke-dasharray="3 3"/>')
    out.append(f'<line x1="{x0-8}" y1="{y-14}" x2="{ix}" y2="{iy+ih}" stroke="#E9C46A" stroke-dasharray="3 3" opacity=".7"/><line x1="{x0+260*k+8}" y1="{y-14}" x2="{ix+iw}" y2="{iy+ih}" stroke="#E9C46A" stroke-dasharray="3 3" opacity=".7"/>')
    out.append(f'<rect x="{ix}" y="{iy}" width="{iw}" height="{ih}" rx="12" fill="#2A2E45" stroke="#E9C46A" stroke-width="1.5"/>')
    out.append(f'<line x1="{ix+16}" y1="{iy+62}" x2="{ix+iw-16}" y2="{iy+62}" stroke="#4A5578" stroke-width="2"/>')
    out.append(f'{sun(ix+16, iy+62, 10)}')
    for i, (n, d, dia, yr, _) in enumerate(PLANETS[:4]):
        x = ix+16 + d*kk
        out.append(planet_circle(n, x, iy+62, 5, "d"))
        up = i % 2 == 0
        out.append(label(x, iy+62-18 if up else iy+62+26, n.upper(), 10.5, "#fff", "middle", 800) + label(x, iy+62-6 if up else iy+62+38, f"{d:g} Mkm", 9.5, "#CFC9BC"))
    out.append(label(ix+10, iy-8, "ZOOM ×8 · the inner planets, crowded close to the Sun", 11.5, "#E9C46A", "start", 700))
    out.append(label(20, 30, "DISTANCES TO SCALE · 1 pixel = 4.5 million km", 16, "#fff", "start", 800))
    out.append(label(20, 50, "At this scale the planets themselves would be far too small to see: the dots are only markers.", 11.5, "#CFC9BC", "start"))
    out.append(label(w-20, h-18, "Space is mostly space.", 15, "#E9C46A", "end", 800))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 4. the Sun's share
def sun_share(w=1100, h=420):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("u"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 60)]
    # 100 squares
    gx, gy, s = 40, 90, 26
    for i in range(100):
        r, c = divmod(i, 20)
        fillc = "#FFB627" if i < 99 else "#5DA9F5"
        out.append(f'<rect x="{gx+c*s}" y="{gy+r*s}" width="{s-3}" height="{s-3}" rx="3" fill="{fillc}"/>')
    out.append(label(gx, 60, "ALL THE MATTER IN THE SOLAR SYSTEM · 100 squares", 15, "#fff", "start", 800))
    out.append(label(gx, gy+5*s+30, "99 gold squares = the Sun.", 15, "#E9C46A", "start", 700))
    out.append(label(gx, gy+5*s+54, "1 blue square = all 8 planets + over 400 moons +", 13, "#CFC9BC", "start"))
    out.append(label(gx, gy+5*s+72, "millions of asteroids + every comet, together.", 13, "#CFC9BC", "start"))
    out.append(label(gx, gy+5*s+96, "(Generous: the real share is about 0.14%.)", 11.5, "#B9B3A6", "start"))
    # Sun vs Earth circles
    sx, sy, R = 780, 215, 165
    out.append(f'{sun(sx, sy, R)}')
    out.append(f'<circle cx="{sx+R+40}" cy="{sy}" r="{R/109:.2f}" fill="#5DA9F5"/>')
    out.append(f'<circle cx="{sx+R+40}" cy="{sy}" r="9" fill="none" stroke="#5DA9F5" stroke-width="1"/>')
    out.append(label(sx+R+40, sy+26, "EARTH", 10.5, "#9BC1E6", "middle", 800) + label(sx+R+40, sy+39, "to scale", 10, "#9BC1E6"))
    out.append(label(sx, 30, "THE SUN · 109 Earths wide", 15, "#fff", "middle", 800))
    out.append(label(sx, h-14, "more than a million Earths would fit inside it", 13, "#E9C46A", "middle", 700))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 5. peppercorn field
def _pitch(out, fx, fy, k, sq, prefix):
    fw, fh = 105*k, 68*k*sq
    out.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" rx="6" fill="#2E7D4F"/>')
    for i in range(8):
        out.append(f'<rect x="{fx+i*fw/8}" y="{fy}" width="{fw/8}" height="{fh}" fill="#fff" opacity="{0.05 if i%2 else 0}"/>')
    out.append(f'<rect x="{fx}" y="{fy}" width="{fw}" height="{fh}" fill="none" stroke="#fff" stroke-width="2"/>')
    cx, cy = fx+fw/2, fy+fh/2
    out.append(f'<line x1="{cx}" y1="{fy}" x2="{cx}" y2="{fy+fh}" stroke="#fff" stroke-width="2"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="{9.15*k}" ry="{9.15*k*sq}" fill="none" stroke="#fff" stroke-width="2"/>')
    for gx in (fx, fx+fw-16.5*k):
        out.append(f'<rect x="{gx}" y="{cy-20.2*k*sq}" width="{16.5*k}" height="{40.3*k*sq}" fill="none" stroke="#fff" stroke-width="2"/>')
    out.append(f'{sun(cx, cy, 9)}')
    out.append(label(cx, cy-16, "SUN · 14 cm ball", 11, "#E9C46A", "middle", 800))
    return fw, fh, cx, cy

def peppercorn_field(w=1500, h=400):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("p"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>']
    k = 7.0; fx, fy = 40, 50
    fw, fh, cx, cy = _pitch(out, fx, fy, k, 0.62, "p")
    walk = [("Mercury", 5.8, "grain of salt"), ("Venus", 10.8, "peppercorn"), ("Earth", 15.0, "peppercorn"), ("Mars", 22.8, "pinhead")]
    rows_y = [40, 70, 100, 40]
    for i, (n, m, obj) in enumerate(walk):
        x = cx + m*k
        out.append(f'<circle cx="{x}" cy="{cy}" r="3.5" fill="#fff"/>')
        yy = cy + rows_y[i]
        out.append(f'<line x1="{x}" y1="{cy+5}" x2="{x}" y2="{yy-13}" stroke="#fff" stroke-width="1"/>')
        out.append(label(x, yy, f"{n.upper()} · {m} m", 11, "#fff", "middle", 800))
        out.append(label(x, yy+13, obj, 10, "#CFC9BC"))
    out.append('<defs><marker id="arr" markerWidth="10" markerHeight="10" refX="8" refY="5" orient="auto"><path d="M0 0 L10 5 L0 10z" fill="#E9C46A"/></marker></defs>')
    out.append(f'<path d="M{cx+30*k} {cy-34} L{fx+fw-8} {cy-34}" stroke="#E9C46A" stroke-width="2" marker-end="url(#arr)"/>')
    out.append(label(fx+fw-14, cy-42, "JUPITER · 78 m, past the goal, into the car park →", 11, "#E9C46A", "end", 700))
    out.append(label(fx, fy-14, "OUR FOOTBALL PITCH · 105 m long · scale 1 metre = 10 million km", 14, "#fff", "start", 800))
    # right strip: whole system 0..460 m
    sx, sy, L = fx+fw+70, 200, w-(fx+fw+70)-50; k2 = L/460
    out.append(f'<rect x="{sx-24}" y="{fy}" width="{L+48}" height="{fh}" rx="12" fill="#2A2E45" opacity=".9"/>')
    out.append(label(sx, fy+30, "THE WHOLE WALK · all eight planets", 14, "#E9C46A", "start", 800))
    out.append(label(sx, fy+50, "Neptune is 452 m away: out of the school gates.", 12, "#CFC9BC", "start"))
    out.append(f'<line x1="{sx}" y1="{sy}" x2="{sx+L}" y2="{sy}" stroke="#6B7090" stroke-width="2"/>')
    out.append(f'<rect x="{sx}" y="{sy-9}" width="{52.5*k2}" height="18" fill="#2E7D4F"/>' + label(sx, sy+46, "green bar = half the pitch (52 m)", 10.5, "#9BC1E6", "start"))
    pts = [("Sun", 0, 1), ("Earth", 15, -1), ("Jupiter", 78, -1), ("Saturn", 143, 1), ("Uranus", 287, -1), ("Neptune", 452, 1)]
    for n, m, side in pts:
        x = sx + m*k2
        out.append(f'<circle cx="{x}" cy="{sy}" r="{6 if n=="Sun" else 4}" fill="{"#FFB627" if n=="Sun" else "#fff"}"/>')
        anchor = "start" if n == "Sun" else ("end" if n == "Neptune" else "middle")
        yy = sy-18 if side < 0 else sy+24
        out.append(label(x, yy, f"{n.upper()} {m} m" if m else "SUN", 11, "#fff", anchor, 800))
    out.append(label(sx, fy+fh-20, "Proxima Centauri, the next star: 4,000 km away. Lisbon to Moscow.", 11, "#CFC9BC", "start"))
    out.append("</svg>")
    return "".join(out)

def pyramid(w=420, h=300):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">']
    tiers = [(1, 90, "#15808A"), (2, 190, "#4A54B5"), (3, 300, "#13203A")]
    y = 20
    for n, tw, col in tiers:
        x = (w-tw)/2
        out.append(f'<path d="M{x} {y+80} L{x+tw} {y+80} L{x+tw-(tw-(tiers[n-2][1] if n>1 else 0))/2} {y} L{x+(tw-(tiers[n-2][1] if n>1 else 0))/2} {y}z" fill="{col}" opacity=".92"/>')
        out.append(f'<text x="{w/2}" y="{y+52}" text-anchor="middle" font-family="Space Grotesk,Arial" font-size="30" font-weight="700" fill="#fff">{n}</text>')
        y += 86
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 7. light travel time
def light_time(w=720, h=560):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 60)]
    rows_ = [("THE SUN", "8 min 20 s", "You see the Sun as it was 8 minutes ago.", "#FFB627"),
             ("PROXIMA CENTAURI · nearest star", "4.2 years", "This light left when you were in Grade 1.", "#E9C46A"),
             ("ANDROMEDA GALAXY · farthest thing you can see", "2.5 million years", "Older than the human species.", "#9BC1E6"),
             ("FIRST GALAXIES · James Webb telescope", "13 billion years", "From when the universe was young.", "#C8A8FF")]
    out.append(label(20, 34, "LOOKING FAR AWAY IS LOOKING BACK IN TIME", 17, "#fff", "start", 800))
    out.append(label(20, 56, "How old is the light when it reaches your eye?", 13, "#CFC9BC", "start"))
    for i, (n, t, note, col) in enumerate(rows_):
        y = 120 + i*112
        out.append(f'<circle cx="54" cy="{y}" r="{12+i*4}" fill="{col}" opacity=".95"/>')
        out.append(f'<line x1="{80+i*4}" y1="{y}" x2="{w-70}" y2="{y}" stroke="{col}" stroke-width="2.5" stroke-dasharray="7 6"/>')
        out.append(f'<path d="M{w-70} {y-7} L{w-54} {y} L{w-70} {y+7}z" fill="{col}"/>')
        out.append(f'<circle cx="{w-36}" cy="{y}" r="9" fill="#5DA9F5"/>')
        out.append(label(96, y-16, n, 12.5, "#fff", "start", 800))
        out.append(label(96, y+28, t, 22, col, "start", 800))
        out.append(label(w-70, y+28, note, 12, "#CFC9BC", "end"))
    out.append(label(w-36, 92, "EARTH", 10, "#9BC1E6"))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 8. year-length pattern
def year_pattern(w=1180, h=330):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', f'<rect width="{w}" height="{h}" fill="#fff" rx="12"/>']
    gx, gy, gw, gh = 90, 36, 1060, 230
    out.append(f'<line x1="{gx}" y1="{gy+gh}" x2="{gx+gw}" y2="{gy+gh}" stroke="#13203A" stroke-width="1.5"/>')
    out.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy+gh}" stroke="#13203A" stroke-width="1.5"/>')
    maxy = 170
    for v in (0, 50, 100, 150):
        y = gy+gh - v/maxy*gh
        out.append(f'<line x1="{gx}" y1="{y}" x2="{gx+gw}" y2="{y}" stroke="#E2DDD2"/>' + label(gx-10, y+4, str(v), 11, "#46536E", "end"))
    bw = gw/8*0.6
    for i, (n, d, dia, yr, (lt, dk)) in enumerate(PLANETS):
        x = gx + gw/8*(i+0.5)
        bh = yr/maxy*gh
        out.append(f'<rect x="{x-bw/2}" y="{gy+gh-bh}" width="{bw}" height="{bh}" rx="4" fill="{dk}"/>')
        out.append(label(x, gy+gh-bh-8, f"{yr:g}", 12, "#13203A", "middle", 800))
        out.append(label(x, gy+gh+18, n, 12, "#13203A", "middle", 700))
        out.append(label(x, gy+gh+34, f"{d:g} Mkm from Sun", 10, "#46536E"))
    out.append(label(gx-70, gy-14, "Year length (Earth years)", 12, "#13203A", "start", 700))
    out.append(label(gx+gw, h-8, "Planets in order of distance from the Sun →", 12, "#13203A", "end", 700))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 9. Ganymede vs Mercury
def moon_vs_planet(w=900, h=440):
    k = 190/12.74
    items = [("Ganymede", 5.27, "Jupiter's largest MOON", ("#D9D2C5", "#7C7268")), ("Mercury", 4.88, "the smallest PLANET", ("#B9B2A8", "#6E675F")),
             ("Titan", 5.15, "Saturn's largest moon", ("#E6C27A", "#9A6E25")), ("the Moon", 3.47, "Earth's one moon", ("#D8D8D8", "#6A6A6A")), ("Earth", 12.74, "for scale", ("#5DA9F5", "#1E4F9B"))]
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%"><defs>']
    for n, _, _, (lt, dk) in items:
        out.append(f'<radialGradient id="m{n[0]}{len(n)}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{lt}"/><stop offset="1" stop-color="{dk}"/></radialGradient>')
    out.append(f'</defs><rect width="{w}" height="{h}" fill="#1F2233"/>' + stars(w, h, 60))
    x = 20
    for i, (n, dia, note, _) in enumerate(items):
        r = dia*k/2; x += r + 34
        cy = 210
        out.append(_body(n, x, cy, r))
        ly = cy + r + 22 + (16 if i % 2 else 0)
        out.append(label(x, ly, n.upper(), 14, "#fff", "middle", 800))
        out.append(label(x, ly+17, f"{dia*1000:,.0f} km", 13, "#E9C46A", "middle", 700))
        out.append(label(x, ly+33, note, 12, "#CFC9BC"))
        x += r + 34
    out.append(label(20, 34, "A MOON BIGGER THAN A PLANET · to scale", 17, "#fff", "start", 800))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 10. be the solar system (top view)
def be_the_solar_system(w=900, h=600):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("b"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 50)]
    cx, cy = 400, 290
    for i in range(6):
        a = i*math.pi/3
        out.append(f'<circle cx="{cx+52*math.cos(a):.1f}" cy="{cy+52*math.sin(a):.1f}" r="17" fill="#FFB627"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="80" fill="none" stroke="#FFB627" stroke-dasharray="4 4"/>')
    out.append('<defs><marker id="barr" markerWidth="8" markerHeight="8" refX="6" refY="4" orient="auto"><path d="M0 0 L8 4 L0 8z" fill="#E9C46A"/></marker></defs>')
    out.append(f'<path d="M{cx+90} {cy-26} A94 94 0 0 0 {cx+70} {cy-62}" stroke="#E9C46A" stroke-width="3" fill="none" marker-end="url(#barr)"/>')
    out.append(label(cx, cy+6, "SUN", 13, "#1F2233", "middle", 800, halo="#FFB627"))
    R = 225
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="#9BC1E6" stroke-width="2" stroke-dasharray="6 6"/>')
    ex, ey = cx+R, cy
    out.append(f'<circle cx="{ex}" cy="{ey}" r="22" fill="url(#bgEarth)"/>')
    out.append(f'<path d="M{ex+36} {ey+20} A42 42 0 0 1 {ex+10} {ey+40}" stroke="#9BC1E6" stroke-width="2.5" fill="none" marker-end="url(#barr)"/>')
    out.append(f'<circle cx="{ex}" cy="{ey}" r="48" fill="none" stroke="#D8D8D8" stroke-dasharray="3 3"/>')
    out.append(f'<circle cx="{ex+48*math.cos(-0.9):.1f}" cy="{ey+48*math.sin(-0.9):.1f}" r="8" fill="#D8D8D8"/>')
    out.append(label(ex, ey-58, "EARTH", 12, "#9BC1E6", "middle", 800))
    out.append(label(ex+48*math.cos(-0.9)+14, ey+48*math.sin(-0.9)-6, "MOON", 11, "#D8D8D8", "start", 800))
    out.append(f'<path d="M{cx+R*math.cos(-1.1):.1f} {cy+R*math.sin(-1.1):.1f} A{R} {R} 0 0 0 {cx+R*math.cos(-1.5):.1f} {cy+R*math.sin(-1.5):.1f}" stroke="#9BC1E6" stroke-width="3" fill="none" marker-end="url(#barr)"/>')
    out.append(label(20, 30, "BE THE SOLAR SYSTEM · top view of the model", 16, "#fff", "start", 800))
    out.append(label(20, 50, "Counterclockwise = the way the real Solar System turns, seen from above the North Pole.", 12, "#CFC9BC", "start"))
    ly = h-78
    out.append(f'<rect x="20" y="{ly-18}" width="{w-40}" height="84" rx="10" fill="#2A2E45" opacity=".92"/>')
    out.append(f'<circle cx="40" cy="{ly}" r="7" fill="#FFB627"/>' + label(56, ly+4, "SUN · six students, arms linked, turning slowly on the spot", 12.5, "#E9C46A", "start", 700))
    out.append(f'<circle cx="40" cy="{ly+24}" r="7" fill="#5DA9F5"/>' + label(56, ly+28, "EARTH · walks counterclockwise round the Sun (1 orbit = 1 year) and spins on the spot (1 spin = 1 day)", 12.5, "#9BC1E6", "start", 700))
    out.append(f'<circle cx="40" cy="{ly+48}" r="5" fill="#D8D8D8"/>' + label(56, ly+52, "MOON · keeps circling Earth as it travels. Freeze on the signal: one walk = one ____, one spin = one ____.", 12.5, "#D8D8D8", "start", 700))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 11. hero for the title
def hero_planet(w=640, h=720):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("h"), stars(w, h, 160)]
    out.append('<defs><clipPath id="hfront"><rect x="0" y="400" width="800" height="400"/></clipPath></defs>')
    out.append('<g transform="rotate(-18 400 400)">')
    out.append('<ellipse cx="400" cy="400" rx="300" ry="78" fill="none" stroke="#D8C38A" stroke-width="26" opacity=".5"/>')
    out.append('<ellipse cx="400" cy="400" rx="236" ry="60" fill="none" stroke="#8C7A4A" stroke-width="6" opacity=".6"/>')
    out.append('</g>')
    out.append(f'<circle cx="400" cy="400" r="170" fill="url(#hgSaturn)"/>')
    out.append('<g clip-path="url(#hfront)"><g transform="rotate(-18 400 400)">')
    out.append('<ellipse cx="400" cy="400" rx="300" ry="78" fill="none" stroke="#E8D7A6" stroke-width="26" opacity=".95"/>')
    out.append('<ellipse cx="400" cy="400" rx="236" ry="60" fill="none" stroke="#8C7A4A" stroke-width="6" opacity=".8"/>')
    out.append('</g></g>')
    out.append(f'<circle cx="120" cy="130" r="34" fill="url(#hgEarth)"/>')
    out.append(f'<circle cx="560" cy="110" r="14" fill="url(#hgMars)"/>')
    out.append(f'<circle cx="80" cy="620" r="46" fill="url(#hgJupiter)"/>')
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- 12. mnemonic chips
def mnemonic_chips():
    s = '<div class="center" style="margin:6px 0 10px">'
    for n, d, dia, yr, (lt, dk) in PLANETS:
        s += f'<span class="planet-chip"><span class="dot" style="background:radial-gradient(circle at 35% 32%,{lt},{dk})"></span><b style="font-size:20px">{n[0]}</b>{n[1:]}</span>'
    return s + "</div>"

# ---------------------------------------------------------------- vocabulary icons and chili
def chili_icon(color, size=84):
    return (f'<svg viewBox="8 6 52 56" width="{size}" height="{size}">'
            f'<path d="M24 16 C12 26, 10 44, 24 54 C34 61, 50 58, 56 48 C60 41, 54 34, 46 34 C36 34, 30 28, 28 18 Z" fill="{color}"/>'
            f'<path d="M26 22 C18 30, 18 42, 28 50" stroke="#fff" stroke-opacity=".35" stroke-width="3.5" fill="none" stroke-linecap="round"/>'
            f'<path d="M28 18 C30 10, 36 8, 42 10 C36 11, 32 14, 30 20 Z" fill="#3E8E41"/><rect x="26" y="15" width="6" height="5" rx="2" fill="#3E8E41"/></svg>')

def vocab_icon(key, size=78):
    bg = f'<circle cx="40" cy="40" r="38" fill="#0F1B36"/>'
    sun = '<circle cx="40" cy="40" r="9" fill="#FFB627"/>'
    d = {
        "solar": bg + '<circle cx="40" cy="40" r="18" fill="none" stroke="#3F4360" stroke-dasharray="2 3"/><circle cx="40" cy="40" r="30" fill="none" stroke="#3F4360" stroke-dasharray="2 3"/>' + sun + '<circle cx="58" cy="40" r="3.5" fill="#5DA9F5"/><circle cx="22" cy="18" r="5" fill="#E9C9A0"/>',
        "orbit": bg + '<circle cx="40" cy="40" r="7" fill="#FFB627"/><ellipse cx="40" cy="40" rx="30" ry="22" fill="none" stroke="#9BC1E6" stroke-width="2" stroke-dasharray="5 4"/><circle cx="70" cy="40" r="5" fill="#5DA9F5"/><path d="M62 20 L70 26 L60 29z" fill="#9BC1E6"/>',
        "planet": bg + '<circle cx="40" cy="40" r="24" fill="#E07A4F"/><path d="M18 34 Q40 26 62 36" stroke="#8F3A1C" stroke-width="4" fill="none" opacity=".6"/><path d="M19 48 Q40 56 61 46" stroke="#8F3A1C" stroke-width="3" fill="none" opacity=".6"/>',
        "moon": bg + '<circle cx="34" cy="42" r="16" fill="#5DA9F5"/><circle cx="34" cy="42" r="27" fill="none" stroke="#D8D8D8" stroke-dasharray="3 3"/><circle cx="58" cy="30" r="6" fill="#D8D8D8"/>',
        "belt": bg + '<circle cx="40" cy="40" r="8" fill="#FFB627"/>' + "".join(f'<circle cx="{40+26*math.cos(a):.1f}" cy="{40+26*math.sin(a):.1f}" r="{1.4+(i%3)*0.6:.1f}" fill="#C9B79C"/>' for i, a in enumerate([k*0.26 for k in range(24)])) + '<circle cx="40" cy="40" r="17" fill="none" stroke="#3F4360" stroke-dasharray="2 3"/><circle cx="40" cy="40" r="34" fill="none" stroke="#3F4360" stroke-dasharray="2 3"/>',
        "comet": bg + '<path d="M50 50 L8 22 L46 42z" fill="#9BC1E6" opacity=".55"/><path d="M50 50 L6 34 L44 46z" fill="#fff" opacity=".35"/><circle cx="52" cy="50" r="9" fill="#D8D8D8"/>',
        "scale": bg + '<circle cx="28" cy="38" r="18" fill="#FFB627"/><circle cx="60" cy="38" r="2" fill="#5DA9F5"/><rect x="12" y="62" width="56" height="6" rx="2" fill="#fff"/>' + "".join(f'<rect x="{14+i*8}" y="62" width="1.5" height="6" fill="#0F1B36"/>' for i in range(7)),
        "inner": bg + '<circle cx="14" cy="40" r="10" fill="#FFB627"/><circle cx="32" cy="40" r="3" fill="#B9B2A8"/><circle cx="42" cy="40" r="4.5" fill="#F1D9A6"/><circle cx="54" cy="40" r="4.8" fill="#5DA9F5"/><circle cx="66" cy="40" r="3.6" fill="#E07A4F"/>',
        "outer": bg + '<circle cx="28" cy="40" r="17" fill="#E9C9A0"/><path d="M12 36 Q28 30 44 38" stroke="#A66A3B" stroke-width="3" fill="none" opacity=".6"/><circle cx="60" cy="40" r="11" fill="#F0DDA8"/><ellipse cx="60" cy="40" rx="19" ry="5" fill="none" stroke="#D8C38A" stroke-width="2.5" transform="rotate(-15 60 40)"/>',
    }
    return f'<svg viewBox="0 0 80 80" width="{size}" height="{size}">{d[key]}</svg>'


# ---------------------------------------------------------------- predict pitch (click to guess, reveal the truth)
def peppercorn_predict(w=1500, h=400):
    out = [f'<svg class="predict" viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("q"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>']
    k = 7.0; fx, fy = 40, 50
    fw, fh, cx, cy = _pitch(out, fx, fy, k, 0.62, "q")
    out.append(label(fx, fy-14, "OUR PITCH · 105 m · 1 metre = 10 million km · CLICK where you think each planet sits", 14, "#fff", "start", 800))
    out.append(label(fx, fy+fh+24, "Where would Earth be? Where would Neptune be? Click to place your guesses (numbered in the order you click).", 12.5, "#CFC9BC", "start"))
    bx, bw = fx+fw+50, w-(fx+fw+50)-40
    out.append(f'<rect x="{bx}" y="{fy}" width="{bw}" height="{fh}" rx="12" fill="#132044" stroke="#3F4360" stroke-dasharray="4 4"/>')
    out.append(label(bx+bw/2, fy+34, "BEYOND THE PITCH", 15, "#B9B3A6", "middle", 800))
    out.append(label(bx+bw/2, fy+54, "the school, the road, the town", 12, "#B9B3A6", "middle"))
    out.append('<g class="marks"></g>')
    out.append('<g class="truth">')
    for i, (n, m) in enumerate([("Mercury", 5.8), ("Venus", 10.8), ("Earth", 15.0), ("Mars", 22.8)]):
        x = cx+m*k; yy = cy + [40, 70, 100, 40][i]
        out.append(f'<circle cx="{x}" cy="{cy}" r="5" fill="#5DA9F5" stroke="#fff" stroke-width="1.5"/>')
        out.append(f'<line x1="{x}" y1="{cy+6}" x2="{x}" y2="{yy-12}" stroke="#9BC1E6" stroke-width="1"/>')
        out.append(label(x, yy, f"{n.upper()} {m} m", 11, "#9BC1E6", "middle", 800))
    out.append(f'<path d="M{cx+30*k} {cy-34} L{fx+fw-6} {cy-34}" stroke="#E9C46A" stroke-width="2.5"/><path d="M{fx+fw-14} {cy-41} L{fx+fw-2} {cy-34} L{fx+fw-14} {cy-27}z" fill="#E9C46A"/>')
    out.append(label(fx+fw-14, cy-42, "JUPITER 78 m · past the goal →", 11.5, "#E9C46A", "end", 800))
    ty = fy+fh/2
    for i, t in enumerate(["SATURN 143 m", "URANUS 287 m", "NEPTUNE 452 m"]):
        out.append(label(bx+bw/2, ty-10+i*26, t, 15, "#E9C46A", "middle", 800))
    out.append(label(bx+bw/2, ty+78, "four pitches away, out of the school gates", 12.5, "#fff", "middle"))
    out.append(label(bx+bw/2, ty+98, "Most guesses land on the pitch. Space is mostly empty.", 12.5, "#CFC9BC", "middle"))
    out.append("</g></svg>")
    return "".join(out)

def bepi_route(w=880, h=580):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("bc"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 90)]
    cx, cy = 290, 300
    out.append(f'{sun(cx, cy, 34)}' + label(cx, cy+54, "SUN", 12, "#E9C46A", "middle", 800))
    # orbits of Mercury, Venus, Earth
    for r, n, col in [(80, "Mercury", "#B9B2A8"), (150, "Venus", "#F1D9A6"), (220, "Earth", "#5DA9F5")]:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3F4360" stroke-dasharray="3 4"/>')
    out.append(planet_circle("Earth", cx+220, cy, 9, "bc") + label(cx+220, cy+26, "EARTH", 11, "#9BC1E6", "middle", 800) + label(cx+220, cy+40, "launch Oct 2018", 10, "#9BC1E6", "middle"))
    out.append(planet_circle("Venus", cx-150*0.5, cy-150*0.866, 8, "bc") + label(cx-150*0.5, cy-150*0.866-14, "VENUS · 2 flybys", 11, "#F1D9A6", "middle", 800))
    out.append(planet_circle("Mercury", cx-80, cy+10, 5, "bc") + label(cx-80, cy+32, "MERCURY · 6 flybys, then orbit", 11, "#fff", "middle", 800))
    # spiralling path: decreasing-radius loops
    pts = []
    import math as _m
    turns = 9; steps = 900
    for i in range(steps+1):
        t = i/steps; a = t*turns*2*_m.pi; r = 220 - 140*t + 18*_m.sin(a*1.5)
        pts.append(f"{cx+r*_m.cos(a):.1f},{cy+r*_m.sin(a):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#7FD6D0" stroke-width="2" opacity=".85"/>')
    out.append(f'<circle cx="{cx-80}" cy="{cy+10}" r="12" fill="none" stroke="#7FD6D0" stroke-width="2"/>')
    # fact panel
    px = 560
    out.append(label(px, 44, "THIS MONTH IN SPACE", 13, "#7FD6D0", "start", 800))
    out.append(label(px, 78, "Two spacecraft are now", 24, "#fff", "start", 800))
    out.append(label(px, 108, "orbiting Mercury.", 24, "#fff", "start", 800))
    rows_ = [("8 years", "the journey took, launched Oct 2018"), ("9.9 billion km", "flown to reach a planet 77 million km away"), ("9 flybys", "1 Earth · 2 Venus · 6 Mercury, each one braking"),
             ("21 Nov 2026", "BepiColombo captured into orbit"), ("10 Dec 2026", "it split into two: ESA's MPO and Japan's Mio"), ("2nd ever", "only MESSENGER (2011) had orbited Mercury before")]
    for i, (big_, small_) in enumerate(rows_):
        y = 160 + i*66
        out.append(label(px, y, big_, 24, "#E9C46A", "start", 800))
        out.append(label(px, y+20, small_, 12.5, "#CFC9BC", "start"))
    out.append(label(20, h-16, "Path is a sketch, not to scale. Real route: nine loops round the Sun,", 11.5, "#B9B3A6", "start"))
    out.append(label(20, h-3, "braking against the Sun's pull the whole way.", 11.5, "#B9B3A6", "start"))
    out.append("</svg>")
    return "".join(out)

# ---------------------------------------------------------------- animated hero for the title slide
def hero_orbits(w=640, h=720):
    cx, cy = 318, 360
    radii = [54, 82, 110, 140, 192, 226, 257, 285]
    sizes = [5, 8, 8.5, 6.5, 22, 18, 12, 12]
    T = [3.5, 5.6, 7.1, 9.8, 24, 38, 65, 91]
    out = [f'<svg class="orbits" data-cx="{cx}" data-cy="{cy}" viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("t"), stars(w, h, 170)]
    for r in radii:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3F4360" stroke-width="1" stroke-dasharray="3 4"/>')
    for _ in range(320):
        a = random.uniform(0, 2*math.pi); r = random.uniform(158, 178)
        out.append(f'<circle cx="{cx+r*math.cos(a):.1f}" cy="{cy+r*math.sin(a):.1f}" r="{random.uniform(.6,1.5):.1f}" fill="#C9B79C" opacity=".8"/>')
    out.append(f'{sun(cx, cy, 34)}')
    for i, (n, d, dia, yr, _) in enumerate(PLANETS):
        a0 = (i*0.9) % (2*math.pi); r, s = radii[i], sizes[i]
        out.append(f'<g data-r="{r}" data-t="{T[i]}" data-a="{a0:.3f}" transform="translate({cx+r*math.cos(a0):.1f},{cy+r*math.sin(a0):.1f})">{planet_circle(n, 0, 0, s, "t", ring=(n == "Saturn"))}</g>')
    out.append("</svg>")
    return "".join(out)

# ================================================================ LESSON 2 DIAGRAMS
def two_families(w=1160, h=560):
    """Inner and outer planets on either side of the asteroid 'river'."""
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("f"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 90)]
    out.append(f'<rect x="0" y="0" width="330" height="{h}" fill="#1A2A4D" opacity=".55"/><rect x="430" y="0" width="{w-430}" height="{h}" fill="#101C3A" opacity=".55"/>')
    for _ in range(380):
        out.append(f'<circle cx="{random.uniform(335,425):.0f}" cy="{random.uniform(10,h-10):.0f}" r="{random.uniform(.6,1.8):.1f}" fill="#C9B79C" opacity=".85"/>')
    out.append(label(380, 36, "THE ASTEROID BELT", 12, "#C9B79C", "middle", 800) + label(380, 52, "the river between the families", 10.5, "#C9B79C"))
    k = 1.25
    inner = [("Mercury", 4.9), ("Venus", 12.1), ("Earth", 12.8), ("Mars", 6.8)]
    for i, (n, dia) in enumerate(inner):
        cx, cy = 90 + (i % 2)*150, 170 + (i//2)*170; r = max(10, dia*k)
        out.append(planet_circle(n, cx, cy, r, "f") + label(cx, cy+r+20, n.upper(), 12, "#fff", "middle", 800) + label(cx, cy+r+34, f"{dia:g} thousand km", 10.5, "#CFC9BC"))
    outer = [("Jupiter", 139.8, 545, 300, 1.0), ("Saturn", 116.5, 835, 300, 1.0), ("Uranus", 50.7, 1050, 170, 1.0), ("Neptune", 49.2, 1050, 420, 1.0)]
    for n, dia, cx, cy, _ in outer:
        r = dia*0.78
        out.append(planet_circle(n, cx, cy, r, "f", ring=(n == "Saturn")))
        ly = cy + r + 18
        out.append(label(cx, ly, n.upper(), 12, "#fff", "middle", 800) + label(cx, ly+14, f"{dia:g} thousand km", 10.5, "#CFC9BC"))
    out.append(label(165, 36, "INNER · TERRESTRIAL", 15, "#9BC1E6", "middle", 800) + label(165, 54, "small · rocky · a surface you could stand on", 11.5, "#CFC9BC"))
    out.append(label(790, 36, "OUTER · GIANTS", 15, "#E9C46A", "middle", 800) + label(790, 54, "huge · mainly gas or ice · rings · no surface to land on", 11.5, "#CFC9BC"))
    out.append(label(685, 500, "GAS GIANTS · mostly hydrogen and helium", 11.5, "#E9C46A", "middle", 700) + label(1140, 530, "ICE GIANTS · frozen water, ammonia, methane", 11.5, "#9BC1E6", "end", 700))
    out.append(label(20, h-16, "Planet sizes to scale with each other. Positions are not to scale.", 11, "#B9B3A6", "start"))
    out.append("</svg>")
    return "".join(out)

def gas_giant_cutaway(w=1000, h=600):
    cx, cy, R = 400, 300, 225
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("g"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 60)]
    out.append(f'<defs><clipPath id="gcut"><rect x="{cx}" y="0" width="600" height="600"/></clipPath><clipPath id="gleft"><circle cx="{cx}" cy="{cy}" r="{R}"/></clipPath><clipPath id="gleft2"><rect x="0" y="0" width="{cx}" height="600"/></clipPath></defs>')
    out.append(_body("Jupiter", cx, cy, R, flip=True))
    layers = [(R, "#E9C9A0", "cloud tops: ammonia ice crystals"), (R*0.82, "#C98A5A", "hydrogen gas, thicker and hotter with depth"), (R*0.58, "#8C5A3A", "liquid metallic hydrogen"), (R*0.25, "#5A4030", "dense core, perhaps 10 to 20 Earth masses")]
    for r, col, txt in layers:
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}" clip-path="url(#gcut)"/>')
    out.append(f'<line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="#fff" stroke-width="2" stroke-dasharray="6 5"/>')
    for i, (r, col, txt) in enumerate(layers):
        y = cy - 150 + i*85
        xa = cx + (r - 12 if i < 3 else 20)
        out.append(f'<line x1="{xa}" y1="{cy - (r-12) if False else y}" x2="{cx+R+40}" y2="{y}" stroke="#E9C46A" stroke-width="1.2"/>')
        out.append(f'<circle cx="{xa}" cy="{y}" r="3" fill="#E9C46A"/>')
        out.append(label(cx+R+48, y+4, txt, 12.5, "#E9C46A", "start", 700))
    out.append(label(20, 32, "JUPITER, CUT OPEN · why there is nowhere to land", 16, "#fff", "start", 800))
    out.append(label(20, 52, "A probe does not land. It sinks into thicker and thicker gas until the pressure crushes it.", 12, "#CFC9BC", "start"))
    out.append(callout(cx-63, cy+R+34, cx-63, cy+92, "the Great Red Spot: a storm wider than Earth", 11.5, "#F0A070"))
    out.append(label(w-20, h-12, "Layers simplified. The centre is about 70,000 km below the cloud tops.", 11, "#B9B3A6", "end"))
    out.append("</svg>")
    return "".join(out)

def rings_zoom(w=1100, h=520, pre="r"):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs(pre), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 70)]
    cx, cy = 300, 270
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="250" ry="70" fill="none" stroke="#D8C38A" stroke-width="40" opacity=".55" transform="rotate(-14 {cx} {cy})"/>')
    out.append(f'<ellipse cx="{cx}" cy="{cy}" rx="200" ry="56" fill="none" stroke="#8C7A4A" stroke-width="5" opacity=".7" transform="rotate(-14 {cx} {cy})"/>')
    out.append(f'<circle cx="{cx}" cy="{cy}" r="120" fill="url(#{pre}gSaturn)"/>')
    out.append(f'<g clip-path="url(#{pre}front)" transform="rotate(-14 {cx} {cy})"><ellipse cx="{cx}" cy="{cy}" rx="250" ry="70" fill="none" stroke="#E8D7A6" stroke-width="40" opacity=".95"/></g>')
    out.append(f'<defs><clipPath id="{pre}front"><rect x="0" y="{cy}" width="700" height="400" transform="rotate(14 {cx} {cy})"/></clipPath></defs>')
    out.append(f'<circle cx="{cx+215}" cy="{cy-58}" r="26" fill="none" stroke="#7FD6D0" stroke-width="3"/>')
    out.append(f'<line x1="{cx+238}" y1="{cy-70}" x2="700" y2="150" stroke="#7FD6D0" stroke-width="2"/><line x1="{cx+238}" y1="{cy-46}" x2="700" y2="420" stroke="#7FD6D0" stroke-width="2"/>')
    out.append(f'<rect x="700" y="150" width="370" height="270" rx="16" fill="#101C3A" stroke="#7FD6D0" stroke-width="3"/>')
    random.seed(11)
    for _ in range(230):
        rr = random.choice([1, 1.5, 2, 2.5, 3, 5, 8, 13])
        out.append(f'<circle cx="{random.uniform(715,1055):.0f}" cy="{random.uniform(165,405):.0f}" r="{rr}" fill="{random.choice(["#EDEAE2","#D8D2C4","#BFB6A3","#9C9282"])}"/>')
    random.seed(7)
    out.append(label(885, 440, "ZOOM IN: billions of separate chunks of ice and rock", 12.5, "#7FD6D0", "middle", 800))
    out.append(label(885, 458, "from dust specks to pieces the size of a house, each on its own orbit", 11, "#CFC9BC"))
    out.append(label(20, 36, "SATURN'S RINGS · solid hoops? Look closer.", 16, "#fff", "start", 800))
    out.append(label(20, 56, "Rings stretch 280,000 km edge to edge, yet are mostly only about 10 m thick.", 11.5, "#CFC9BC", "start"))
    out.append(label(20, h-16, "All four outer planets have rings. Saturn's are the brightest because they are mostly clean water ice.", 11, "#B9B3A6", "start"))
    out.append("</svg>")
    return "".join(out)

def great_red_spot(w=900, h=460):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("s2"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 50)]
    k = 17.5  # px per thousand km
    rx, ry = 14*k/2, 11*k/2
    out.append(f'<ellipse cx="300" cy="230" rx="{rx}" ry="{ry}" fill="#C85A3A"/><ellipse cx="300" cy="230" rx="{rx*0.72}" ry="{ry*0.72}" fill="#E07A4F" opacity=".9"/><ellipse cx="300" cy="230" rx="{rx*0.4}" ry="{ry*0.4}" fill="#F0A070" opacity=".8"/>')
    out.append(f'<path d="M{300-rx-40} {230-ry-14} Q300 {230-ry-40} {300+rx+40} {230-ry-14}" stroke="#fff" stroke-width="2" fill="none" opacity=".4"/><path d="M{300-rx-40} {230+ry+14} Q300 {230+ry+40} {300+rx+40} {230+ry+14}" stroke="#fff" stroke-width="2" fill="none" opacity=".4"/>')
    out.append(label(300, 400, "THE GREAT RED SPOT · about 14,000 km wide", 13, "#FFB37A", "middle", 800) + label(300, 418, "a storm raging for at least 190 years · winds 430 km/h", 11, "#CFC9BC"))
    out.append(_body("Earth", 700, 230, 12.742*k/2))
    out.append(label(700, 400, "EARTH · 12,742 km wide", 13, "#9BC1E6", "middle", 800) + label(700, 418, "drawn to the same scale", 11, "#CFC9BC"))
    out.append(label(20, 36, "A STORM BIGGER THAN A PLANET", 16, "#fff", "start", 800))
    out.append("</svg>")
    return "".join(out)

def bowl_model(w=1180, h=420, reveal=False):
    items = [("Pinhead", 1.5, "Mercury"), ("Mustard seed", 2, "Mars"), ("Peppercorn", 4, "Venus"), ("Peppercorn", 4, "Earth"), ("Golf ball", 43, "Jupiter"), ("Ping-pong ball", 40, "Saturn"), ("Large marble", 16, "Uranus"), ("Marble", 15, "Neptune")]
    pf = "bw2" if reveal else "bw"
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs(pf), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 40)]
    out.append(f'<path d="M30 150 Q590 540 1150 150" fill="#1E2F57" stroke="#3F4360" stroke-width="3"/>')
    x = 20; k = 3.8
    for i, (obj, mm, pl) in enumerate(items):
        r = max(4, mm*k/2); x += r + 28
        cy = 200 + (i % 2)*70 if r < 40 else 260
        col = "#D8D2C4" if not reveal else None
        if reveal: out.append(planet_circle(pl, x, cy, r, pf, ring=(pl == "Saturn")))
        else: out.append(f'<circle cx="{x}" cy="{cy}" r="{r}" fill="#D8D2C4" stroke="#8C8577"/>')
        out.append(label(x, cy+r+18, obj.upper(), 10.5, "#fff", "middle", 800) + label(x, cy+r+32, f"{mm:g} mm", 10.5, "#CFC9BC"))
        if reveal: out.append(label(x, cy+r+48, pl.upper(), 12, "#E9C46A", "middle", 800))
        x += r + 28
    out.append(label(20, 36, "PLANETS IN A BOWL · Earth is a 4 mm peppercorn", 16, "#fff", "start", 800))
    out.append(label(20, 56, "Divide each diameter by Earth's 12.8 thousand km, then multiply by 4 mm.", 11.5, "#CFC9BC", "start"))
    out.append("</svg>")
    return "".join(out)

def diameter_bars(w=1100, h=600, filled=False, pluto=False):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', f'<rect width="{w}" height="{h}" fill="#fff" rx="12"/>']
    gx, gy, gw, gh = 96, 40, 964, 480
    for v in range(0, 141, 20):
        y = gy+gh - v/140*gh
        out.append(f'<line x1="{gx}" y1="{y}" x2="{gx+gw}" y2="{y}" stroke="#E2DDD2"/>' + label(gx-10, y+4, str(v), 11, "#46536E", "end"))
    out.append(f'<line x1="{gx}" y1="{gy}" x2="{gx}" y2="{gy+gh}" stroke="#13203A" stroke-width="1.5"/><line x1="{gx}" y1="{gy+gh}" x2="{gx+gw}" y2="{gy+gh}" stroke="#13203A" stroke-width="1.5"/>')
    names = [p[0] for p in PLANETS] + (["Pluto"] if pluto else [])
    vals = [p[2] for p in PLANETS] + ([2.4] if pluto else [])
    cols_ = [p[4][1] for p in PLANETS] + (["#8C8577"] if pluto else [])
    n = len(names); bw = gw/n*0.6
    for i in range(n):
        x = gx + gw/n*(i+0.5)
        out.append(label(x, gy+gh+18, names[i], 12, "#13203A", "middle", 700, halo="#fff"))
        if filled:
            bh = vals[i]/140*gh
            dash = ' stroke="#46536E" stroke-dasharray="4 3" fill="none" stroke-width="2"' if names[i] == "Pluto" else f' fill="{cols_[i]}"'
            out.append(f'<rect x="{x-bw/2}" y="{gy+gh-bh}" width="{bw}" height="{bh}" rx="3"{dash}/>')
            out.append(label(x, gy+gh-bh-6, f"{vals[i]:g}", 11.5, "#13203A", "middle", 800, halo="#fff"))
    out.append(label(gx-60, gy-14, "Diameter (thousand km)", 12, "#13203A", "start", 700, halo="#fff"))
    out.append(label(gx+gw, h-6, "Planet diameters · bar chart", 12, "#13203A", "end", 700, halo="#fff"))
    out.append("</svg>")
    return "".join(out)

def saturn_float(w=900, h=420):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("fl"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 40)]
    out.append(f'<path d="M60 200 L60 360 Q60 390 90 390 L810 390 Q840 390 840 360 L840 200" fill="#1E3A6E" stroke="#5DA9F5" stroke-width="3"/>')
    out.append(f'<rect x="60" y="200" width="780" height="190" fill="#2B6FD6" opacity=".35"/>')
    out.append(label(820, 192, "WATER · density 1.0 g/cm³", 12, "#9BC1E6", "middle", 800))
    cx, cy = 300, 215
    out.append(_body("Saturn", cx, cy, 70, ring=True, rotate_ring=-10))
    out.append(label(cx, 120, "SATURN · 0.69 g/cm³ · FLOATS", 15, "#E9C46A", "middle", 800) + label(cx, 140, "mostly hydrogen and helium, the two lightest gases", 11, "#CFC9BC"))
    out.append(_body("Earth", 680, 340, 34))
    out.append(label(680, 120, "EARTH · 5.5 g/cm³ · SINKS", 15, "#9BC1E6", "middle", 800) + label(680, 140, "rock and iron, eight times denser than Saturn", 11, "#CFC9BC"))
    out.append(f'<path d="M680 170 L680 290" stroke="#9BC1E6" stroke-width="2" stroke-dasharray="5 4"/><path d="M672 284 L680 298 L688 284z" fill="#9BC1E6"/>')
    out.append(label(20, 36, "IF YOU HAD A BATHTUB BIG ENOUGH", 16, "#fff", "start", 800))
    out.append(label(20, h-14, "Density = mass ÷ volume. Less dense than water floats; more dense sinks. Sizes not to scale.", 11, "#B9B3A6", "start"))
    out.append("</svg>")
    return "".join(out)

def planet_test_flow(w=1240, h=360):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', f'<rect width="{w}" height="{h}" fill="#1F2233" rx="12"/>', stars(w, h, 40)]
    boxes = [("TEST 1", "Does it orbit the Sun?", "#2B6FD6"), ("TEST 2", "Has its own gravity made it round?", "#15808A"), ("TEST 3", "Has it cleared its path of other objects?", "#4A54B5")]
    for i, (t, q, col) in enumerate(boxes):
        x = 40 + i*360
        out.append(f'<rect x="{x}" y="90" width="300" height="110" rx="14" fill="{col}"/>')
        out.append(label(x+150, 125, t, 13, "#fff", "middle", 800) + label(x+150, 155, q, 15, "#fff", "middle", 700))
        out.append(f'<path d="M{x+150} 200 L{x+150} 250" stroke="#D7263D" stroke-width="3"/>' + label(x+150, 272, "NO → not a planet", 12, "#FF8A95", "middle", 800))
        out.append(f'<path d="M{x+300} 145 L{x+352} 145" stroke="#2E9E5B" stroke-width="3"/><path d="M{x+344} 138 L{x+356} 145 L{x+344} 152z" fill="#2E9E5B"/>' + label(x+326, 132, "YES", 11, "#7FE3A0", "middle", 800))
    out.append(f'<rect x="{40+3*360-4}" y="110" width="120" height="70" rx="12" fill="#2E9E5B"/>' + label(40+3*360+56, 152, "PLANET", 15, "#fff", "middle", 800))
    out.append(label(20, 40, "THE PLANET TEST · 2006 · a planet must pass ALL three", 16, "#fff", "start", 800))
    out.append(label(620, 330, "Fails test 3: Pluto (shares the Kuiper Belt) · Ceres (shares the asteroid belt). Fails test 1: the Moon (it orbits Earth).", 12.5, "#CFC9BC", "middle"))
    out.append("</svg>")
    return "".join(out)

def pluto_scale(w=1060, h=440):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("pl"), '<defs><radialGradient id="plgPluto" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="#E8DCCB"/><stop offset="1" stop-color="#8A6E58"/></radialGradient><radialGradient id="plgMoon" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="#E6E6E6"/><stop offset="1" stop-color="#6A6A6A"/></radialGradient></defs>', f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 70)]
    k = 15
    items = [("Pluto", 2.377, "plgPluto", "dwarf planet · 248-year orbit"), ("the Moon", 3.474, "plgMoon", "Earth's moon"), ("Mercury", 4.88, "plgMercury", "smallest planet"), ("Earth", 12.742, "plgEarth", "for scale")]
    x = 60
    for i, (n, d, g, note) in enumerate(items):
        r = d*k/2; x += r + 80
        out.append(_body(n, x, 210, r))
        ly = 210 + r + 22 + (0 if i % 2 == 0 else 34)
        out.append(label(x, ly, n.upper(), 13, "#fff", "middle", 800) + label(x, ly+16, f"{d*1000:,.0f} km", 11.5, "#E9C46A", "middle", 700) + label(x, ly+30, note, 10.5, "#CFC9BC"))
        x += r + 80
    out.append(label(20, 36, "PLUTO IS SMALLER THAN OUR MOON · to scale", 16, "#fff", "start", 800))
    out.append(label(20, 56, "The pale heart is Tombaugh Regio, a plain of nitrogen ice photographed by New Horizons in 2015.", 11.5, "#CFC9BC", "start"))
    out.append("</svg>")
    return "".join(out)

def europa_cutaway(w=960, h=460):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 60)]
    cx, cy, R = 330, 250, 190
    out.append('<defs><clipPath id="eleft"><rect x="140" y="60" width="190" height="380"/></clipPath><clipPath id="ecut"><rect x="330" y="0" width="400" height="500"/></clipPath><radialGradient id="egEu" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="#F2EEE4"/><stop offset="1" stop-color="#9C8E7A"/></radialGradient></defs>')
    out.append(_body("Europa", cx, cy, R))
    for _ in range(0):
        a = random.uniform(0, 6.3); l = random.uniform(60, 160)
        x1, y1 = cx + random.uniform(-120, 0), cy + random.uniform(-150, 150)
        out.append(f'<line x1="{x1:.0f}" y1="{y1:.0f}" x2="{x1+l*math.cos(a):.0f}" y2="{y1+l*math.sin(a):.0f}" stroke="#A86A4A" stroke-width="1.5" opacity=".7" clip-path="url(#eleft)"/>')

    out.append(f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="#CFE6F5" clip-path="url(#ecut)"/><circle cx="{cx}" cy="{cy}" r="{R*0.88}" fill="#1F6FB5" clip-path="url(#ecut)"/><circle cx="{cx}" cy="{cy}" r="{R*0.45}" fill="#6E5A48" clip-path="url(#ecut)"/>')
    out.append(f'<line x1="{cx}" y1="{cy-R}" x2="{cx}" y2="{cy+R}" stroke="#fff" stroke-width="2" stroke-dasharray="6 5"/>')
    out.append(callout(700, 150, cx+R*0.94, cy-40, "ice shell · 15 to 25 km thick", 12, "#CFE6F5"))
    out.append(callout(700, 250, cx+R*0.66, cy+20, "salty ocean · maybe twice Earth's water", 12, "#9BC1E6"))
    out.append(callout(700, 350, cx+R*0.3, cy+60, "rocky core · rock and iron", 12, "#D9B48F"))
    out.append(f'<path d="M80 60 Q330 20 620 40" stroke="#7FD6D0" stroke-width="2" fill="none" stroke-dasharray="6 5"/><rect x="600" y="30" width="26" height="12" fill="#CFC9BC"/><rect x="580" y="33" width="20" height="6" fill="#2B6FD6"/><rect x="626" y="33" width="20" height="6" fill="#2B6FD6"/>')
    out.append(label(660, 38, "EUROPA CLIPPER", 11.5, "#7FD6D0", "start", 800) + label(660, 53, "49 flybys · no landing · scans the ice from above", 11, "#7FD6D0", "start"))
    out.append(label(20, h-16, "EUROPA · Jupiter's moon · slightly smaller than our Moon · the real board's choice", 13, "#fff", "start", 800))
    out.append("</svg>")
    return "".join(out)

def hat_icon(color, size=56):
    return (f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><ellipse cx="32" cy="46" rx="28" ry="8" fill="{color}" opacity=".85"/>'
            f'<path d="M16 46 C16 22, 20 14, 32 14 C44 14, 48 22, 48 46 Z" fill="{color}"/><path d="M16 40 L48 40" stroke="#1F2233" stroke-opacity=".25" stroke-width="3"/></svg>')

def mission_icon(name, size=64):
    g = {"Venus": ("#F1D9A6", "#B98A3B"), "Mars": ("#E07A4F", "#8F3A1C"), "Europa": ("#F2EEE4", "#9C8E7A"), "Neptune": ("#6C8CF5", "#223E9E")}[name]
    return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}"><defs><radialGradient id="mi{name}" cx="35%" cy="32%" r="75%"><stop offset="0" stop-color="{g[0]}"/><stop offset="1" stop-color="{g[1]}"/></radialGradient></defs><circle cx="32" cy="32" r="26" fill="url(#mi{name})"/></svg>'

def clipper_route(w=880, h=560):
    out = [f'<svg viewBox="0 0 {w} {h}" width="100%" height="100%">', grad_defs("cr"), f'<rect width="{w}" height="{h}" fill="#1F2233"/>', stars(w, h, 90)]
    cx, cy = 300, 300
    out.append(f'{sun(cx, cy, 28)}' + label(cx, cy+46, "SUN", 11, "#E9C46A", "middle", 800))
    for r in (70, 95, 250):
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#3F4360" stroke-dasharray="3 4"/>')
    out.append(planet_circle("Earth", cx+95, cy, 8, "cr") + label(cx+95, cy+26, "EARTH", 11, "#9BC1E6", "middle", 800))
    out.append(planet_circle("Mars", cx-70*0.7, cy+70*0.7, 5, "cr") + label(cx-70*0.7, cy+70*0.7+20, "MARS", 10, "#E07A4F", "middle", 800))
    out.append(planet_circle("Jupiter", cx-250*0.6, cy-250*0.8, 22, "cr") + label(cx-250*0.6, cy-250*0.8+40, "JUPITER · arrive 2030", 11, "#E9C46A", "middle", 800))
    pts = []
    for i in range(0, 361, 3):
        a = math.radians(i); r = 95 + 60*(i/360) + 30*math.sin(a*2)
        pts.append(f"{cx+r*math.cos(a):.1f},{cy+r*math.sin(a):.1f}")
    pts2 = []
    for i in range(0, 150, 3):
        t = i/150; a = math.radians(i*1.4); r = 155 + t*(250-155)
        pts2.append(f"{cx+r*math.cos(a):.1f},{cy-r*math.sin(a):.1f}")
    out.append(f'<polyline points="{" ".join(pts)}" fill="none" stroke="#7FD6D0" stroke-width="2.5" opacity=".9"/>')
    out.append(f'<polyline points="{" ".join(pts2)}" fill="none" stroke="#7FD6D0" stroke-width="2.5" opacity=".9" stroke-dasharray="8 5"/>')
    out.append(f'<circle cx="{cx+95}" cy="{cy}" r="16" fill="none" stroke="#7FD6D0" stroke-width="2"/>')
    px = 560
    out.append(label(px, 44, "THIS MONTH IN SPACE", 13, "#7FD6D0", "start", 800))
    out.append(label(px, 78, "Europa Clipper came home", 24, "#fff", "start", 800) + label(px, 108, "to steal some speed.", 24, "#fff", "start", 800))
    rows_ = [("14 Oct 2024", "launched toward Jupiter"), ("Mar 2025", "flew past Mars for a gravity assist"), ("3 Dec 2026", "swung back past Earth for a speed boost"), ("Apr 2030", "arrives at Jupiter"), ("49 flybys", "of Europa, scanning for the hidden ocean"), ("$5 billion", "why the real board argued like yours")]
    for i, (b, sm) in enumerate(rows_):
        y = 160 + i*66
        out.append(label(px, y, b, 24, "#E9C46A", "start", 800) + label(px, y+20, sm, 12.5, "#CFC9BC", "start"))
    out.append(label(20, h-16, "Path is a sketch. Flying past a planet lets a spacecraft borrow some of its speed for free.", 11.5, "#B9B3A6", "start"))
    out.append("</svg>")
    return "".join(out)


def six_hats_icon(size=78):
    cols_ = ["#F2F2F2", "#D7263D", "#13203A", "#F2C94C", "#2E9E5B", "#2B6FD6"]
    out = [f'<svg viewBox="0 0 80 80" width="{size}" height="{size}"><circle cx="40" cy="40" r="38" fill="#0F1B36"/>']
    for i, c in enumerate(cols_):
        x = 15 + (i % 3)*25; y = 24 + (i//3)*32
        out.append(f'<g transform="translate({x} {y})"><ellipse cx="0" cy="8" rx="13" ry="4" fill="{c}"/><path d="M-8 8 C-8 -8, -5 -13, 0 -13 C5 -13, 8 -8, 8 8 Z" fill="{c}" stroke="#0F1B36" stroke-width="0.8"/></g>')
    out.append("</svg>")
    return "".join(out)
