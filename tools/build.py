"""Build a fixed CBT mock-test page from transcribed questions.
usage: python3 build.py <test_dir> <out.html> <title> <storage-key> <nav: public|private>"""
import sys, os, re, json, importlib.util, html

test_dir, out, title, skey, navmode = sys.argv[1:6]
sys.path.insert(0, test_dir)

def load(path):
    spec = importlib.util.spec_from_file_location(os.path.basename(path)[:-3], path)
    m = importlib.util.module_from_spec(spec); spec.loader.exec_module(m); return m

qs, passages = {}, {}
for f in sorted(os.listdir(test_dir)):
    if re.match(r"q_\d+\.py$", f):
        m = load(os.path.join(test_dir, f))
        for n, stem, opts in m.Q:
            assert n not in qs, n
            qs[n] = (stem, opts)
        for k, v in vars(m).items():
            if re.match(r"PASSAGE\d+$", k): passages["P" + k[7:]] = v
keym = load(os.path.join(test_dir, "key.py"))
EXP = {}
for f in sorted(os.listdir(test_dir)):
    if re.match(r"x_\d+\.py$", f): EXP.update(load(os.path.join(test_dir, f)).E)
TEL = {}
for f in sorted(os.listdir(test_dir)):
    if re.match(r"t_\d+\.py$", f): TEL.update(load(os.path.join(test_dir, f)).T)
N = len(keym.KEY)
missing = [i for i in range(1, N + 1) if i not in qs]
assert not missing, f"missing questions: {missing}"

def esc_amp(s):  # escape bare & and stray < that are not our tags
    s = re.sub(r"&(?!(amp|lt|gt|quot|#\d+);)", "&amp;", s)
    return s

def frac(s):
    return re.sub(r"\{([0-9A-Za-z]+)/((?:[0-9A-Za-z]|<sup>\d+</sup>)+)\}", r'<span class="fr"><sup>\1</sup><sub>\2</sub></span>', s)

def box(cells):
    c = [html.escape(x) for x in cells.split(",")]
    return ('<span class="box"><i class="tl">%s</i><i class="tr">%s</i><i class="c">%s</i><i class="bl">%s</i><i class="br">%s</i></span>' % tuple(c))

def blocks(s):
    out = []
    def table(m):
        lines = m.group(1).strip("\n").split("\n")
        h = lines[0].split("\t")
        rows = "".join("<tr>%s</tr>" % "".join("<td>%s</td>" % frac(esc_amp(c)) for c in l.split("\t")) for l in lines[1:])
        out.append('<table class="ml"><thead><tr><th>%s</th><th>%s</th></tr></thead><tbody>%s</tbody></table>' % (esc_amp(h[0]), esc_amp(h[1]), rows))
        return "\n@@%d@@\n" % (len(out) - 1)
    def raw(m):
        out.append(m.group(1)); return "\n@@%d@@\n" % (len(out) - 1)
    def net(m):
        rows = m.group(1).strip().split("\n")
        cells = "".join("".join('<i class="%s">%s</i>' % ("e" if c == "." else "", "" if c == "." else html.escape(c)) for c in r.split(",")) for r in rows)
        out.append('<div class="net" style="grid-template-columns:repeat(%d,46px)">%s</div>' % (len(rows[0].split(",")), cells))
        return "\n@@%d@@\n" % (len(out) - 1)
    def figs(m):
        parts = m.group(1).split("|")
        out.append('<div class="figs">' + "".join(('<span class="box q">?</span>' if p == "?" else box(p)) for p in parts) + "</div>")
        return "\n@@%d@@\n" % (len(out) - 1)
    s = re.sub(r"\[\[TABLE\]\](.*?)\[\[/TABLE\]\]", table, s, flags=re.S)
    s = re.sub(r"\[\[RAW\]\](.*?)\[\[/RAW\]\]", raw, s, flags=re.S)
    s = re.sub(r"\[\[NET\]\](.*?)\[\[/NET\]\]", net, s, flags=re.S)
    s = re.sub(r"\[\[FIGS\]\](.*?)\[\[/FIGS\]\]", figs, s, flags=re.S)
    return s, out

