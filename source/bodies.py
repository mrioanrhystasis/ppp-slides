"""Realistic-looking planets, moons and the Sun as self-contained SVG groups.
body(name, cx, cy, r) returns a <g> with its own <defs>; ids are unique per call.
Lighting: from the upper left, with a soft terminator on the lower right.
"""
import math, random

_BID = [0]

PALETTE = {
    # name: (base light, base mid, base dark)
    "Sun":      ("#FFF8D6", "#FFCB3D", "#E8701B"),
    "Mercury":  ("#C9C2B8", "#8E877E", "#4A453F"),
    "Venus":    ("#F6E6BE", "#DDB86A", "#9C7230"),
    "Earth":    ("#8CC9FF", "#2F7BD6", "#153E82"),
    "Mars":     ("#E8946A", "#C25A33", "#6E2A14"),
    "Jupiter":  ("#F0DCC0", "#C99A6B", "#8A5A36"),
    "Saturn":   ("#F4E3B6", "#D8BC7C", "#9A7A44"),
    "Uranus":   ("#D6F3F5", "#9ADDE3", "#4FA7B3"),
    "Neptune":  ("#8FB0FF", "#3F63D9", "#1B2F8A"),
    "Moon":     ("#E4E4E0", "#A9A8A3", "#5C5B57"),
    "the Moon": ("#E4E4E0", "#A9A8A3", "#5C5B57"),
    "Ganymede": ("#DCD3C4", "#9A8D7B", "#564C40"),
    "Titan":    ("#F2CE86", "#D39A3E", "#8A5C18"),
    "Pluto":    ("#F0DFC8", "#C9A77F", "#6E4A2E"),
    "Eris":     ("#F4F2EC", "#C8C5BC", "#75726A"),
    "Europa":   ("#F3EBDD", "#D7C9B0", "#8E7A5E"),
    "Ceres":    ("#C4BFB6", "#8B867D", "#4C4842"),
}

def _id():
    _BID[0] += 1
    return f"b{_BID[0]}"

def _craters(cx, cy, r, n, seed, dark="#000", light="#fff", scale=1.0):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        a = rnd.uniform(0, 2*math.pi); d = rnd.uniform(0, 0.88) * r
        x, y = cx + d*math.cos(a), cy + d*math.sin(a)
        cr = rnd.uniform(0.04, 0.16) * r * scale
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{cr:.1f}" fill="{dark}" opacity=".22"/>')
        out.append(f'<circle cx="{x-cr*0.18:.1f}" cy="{y-cr*0.18:.1f}" r="{cr*0.72:.1f}" fill="{light}" opacity=".10"/>')
        out.append(f'<circle cx="{x+cr*0.25:.1f}" cy="{y+cr*0.25:.1f}" r="{cr*0.55:.1f}" fill="{dark}" opacity=".16"/>')
    return "".join(out)

def _bands(cx, cy, r, colors, seed, wobble=0.06, widths=None):
    """Horizontal cloud bands as stacked ellipses, slightly wavy."""
    rnd = random.Random(seed)
    out = []
    n = len(colors); y = cy - r
    step = 2*r / n
    for i, col in enumerate(colors):
        y0 = y + i*step; y1 = y0 + step
        # band as a path with gentle waves
        pts = []
        for k in range(9):
            t = k/8; x = cx - r*1.05 + t*2*r*1.05
            pts.append((x, y0 + rnd.uniform(-wobble, wobble)*r))
        d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f} " + " ".join(f"L{x:.1f} {yy:.1f}" for x, yy in pts[1:])
        d += f" L{cx+r*1.05:.1f} {y1+r*0.02:.1f} L{cx-r*1.05:.1f} {y1+r*0.02:.1f} Z"
        out.append(f'<path d="{d}" fill="{col}" opacity=".9"/>')
    return "".join(out)

