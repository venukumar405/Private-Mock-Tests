def ml(l1, l2, h1="List-I", h2="List-II"):
    """Two-column match table, encoded as a marker the builder turns into HTML."""
    rows = []
    n = max(len(l1), len(l2))
    for i in range(n):
        a = l1[i] if i < len(l1) else ""
        b = l2[i] if i < len(l2) else ""
        rows.append(a + "\t" + b)
    return "\n[[TABLE]]" + h1 + "\t" + h2 + "\n" + "\n".join(rows) + "\n[[/TABLE]]\n"


_PIPS = {1: [(.5, .5)], 2: [(.25, .25), (.75, .75)], 3: [(.25, .25), (.5, .5), (.75, .75)],
         4: [(.25, .25), (.75, .25), (.25, .75), (.75, .75)],
         5: [(.25, .25), (.75, .25), (.5, .5), (.25, .75), (.75, .75)],
         6: [(.25, .22), (.25, .5), (.25, .78), (.75, .22), (.75, .5), (.75, .78)]}

def dice(views):
    """Isometric dice drawn as SVG. views = [(top, left, right), ...]."""
    faces = {  # origin, vector a, vector b of each visible face
        0: ((15, 30), (35, -20), (35, 20)),
        1: ((15, 30), (35, 20), (0, 45)),
        2: ((50, 50), (35, -20), (0, 45)),
    }
    parts = []
    for k, view in enumerate(views):
        dx = k * 105
        g = ['<g transform="translate(%d,0)" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round">' % dx,
             '<path d="M50 10 L85 30 L85 75 L50 95 L15 75 L15 30 Z M15 30 L50 50 L85 30 M50 50 L50 95"/>']
        for f, n in enumerate(view):
            (ox, oy), (ax, ay), (bx, by) = faces[f]
            for u, v in _PIPS[n]:
                g.append('<circle cx="%.1f" cy="%.1f" r="3.6" fill="currentColor" stroke="none"/>' % (ox + u * ax + v * bx, oy + u * ay + v * by))
        g.append('</g>')
        parts.append("".join(g))
    w = 105 * len(views)
    return ('\n[[RAW]]<svg viewBox="0 0 %d 105" width="%d" style="max-width:100%%;display:block;margin:8px 0" role="img" aria-label="Four views of a dice">%s</svg>[[/RAW]]\n'
            % (w, w, "".join(parts)))

def glyphs(spec):
    """Text drawn letter by letter: spec = [(char, mode)], mode '' normal, 'x' mirrored, 'r' rotated 180°."""
    tf = {"": "none", "x": "scaleX(-1)", "r": "rotate(180deg)"}
    return ('<span style="font:700 1.15em/1 ui-monospace,Menlo,Consolas,monospace;letter-spacing:.12em">' +
            "".join('<span style="display:inline-block;transform:%s">%s</span>' % (tf[m], c) for c, m in spec) + "</span>")