def stem_html(stem):
    pid = None
    m = re.match(r"(P\d+)\|", stem)
    if m: pid, stem = m.group(1), stem[m.end():]
    s, blk = blocks(stem)
    lines = [l for l in s.split("\n") if l.strip()]
    h = ""
    first = True; sl = []
    def flush():
        nonlocal h, sl
        if sl: h += '<div class="sl">' + "".join("<p>%s</p>" % x for x in sl) + "</div>"; sl = []
    for l in lines:
        mm = re.fullmatch(r"@@(\d+)@@", l.strip())
        if mm: flush(); h += blk[int(mm.group(1))]; first = False; continue
        t = frac(esc_amp(l.strip()))
        if first: h += '<p class="st">%s</p>' % t; first = False
        else: sl.append(t)
    flush()
    return pid, h

def opt_html(o):
    o = re.sub(r"\[\[BOX\]\](.*?)\[\[/BOX\]\]", lambda m: box(m.group(1)), o)
    return frac(esc_amp(o))

Q = []
for n in range(1, N + 1):
    stem, opts = qs[n]
    assert len(opts) == 4, n
    pid, h = stem_html(stem)
    q = {"sec": keym.subject(n), "h": h, "o": [opt_html(o) for o in opts], "a": keym.KEY[n - 1]}
    if pid: q["p"] = pid
    if n in TEL:
        ts, to = TEL[n]
        q["ht"] = stem_html(ts)[1]
        if to is not None:
            assert len(to) == 4, ("telugu opts", n)
            q["ot"] = [opt_html(o) for o in to]
    if n in EXP:
        x, pts = EXP[n]
        q["x"] = html.escape(x, quote=False); q["l"] = [html.escape(t, quote=False) for t in pts]
    Q.append(q)

P = {k: "".join("<p>%s</p>" % esc_amp(x) for x in v.split("\n")) for k, v in passages.items()}
print("telugu:", sum(1 for q in Q if "ht" in q), "questions")

# contiguous blocks for tabs, subjects for results
SECS = []
for i, q in enumerate(Q):
    if SECS and SECS[-1][0] == q["sec"] and SECS[-1][2] == i - 1: SECS[-1][2] = i
    else: SECS.append([q["sec"], i, i])
subj = []
for q in Q:
    if q["sec"] not in subj: subj.append(q["sec"])
rows = ""
for s in subj:
    rng = ", ".join(("%d–%d" % (a + 1, b + 1) if a != b else str(a + 1)) for t, a, b in SECS if t == s)
    rows += "<tr><td>%s</td><td class='n'>%s</td><td class='n'>%d</td></tr>" % (s, rng, sum(1 for q in Q if q["sec"] == s))

tpl = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "template.html")).read()
nav = '<script src="nav.js?v=6"></script>' if navmode == "public" else '<script src="nav.js?v=2"></script>'
back = ''
page = (tpl.replace("%%TITLE%%", html.escape(title)).replace("%%ROWS%%", rows).replace("%%N%%", str(N))
        .replace("%%Q%%", json.dumps(Q, ensure_ascii=False).replace("</", "<\\/"))
        .replace("%%P%%", json.dumps(P, ensure_ascii=False).replace("</", "<\\/"))
        .replace("%%SECS%%", json.dumps(SECS, ensure_ascii=False)).replace("%%SUBJ%%", json.dumps(subj, ensure_ascii=False))
        .replace("%%KEY%%", skey).replace("%%NAV%%", nav).replace("%%BACK%%", back))
open(out, "w").write(page)
print(out, N, "questions;", len(SECS), "blocks;", {s: sum(1 for q in Q if q["sec"] == s) for s in subj})