def body(name, cx, cy, r, ring=False, rotate_ring=-18, seed=None, flip=False):
    """A lit, textured sphere. Returns an SVG <g> string."""
    n = name
    if n == "the Moon": n = "Moon"
    lt, md, dk = PALETTE.get(n, ("#CFC9BC", "#8F897E", "#4A463F"))
    i = _id()
    seed = seed if seed is not None else (sum(map(ord, n)) * 7)
    big = r >= 9
    f = 2.2 / max(r, 1)
    out = [f'<g class="body body-{n.lower().replace(" ", "")}">', "<defs>"]
    out.append(f'<clipPath id="{i}c"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>')
    out.append(f'<radialGradient id="{i}g" cx="34%" cy="30%" r="80%"><stop offset="0" stop-color="{lt}"/><stop offset=".55" stop-color="{md}"/><stop offset="1" stop-color="{dk}"/></radialGradient>')
    out.append(f'<linearGradient id="{i}s" x1="0" y1="0" x2="1" y2="1"><stop offset=".38" stop-color="#05070F" stop-opacity="0"/><stop offset=".78" stop-color="#05070F" stop-opacity=".55"/><stop offset="1" stop-color="#05070F" stop-opacity=".92"/></linearGradient>')
    out.append(f'<radialGradient id="{i}rim" cx="50%" cy="50%" r="50%"><stop offset=".86" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#fff" stop-opacity=".28"/></radialGradient>')
    if big:
        oct_ = 4 if r > 40 else 3
        out.append(f'<filter id="{i}t" x="0" y="0" width="100%" height="100%"><feTurbulence type="fractalNoise" baseFrequency="{f:.4f}" numOctaves="{oct_}" seed="{seed % 97}" result="n"/><feColorMatrix in="n" type="matrix" values="0 0 0 0 .5  0 0 0 0 .5  0 0 0 0 .5  0 0 0 .55 0" result="g"/><feBlend in="SourceGraphic" in2="g" mode="multiply" result="m"/><feComposite in="m" in2="SourceGraphic" operator="in"/></filter>')
        out.append(f'<filter id="{i}soft" x="-20%" y="-20%" width="140%" height="140%"><feGaussianBlur stdDeviation="{max(0.6, r*0.03):.2f}"/></filter>')
    out.append("</defs>")
    # Sun: corona first
    if n == "Sun":
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r*1.35:.1f}" fill="#FFB627" opacity=".18"/><circle cx="{cx}" cy="{cy}" r="{r*1.15:.1f}" fill="#FFD36A" opacity=".28"/>')
    # Saturn ring, back half
    if ring and n == "Saturn":
        out.append(_ring(cx, cy, r, rotate_ring, i, back=True))
    # base sphere
    out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{i}g)"{f" filter=\'url(#{i}t)\'" if big and n not in ("Sun",) else ""}/>')
    g = f'<g clip-path="url(#{i}c)">'
    out.append(g)
    rnd = random.Random(seed)
    if n == "Sun":
        if big: out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{i}g)" filter="url(#{i}t)" opacity=".55"/>')
        out.append(f'<circle cx="{cx-r*0.25:.1f}" cy="{cy-r*0.28:.1f}" r="{r*0.55:.1f}" fill="#FFFBE6" opacity=".35" filter="url(#{i}soft)"/>' if big else "")
    elif n == "Mercury":
        if big: out.append(_craters(cx, cy, r, 22, seed, scale=0.85))
    elif n == "Moon":
        if big:
            # maria: large dark patches on the upper left half
            for (dx, dy, rx, ry) in [(-0.25, -0.2, 0.32, 0.22), (0.05, -0.35, 0.2, 0.14), (-0.35, 0.15, 0.18, 0.2), (0.2, 0.05, 0.14, 0.1)]:
                out.append(f'<ellipse cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#6F6E6A" opacity=".55" filter="url(#{i}soft)"/>')
            out.append(_craters(cx, cy, r, 22, seed))
            # Tycho-like bright crater with rays, lower part
            tx, ty = cx - r*0.1, cy + r*0.62
            out.append(f'<circle cx="{tx:.1f}" cy="{ty:.1f}" r="{r*0.07:.1f}" fill="#F2F2EE" opacity=".8"/>')
    elif n == "Ganymede":
        if big:
            for (dx, dy, rx, ry) in [(-0.3, -0.1, 0.35, 0.28), (0.3, 0.25, 0.3, 0.22), (0.1, -0.45, 0.22, 0.12)]:
                out.append(f'<ellipse cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#5B4F42" opacity=".5" filter="url(#{i}soft)"/>')
            out.append(_craters(cx, cy, r, 14, seed, light="#fff"))
            out.append(f'<circle cx="{cx+r*0.35:.1f}" cy="{cy-r*0.3:.1f}" r="{r*0.09:.1f}" fill="#FFFFFF" opacity=".55"/>')
    elif n == "Ceres":
        if big: out.append(_craters(cx, cy, r, 18, seed)); out.append(f'<circle cx="{cx+r*0.15:.1f}" cy="{cy-r*0.2:.1f}" r="{r*0.05:.1f}" fill="#fff" opacity=".8"/>')
    elif n == "Venus":
        if big:
            cols = ["#F3E0B3", "#E9CE93", "#F6E8C4", "#E4C27E", "#F2DDA9", "#E8CB8E", "#F5E5BC"]
            out.append(f'<g opacity=".7" filter="url(#{i}soft)">' + _bands(cx, cy, r, cols, seed, wobble=0.12) + '</g>')
    elif n == "Earth":
        if big:
            # oceans base is the gradient; continents
            land = "#5E8F3E"; land2 = "#8C7A3C"
            conts = {
                "namerica": [(-0.78,-0.42),(-0.62,-0.62),(-0.40,-0.72),(-0.22,-0.62),(-0.26,-0.48),(-0.36,-0.36),(-0.44,-0.22),(-0.50,-0.10),(-0.58,-0.14),(-0.66,-0.24),(-0.76,-0.30)],
                "samerica": [(-0.52,-0.06),(-0.40,-0.10),(-0.30,0.00),(-0.32,0.18),(-0.38,0.36),(-0.46,0.56),(-0.52,0.48),(-0.56,0.28),(-0.60,0.10)],
                "greenland": [(-0.34,-0.92),(-0.18,-0.94),(-0.12,-0.82),(-0.22,-0.74),(-0.34,-0.78)],
                "europe": [(0.06,-0.66),(0.22,-0.74),(0.40,-0.70),(0.46,-0.56),(0.34,-0.46),(0.18,-0.44),(0.06,-0.50)],
                "africa": [(0.08,-0.42),(0.30,-0.44),(0.48,-0.32),(0.54,-0.12),(0.46,0.08),(0.38,0.28),(0.28,0.42),(0.18,0.30),(0.12,0.10),(0.04,-0.12),(0.02,-0.30)],
                "asia": [(0.56,-0.66),(0.78,-0.58),(0.92,-0.40),(0.90,-0.20),(0.72,-0.22),(0.60,-0.36),(0.52,-0.52)],
                "antarctica": [(-0.5,0.86),(0.0,0.80),(0.5,0.86),(0.3,0.98),(-0.3,0.98)],
            }
            def _smooth(pts):
                # closed Catmull-Rom to cubic Bezier
                P = [(cx+x*r, cy+y*r) for x, y in pts]; n_ = len(P); d = f"M{P[0][0]:.1f} {P[0][1]:.1f}"
                for k in range(n_):
                    p0, p1, p2, p3 = P[(k-1)%n_], P[k], P[(k+1)%n_], P[(k+2)%n_]
                    c1 = (p1[0] + (p2[0]-p0[0])/6, p1[1] + (p2[1]-p0[1])/6); c2 = (p2[0] - (p3[0]-p1[0])/6, p2[1] - (p3[1]-p1[1])/6)
                    d += f" C{c1[0]:.1f} {c1[1]:.1f},{c2[0]:.1f} {c2[1]:.1f},{p2[0]:.1f} {p2[1]:.1f}"
                return d + "z"
            for key, pts in conts.items():
                col = "#EDF4F8" if key == "antarctica" else land
                out.append(f'<path d="{_smooth(pts)}" fill="{col}" opacity=".96"/>')
                if key in ("namerica", "africa", "asia", "samerica"):
                    out.append(f'<path d="{_smooth(pts)}" fill="{land2}" opacity=".35" transform="translate({r*0.04:.1f},{r*0.03:.1f}) scale(.9) translate({-cx*0.1*0:.1f},0)"/>')
            # ice caps
            out.append(f'<ellipse cx="{cx:.1f}" cy="{cy-r*0.97:.1f}" rx="{r*0.5:.1f}" ry="{r*0.1:.1f}" fill="#F4FAFF" opacity=".9"/>')
            # clouds
            out.append(f'<g opacity=".75" filter="url(#{i}soft)">')
            for _ in range(10):
                a = rnd.uniform(0, 2*math.pi); d = rnd.uniform(0, 0.9)*r
                out.append(f'<ellipse cx="{cx+d*math.cos(a):.1f}" cy="{cy+d*math.sin(a):.1f}" rx="{rnd.uniform(0.18,0.4)*r:.1f}" ry="{rnd.uniform(0.04,0.09)*r:.1f}" transform="rotate({rnd.uniform(-25,25):.0f} {cx+d*math.cos(a):.1f} {cy+d*math.sin(a):.1f})" fill="#fff"/>')
            out.append('</g>')
    elif n == "Mars":
        if big:
            for (dx, dy, rx, ry) in [(-0.2, -0.05, 0.4, 0.16), (0.3, 0.2, 0.25, 0.12), (-0.1, 0.35, 0.3, 0.1), (0.1, -0.4, 0.18, 0.08)]:
                out.append(f'<ellipse cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#7A2E14" opacity=".45" filter="url(#{i}soft)"/>')
            out.append(f'<ellipse cx="{cx:.1f}" cy="{cy-r*0.95:.1f}" rx="{r*0.42:.1f}" ry="{r*0.12:.1f}" fill="#FBFBFB" opacity=".95"/><ellipse cx="{cx:.1f}" cy="{cy+r*0.97:.1f}" rx="{r*0.3:.1f}" ry="{r*0.08:.1f}" fill="#FBFBFB" opacity=".85"/>')
            out.append(_craters(cx, cy, r, 8, seed, scale=0.6))
    elif n == "Jupiter":
        if big:
            cols = ["#E6D2B4", "#C48E63", "#F1E1C7", "#B77B52", "#EAD5B6", "#C8956A", "#F2E3CB", "#B97D55", "#E8D6BA", "#CFA077", "#EFDFC4", "#C28A5F", "#E2CFAF"]
            out.append(f'<g opacity=".85">' + _bands(cx, cy, r, cols, seed, wobble=0.05) + '</g>')
            # Great Red Spot, southern hemisphere
            gx, gy = cx + r*0.28*(-1 if flip else 1), cy + r*0.33
            out.append(f'<ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="{r*0.2:.1f}" ry="{r*0.11:.1f}" fill="#C8603C" opacity=".85"/><ellipse cx="{gx:.1f}" cy="{gy:.1f}" rx="{r*0.13:.1f}" ry="{r*0.07:.1f}" fill="#E07E58" opacity=".8"/>')
            # small white ovals
            for k in range(3):
                out.append(f'<ellipse cx="{cx-r*0.5+k*r*0.25:.1f}" cy="{cy+r*0.5:.1f}" rx="{r*0.05:.1f}" ry="{r*0.03:.1f}" fill="#fff" opacity=".7"/>')
    elif n == "Saturn":
        if big:
            cols = ["#E9D6A6", "#D9BF84", "#F1E2B8", "#CDB078", "#EBD9AC", "#D4B97E", "#F0E0B6", "#D0B47A", "#E6D2A2"]
            out.append(f'<g opacity=".8">' + _bands(cx, cy, r, cols, seed, wobble=0.03) + '</g>')
    elif n == "Uranus":
        if big:
            cols = ["#CFEFF2", "#B6E6EA", "#D8F3F5", "#AEE1E6", "#CDEEF1", "#B9E7EB"]
            out.append(f'<g opacity=".6" filter="url(#{i}soft)">' + _bands(cx, cy, r, cols, seed, wobble=0.02) + '</g>')
    elif n == "Neptune":
        if big:
            cols = ["#5F80EA", "#3C5FD8", "#6A8BF0", "#3553C6", "#5B7CE8", "#3A5AD2", "#6687EE"]
            out.append(f'<g opacity=".7" filter="url(#{i}soft)">' + _bands(cx, cy, r, cols, seed, wobble=0.04) + '</g>')
            out.append(f'<ellipse cx="{cx-r*0.2:.1f}" cy="{cy-r*0.25:.1f}" rx="{r*0.16:.1f}" ry="{r*0.09:.1f}" fill="#152A86" opacity=".7"/>')
            out.append(f'<ellipse cx="{cx+r*0.3:.1f}" cy="{cy+r*0.3:.1f}" rx="{r*0.12:.1f}" ry="{r*0.035:.1f}" fill="#fff" opacity=".6"/>')
    elif n == "Titan":
        if big:
            out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="#E6AD4C" opacity=".35" filter="url(#{i}soft)"/>')
            out.append(f'<circle cx="{cx-r*0.2:.1f}" cy="{cy-r*0.2:.1f}" r="{r*0.6:.1f}" fill="#F7D994" opacity=".35" filter="url(#{i}soft)"/>')
    elif n == "Pluto":
        if big:
            # Tombaugh Regio "heart", lower right of centre
            hx, hy, s = cx + r*0.1, cy + r*0.1, r*0.5
            out.append(f'<path d="M{hx:.1f} {hy+s*0.55:.1f} C{hx-s*0.9:.1f} {hy-s*0.1:.1f},{hx-s*0.55:.1f} {hy-s*0.75:.1f},{hx:.1f} {hy-s*0.3:.1f} C{hx+s*0.55:.1f} {hy-s*0.75:.1f},{hx+s*0.9:.1f} {hy-s*0.1:.1f},{hx:.1f} {hy+s*0.55:.1f}z" fill="#F7EEE0" opacity=".9" filter="url(#{i}soft)"/>')
            for (dx, dy, rx, ry) in [(-0.45, -0.3, 0.25, 0.18), (-0.2, 0.5, 0.3, 0.12)]:
                out.append(f'<ellipse cx="{cx+dx*r:.1f}" cy="{cy+dy*r:.1f}" rx="{rx*r:.1f}" ry="{ry*r:.1f}" fill="#5A3A24" opacity=".5" filter="url(#{i}soft)"/>')
            out.append(_craters(cx, cy, r, 6, seed, scale=0.6))
    elif n == "Eris":
        if big: out.append(_craters(cx, cy, r, 8, seed, scale=0.5))
    elif n == "Europa":
        if big:
            for _ in range(18):
                a = rnd.uniform(0, math.pi); d = rnd.uniform(0, 0.7)*r
                x1, y1 = cx + d*math.cos(a+1.3), cy + d*math.sin(a+1.3)
                L = rnd.uniform(0.6, 1.6)*r
                x2, y2 = x1 + L*math.cos(a), y1 + L*math.sin(a)
                xm, ym = (x1+x2)/2 + rnd.uniform(-0.2, 0.2)*r, (y1+y2)/2 + rnd.uniform(-0.2, 0.2)*r
                out.append(f'<path d="M{x1:.1f} {y1:.1f} Q{xm:.1f} {ym:.1f} {x2:.1f} {y2:.1f}" stroke="#A8623F" stroke-width="{max(0.6, r*0.012):.2f}" fill="none" opacity=".75"/>')
    # terminator shadow + rim
    if n != "Sun":
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{i}s)"/>')
        out.append(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{i}rim)"/>')
    out.append('</g>')
    if ring and n == "Saturn":
        out.append(_ring(cx, cy, r, rotate_ring, i, back=False))
    out.append('</g>')
    return "".join(out)

def _ring(cx, cy, r, rot, i, back):
    """Saturn's rings: A ring, Cassini division, B ring, faint C ring. back=True draws the half behind the planet."""
    rx_out, ry_out = r*2.25, r*0.62
    parts = []
    bands = [(1.25, 1.52, "#C9B27E", .55), (1.52, 1.95, "#E3CF9B", .9), (1.95, 2.02, "#1F2233", .75), (2.02, 2.25, "#D9C48F", .8)]
    for a, b, col, op in bands:
        parts.append(f'<path d="{_ring_path(cx, cy, r*a, r*b, r*a*0.275, r*b*0.275)}" fill="{col}" opacity="{op}" fill-rule="evenodd"/>')
    # clip: back half is the half above the planet's centre line in ring space; front half is below
    cid = f"{i}{'rb' if back else 'rf'}"
    y0 = cy - r*3 if back else cy - 0.6
    clip = f'<clipPath id="{cid}"><rect x="{cx-r*3}" y="{y0}" width="{r*6}" height="{r*3}"/></clipPath>'
    return f'<g transform="rotate({rot} {cx} {cy})"><defs>{clip}</defs><g clip-path="url(#{cid})">' + "".join(parts) + '</g></g>'

def _ring_path(cx, cy, rx1, rx2, ry1, ry2):
    return (f"M{cx+rx2} {cy} A{rx2} {ry2} 0 1 0 {cx-rx2} {cy} A{rx2} {ry2} 0 1 0 {cx+rx2} {cy}z "
            f"M{cx+rx1} {cy} A{rx1} {ry1} 0 1 0 {cx-rx1} {cy} A{rx1} {ry1} 0 1 0 {cx+rx1} {cy}z")
