#!/usr/bin/env python3
"""Build the Wireless Communications (3SQ2120) course website.

    python3 src/build.py            # writes docs/ (served by GitHub Pages)
    python3 src/build.py --preview  # writes preview/: every page open, a banner, no visit counter

Inputs, all in src/:
  course.json        course data and the 10 sessions, in teaching order.
                     A session gets its own page once "online": true and "content" is set.
                     "opens_at" keeps the content of a page shut until the end of its session.
  content/<id>.py    content of one page: summary, files, contents, quiz, exercises
                     (and, for TPs, links). "notes_html" names the web version of the notes,
                     content/<id>-notes.html, made from the LaTeX source by tools/notes2html.py;
                     its figures are in figures/. "draft": True shows with a bar the text of the
                     notes that is not on the slides.
                     "notes_released" (in course.json) lists the lectures whose notes are public.
                     The notes of the other lectures (content/lecture-N-notes.html,
                     files/lecture-N-notes.pdf and the figures only they use) are left out of
                     docs/, and .gitignore keeps them out of the repository: to release Lecture N,
                     add "lecture-N" to the list, un-ignore those files in .gitignore, build and push.
                     docs/ gets only the files and figures that its pages link to.
  assets/widgets/    the interactive illustrations of the notes and of the exercises: <name>.js and
                     <name>.css draw into every <div class="widget" data-widget="<name>">.
  files/             PDFs and notebooks linked from the pages (copied to docs/files/).
  assets/            style.css, site.js, logos (copied to docs/assets/).

The design is the one of the Communication Theory site
(https://mention-ice.github.io/communication-theory/), in the Mention ICE palette.
docs/ is generated: do not edit it by hand.
"""
import base64, datetime, hashlib, heapq, html, json, math, os, random, re, shutil, sys
from collections import Counter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = os.path.join(ROOT, "src")
PREVIEW = "--preview" in sys.argv
OUT = os.path.join(ROOT, "preview" if PREVIEW else "docs")

# The notation of the slides (Preambule.tex) and of the notes (notes_preamble.tex).
MATHJAX_MACROS = {
    "SNR": r"\mathsf{SNR}", "defeq": r"\triangleq", "cond": r"\,\vert\,",
    "Prob": [r"\mathsf{P}\left\{#1\right\}", 1],
    "CN": [r"\mathcal{CN}\!\left(#1,#2\right)", 2],
    "EE": r"\mathbb{E}", "CC": r"\mathbb{C}", "RR": r"\mathbb{R}", "ZZ": r"\mathbb{Z}",
    "Pout": r"P_{\mathrm{out}}", "Id": r"\mathbf{I}", "T": r"\mathsf{T}", "H": r"\mathsf{H}",
    "nt": r"n_{\mathrm{t}}", "nr": r"n_{\mathrm{r}}",
    "mx": r"\boldsymbol{x}", "my": r"\boldsymbol{y}", "mz": r"\boldsymbol{z}", "mh": r"\boldsymbol{h}",
    "mH": r"\boldsymbol{H}", "mQ": r"\boldsymbol{Q}", "mU": r"\boldsymbol{U}", "mV": r"\boldsymbol{V}",
    "mSigma": r"\boldsymbol{\Sigma}", "me": r"\boldsymbol{e}",
    "trace": [r"\mathrm{tr}\left(#1\right)", 1], "rank": [r"\mathrm{rank}\left(#1\right)", 1],
    "diag": r"\mathrm{diag}",
    "ms": r"\boldsymbol{s}", "mX": r"\boldsymbol{X}", "mY": r"\boldsymbol{Y}", "mZ": r"\boldsymbol{Z}",
    "mD": r"\boldsymbol{D}", "mA": r"\boldsymbol{A}", "mG": r"\boldsymbol{G}", "mW": r"\boldsymbol{W}",
    "mR": r"\boldsymbol{R}", "mK": r"\boldsymbol{K}", "mF": r"\boldsymbol{F}", "mv": r"\boldsymbol{v}",
    "mw": r"\boldsymbol{w}", "mg": r"\boldsymbol{g}",
    "Scal": r"\mathcal{S}", "mZero": r"\mathbf{0}", "mL": r"\boldsymbol{L}", "mC": r"\boldsymbol{C}", "Xcal": r"\mathcal{X}", "Bcal": r"\mathcal{B}", "pinv": [r"{#1}^{+}", 1], "vecop": r"\mathrm{vec}",
}

ICE_SVG = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="226 116 444 230" aria-hidden="true">'
           '<circle cx="253.5" cy="142.5" r="22.5" fill="#86144F"/><path d="M253.5 207V315" stroke="#1C1722" stroke-width="42" stroke-linecap="round"/>'
           '<path d="M487.1 161.2A92 92 0 1 0 487.1 302.2" fill="none" stroke="#86144F" stroke-width="36" stroke-linecap="round"/>'
           '<path d="M454.2 198.2A42.5 42.5 0 1 0 454.2 265.2" fill="none" stroke="#706A7F" stroke-width="19" stroke-linecap="round"/>'
           '<circle cx="428" cy="231.7" r="11" fill="#1C1722"/><path d="M573.3 146H645.7M573.3 317.5H645.7" stroke="#1C1722" stroke-width="38.5" stroke-linecap="round"/>'
           '<path d="M573.3 232H608.7" stroke="#706A7F" stroke-width="38.5" stroke-linecap="round"/></svg>')

# An antenna and three wave fronts.
FAVICON = ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32">\n'
           '<rect width="32" height="32" rx="6" fill="#86144F"/>\n'
           '<circle cx="8.5" cy="23.5" r="2.7" fill="#ffffff"/>\n'
           '<g fill="none" stroke-width="2.5" stroke-linecap="round">'
           '<path d="M8.5 16A7.5 7.5 0 0 1 16 23.5" stroke="#ffffff"/>'
           '<path d="M8.5 10.5A13 13 0 0 1 21.5 23.5" stroke="#ffffff"/>'
           '<path d="M8.5 5A18.5 18.5 0 0 1 27 23.5" stroke="#F5A3C7"/></g>\n</svg>\n')

esc = html.escape


def fnv1a(text):
    h = 0x811C9DC5
    for b in text.encode("utf-8"):
        h ^= b
        h = (h * 0x01000193) & 0xFFFFFFFF
    return "%08x" % h


def huffman(text):
    """Huffman code of the letters of text, from their own frequencies (deterministic ties)."""
    freq = Counter(text)
    heap = [(n, i, ch) for i, (ch, n) in enumerate(sorted(freq.items()))]
    heapq.heapify(heap)
    code = {ch: "" for ch in freq}
    groups = {i: [ch] for i, (ch, n) in enumerate(sorted(freq.items()))}
    nxt = len(heap)
    if len(heap) == 1:
        code[heap[0][2]] = "0"
    while len(heap) > 1:
        n0, i0, _ = heapq.heappop(heap)
        n1, i1, _ = heapq.heappop(heap)
        for ch in groups[i0]: code[ch] = "0" + code[ch]
        for ch in groups[i1]: code[ch] = "1" + code[ch]
        groups[nxt] = groups.pop(i0) + groups.pop(i1)
        heapq.heappush(heap, (n0 + n1, nxt, ""))
        nxt += 1
    n = len(text)
    ent = -sum(c / n * math.log2(c / n) for c in freq.values())
    return code, ent


def kb(path):
    return "%d KB" % max(1, round(os.path.getsize(path) / 1024))


# Anonymous visit counter (Bit2Noisy telemetry server, v3): no cookie, nothing stored on the device; see the footer.
# It is loaded only when course.json gives the name of this site on that server ("visits_site").
VISITS_JS = "https://bit2noisy-telemetry.sheng-yang-e9e.workers.dev/v.js"
VISITS_SITE = None
RELEASED = set()  # course.json "notes_released"
REFS = set()      # files/... and figures/... that the pages of this build link to


def head(title, desc, math=False, extra=""):
    mj = ""
    if math:
        cfg = {"tex": {"inlineMath": [["\\(", "\\)"]], "displayMath": [["\\[", "\\]"]], "macros": MATHJAX_MACROS},
               "svg": {"fontCache": "global"},
               "options": {"skipHtmlTags": ["script", "noscript", "style", "textarea", "pre", "code"]}}
        mj = ('<script>window.MathJax = %s;</script>\n'
              '<script defer id="MathJax-script" src="https://cdn.jsdelivr.net/npm/mathjax@3.2.2/es5/tex-svg.js"></script>\n'
              % json.dumps(cfg))
    return f"""<!doctype html>
<html lang="en" data-theme="light">
<head>
<meta charset="utf-8">
<meta name="color-scheme" content="light">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="icon" href="assets/favicon.svg" type="image/svg+xml">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&amp;family=Space+Mono:ital,wght@0,400;0,700;1,400&amp;family=Bricolage+Grotesque:opsz,wght@12..96,700&amp;display=swap">
<link rel="stylesheet" href="assets/style.css">
{mj}<script defer src="assets/site.js"></script>
{f'<script defer src="{VISITS_JS}" data-site="{VISITS_SITE}"></script>' + chr(10) if VISITS_SITE and not PREVIEW else ''}{extra}</head>
<body>
<canvas id="bitfield" aria-hidden="true"></canvas>
{'<div class="preview-banner">Preview for review &middot; every page is open &middot; not public</div>' + chr(10) if PREVIEW else ''}"""


def logo_bar():
    return ('<div class="logo-bar" data-quiet><div class="wrap">'
            '<a class="ice-lockup" href="https://mention-ice.github.io/" aria-label="Mention Information &amp; Communication Engineering">'
            + ICE_SVG + '<span>Information &amp;<br>Communication Engineering</span></a>'
            '<a href="https://www.centralesupelec.fr/"><img class="cs-logo" src="assets/centralesupelec.png" alt="CentraleSupélec" width="390" height="200"></a>'
            '</div></div>\n')


def footer(C):
    return f"""<footer class="site-footer" data-quiet>
  <div class="wrap footer-grid">
    <p class="footer-who">{esc(C['title'])} &middot; {C['year']}<br><a href="{C['lecturer_url']}">{esc(C['lecturer'])}</a> &middot; {esc(C['school'])} &middot; <a href="mailto:{C['email']}">{C['email']}</a>{''.join(f' &middot; <a href="{r["url"]}">{esc(r["name"])}</a>' for r in C.get('related', []))}<br>{esc(C['copyright'])}{'<br>Visits are counted anonymously, without cookies.' if VISITS_SITE and not PREVIEW else ''}</p>
  </div>
</footer>
</div>
</body>
</html>
"""


def binlabel(i):
    return format(i, "05b")


def has_page(s):
    return s.get("online") and s.get("content")


def notes_held(lid):
    """The notes of lecture lid are not released yet: they stay out of the public build (never out of the preview)."""
    return not PREVIEW and lid.startswith("lecture-") and lid not in RELEASED


def opening(s):
    """A session with "opens_at" (ISO time with offset) still in the future: (iso, "Wednesday 18 November at 9:45").
    Its page is built but its content stays base64 in the page until that time (see gate()), and the home
    page lists it as upcoming until then (site.js swaps the two entries). None when the page is open."""
    at = s.get("opens_at")
    if not at or PREVIEW:
        return None
    t = datetime.datetime.fromisoformat(at)
    if datetime.datetime.now(datetime.timezone.utc) >= t:
        return None
    return at, f"{t.strftime('%A')} {t.day} {t.strftime('%B')} at {t.hour}:{t:%M}"


GATE_JS = ('<script>(function () {\n'
           '  var g = document.currentScript.previousElementSibling, t = Date.parse(g.getAttribute("data-open"));\n'
           '  if (Date.now() >= t) {\n'
           '    var b = window.atob(g.getAttribute("data-enc")), u = new Uint8Array(b.length);\n'
           '    for (var i = 0; i < b.length; i++) u[i] = b.charCodeAt(i);\n'
           '    g.outerHTML = new TextDecoder().decode(u);\n'
           '  } else {\n'
           '    window.setInterval(function () { if (Date.now() >= t) window.location.reload(); }, 20000);\n'
           '  }\n'
           '})();</script>\n')


def gate(inner, at, label):
    """The content of a page that is not open yet: base64 until the time "at", put in place by the inline
    script while the page loads (before MathJax, site.js and the widgets run); an open page reloads itself."""
    enc = base64.b64encode(inner.encode()).decode()
    return (f'<div class="gate" data-open="{at}" data-enc="{enc}"><p class="gate-msg">This page opens on {label}.</p></div>\n'
            + GATE_JS)


def load_content(s):
    ns = {}
    with open(os.path.join(SRC, s["content"]), encoding="utf-8") as f:
        exec(compile(f.read(), s["content"], "exec"), ns)
    return ns["PAGE"]


def page_links(s, P):
    links = []
    if P.get("summary") or P.get("files"): links.append(("notes", "Notes" if s["kind"] == "lecture" else "Material", None))
    if P.get("quiz"): links.append(("quiz", "Quiz", len(P["quiz"])))
    if P.get("exercises"): links.append(("exercises", "Exercises", len(P["exercises"])))
    return links


# ------------------------------------------------------------------ home page

def build_index(C):
    title = C["title"]
    code, ent = huffman(title)
    bits = "".join(code[ch] for ch in title)
    bpc = len(bits) / len(title)
    sessions = C["sessions"]
    items = []
    for i, s in enumerate(sessions, 1):
        part = C["parts"][s["part"]]["name"]
        kind = {"lecture": "Lecture", "td": "TD · tutorial", "tp": "TP · lab"}[s["kind"]]
        when = esc(s["date"]) + " &middot; " if s.get("date") else ""
        if has_page(s):
            P = load_content(s)
            lk = " ".join(f'<a href="{s["id"]}.html#{a}">{t}' + (f' <span class="count">{n}</span>' if n else "") + "</a>" for a, t, n in page_links(s, P))
            gated = opening(s)
            if gated:
                items.append(f"""<li class="lec is-upcoming" data-hide-from="{gated[0]}">
  <div class="lec-id"><span class="lec-n">{esc(s['label'])}</span><span class="lec-bin" title="session {i} in binary">{binlabel(i)}</span></div>
  <div class="lec-main">
    <h3>{esc(s['title'])}</h3>
    <p class="lec-head"><span class="part-tag part-{s['part']}">{esc(part)}</span><span class="lec-kind">{kind}</span></p>
    <p class="lec-date">{when}online on {gated[1]}</p>
  </div>
</li>""")
            items.append(f"""<li class="lec is-online"{f' hidden data-show-from="{gated[0]}"' if gated else ''}>
  <div class="lec-id"><span class="lec-n">{esc(s['label'])}</span><span class="lec-bin" title="session {i} in binary">{binlabel(i)}</span></div>
  <div class="lec-main">
    <h3><a href="{s['id']}.html">{esc(s['title'])}</a></h3>
    <p class="lec-head"><span class="part-tag part-{s['part']}">{esc(part)}</span><span class="lec-kind">{kind}</span>{(' <span class="lec-date">' + esc(s['date']) + '</span>') if s.get('date') else ''}</p>
    <p class="lec-links">{lk}</p>
  </div>
</li>""")
        else:
            items.append(f"""<li class="lec is-upcoming">
  <div class="lec-id"><span class="lec-n">{esc(s['label'])}</span><span class="lec-bin" title="session {i} in binary">{binlabel(i)}</span></div>
  <div class="lec-main">
    <h3>{esc(s['title'])}</h3>
    <p class="lec-head"><span class="part-tag part-{s['part']}">{esc(part)}</span><span class="lec-kind">{kind}</span></p>
    <p class="lec-date">{when}{"online at the start of the session" if s["kind"] == "tp" else "online after the session"}</p>
  </div>
</li>""")
    pres = C.get("presentation")
    pres_html = ""
    if pres:
        fp = os.path.join(SRC, "files", pres["file"])
        pres_html = f'<div class="files"><a class="file-btn" href="files/{pres["file"]}"><span class="file-kind">PDF</span><span class="file-name">{esc(pres["name"])}</span><span class="file-size">{kb(fp)}</span></a></div>'
    refs = "".join(f"<li>{esc(r)}</li>" for r in C["references"])
    how = "".join(f"<li><h3>{esc(h['title'])}</h3><p>{esc(h['text'])}</p></li>" for h in C["how"])
    further = f'<p class="hint">Further reading: {esc(C["further_reading"])}</p>' if C.get("further_reading") else ""
    related_html = ""
    if C.get("related"):
        cards = "".join(f'<a class="file-btn" href="{r["url"]}"><span class="file-kind">WEB</span><span class="file-name">{esc(r["name"])}</span><span class="file-size">{esc(r["url"].split("//")[1].rstrip("/"))}</span></a><p class="hint related-note">{esc(r["note"])}</p>' for r in C["related"])
        related_html = f'  <section class="block" id="related" aria-labelledby="related-h"><div class="block-head"><h2 id="related-h">Going further</h2></div><div class="files">{cards}</div></section>'

    key = "".join(f'<span><span class="part-tag part-{k}">{esc(v["name"])}</span></span>' for k, v in C["parts"].items())
    out = head(title, f"{title}: lecture notes, quizzes, exercises with solutions and labs (TP). {C['school']}, {C['level']}, {C['year']}.")
    out += '<div class="page page-home">\n' + logo_bar()
    out += f"""
<header class="hero">
  <div class="wrap hero-grid">
    <div class="hero-text" data-quiet>
      <p class="eyebrow">{esc(C['school'])} &middot; {esc(C['level'])} &middot; {C['year']}</p>
      <h1>{esc(title)}</h1>
      <p class="byline">Lecturer: <a href="{C['lecturer_url']}">{esc(C['lecturer'])}</a></p>
      <blockquote class="shannon"><p>&ldquo;<em>The fundamental problem of communication is that of reproducing at one point either exactly or approximately a message selected at another point.</em>&rdquo;</p><footer>Claude Shannon, <cite>A mathematical theory of communication</cite>, 1948</footer></blockquote>
    </div>
    <figure class="h2-widget" data-fading>
      <svg class="h2-chart fade-chart" viewBox="0 0 340 214" role="img" aria-label="Received signal-to-noise ratio of a fading link during one transmission of the title; the wrong bits are marked, they fall in the deep fades"></svg>
      <div class="h2-control">
        <label for="ant">Receive antennas</label>
        <input id="ant" data-in="ant" type="range" min="1" max="8" step="1" value="1">
      </div>
      <div class="h2-control">
        <label for="snr">Average signal-to-noise ratio per antenna</label>
        <input id="snr" data-in="snr" type="range" min="0" max="20" step="0.5" value="10">
      </div>
      <figcaption class="h2-read" aria-live="polite">
        <span>antennas: <b data-out="ant">1</b> &middot; SNR = <b data-out="snr">10.0</b> dB each</span>
        <span>time in the shaded zone, where more than 1 bit in 100 is wrong: <b data-out="deep">–</b></span>
        <span>bit error probability = <b data-out="ber">–</b></span>
        <span>without fading the link would carry <b data-out="cawgn">–</b> bits per channel use</span>
        <span>with fading, the rate that holds 99 times out of 100 is only <b data-out="cout">–</b> bits</span>
      </figcaption>
    </figure>
  </div>
  <div class="channel" data-channel data-bits="{bits}" aria-label="The course title, Huffman-coded, sent through the fading link">
    <div class="wrap channel-grid">
      <span class="ch-label">X<sup>n</sup></span>
      <div class="ch-row ch-x" data-row="x">{bits}</div>
      <span class="ch-label ch-mid">fading</span>
      <div class="ch-meter"><span data-out="phat">p&#770; = –</span></div>
      <span class="ch-label">Y<sup>n</sup></span>
      <div class="ch-row ch-y" data-row="y">{bits}</div>
    </div>
    <p class="wrap ch-caption">Above: the received SNR of a Rayleigh fading link while the title is sent once, after the receive antennas are combined. X<sup>n</sup>: the course title, Huffman-coded ({len(bits)} bits, {bpc:.2f} bits per character against an entropy of {ent:.2f}). Y<sup>n</sup>: the same bits after QPSK and hard decisions; <span class="flip-key">flipped bits</span> are marked, here and as dots on the curve. The errors come in bursts, in the deep fades. Add antennas: the fades fill up.</p>
  </div>
</header>
<div class="sheet-wrap wrap"><main class="sheet">
  <section class="block" id="sessions" aria-labelledby="sessions-h">
    <div class="block-head"><h2 id="sessions-h">Sessions</h2><p class="block-sub">{esc(C['sessions_note'])}</p></div>
    <div class="parts-key">{key}</div>
    <ol class="lectures">
{chr(10).join(items)}
    </ol>
  </section>
  <section class="block" id="how" aria-labelledby="how-h">
    <div class="block-head"><h2 id="how-h">How the course works</h2></div>
    <ul class="how">{how}</ul>
    <p class="eval"><b>Evaluation.</b> {esc(C['evaluation'])}</p>
    <p class="eval"><b>Prerequisites.</b> {esc(C['prerequisites'])}</p>
    {pres_html}
  </section>
{related_html}
  <section class="block" id="references" aria-labelledby="refs-h"><div class="block-head"><h2 id="refs-h">References</h2></div><ul class="refs">{refs}</ul>{further}</section>
</main></div>
"""
    out += footer(C)
    return out


# ------------------------------------------------------------------ session pages

def build_session(C, s, prev, nxt):
    P = load_content(s)
    title = C["title"]
    code, ent = huffman(s["title"])
    cws = []
    for k, ch in enumerate(s["title"]):
        name = "space" if ch == " " else esc(ch)
        cws.append(f'<span class="cw cw{k % 2}" title="{name} &rarr; {code[ch]}">{code[ch]}</span>')
    nbits = sum(len(code[ch]) for ch in s["title"])
    links = page_links(s, P)
    held = s["kind"] == "lecture" and notes_held(s["id"])
    notes = ""
    if P.get("notes_html") and not held:
        with open(os.path.join(SRC, P["notes_html"]), encoding="utf-8") as f:
            notes = f.read()
    extra = ""
    bodies = notes + "".join(e["body"] for e in P.get("exercises", []))
    for w in sorted(set(re.findall(r'data-widget="([\w-]+)"', bodies))):
        if os.path.exists(os.path.join(SRC, "assets", "widgets", w + ".css")):
            extra += f'<link rel="stylesheet" href="assets/widgets/{w}.css">\n'
        extra += f'<script defer src="assets/widgets/{w}.js"></script>\n'
    jump = "".join(f'<a href="#{a}">{t}' + (f' <span class="count">{n}</span>' if n else "") + "</a>" for a, t, n in links)
    o = head(f"{s['label']}: {s['title']} · {title}", f"{s['label']} of {title}: " + ", ".join(t.lower() for _, t, _ in links) + ".", math=True, extra=extra)
    o += '<div class="page page-lecture">\n' + logo_bar()
    o += f"""
<header class="lec-hero">
  <div class="wrap">
    <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">&larr; {esc(title)}</a></nav>
    <div class="lecture-box">
      <div class="lb-top"><span>{esc(title)}</span><span>{C['year']}</span></div>
      <h1><span class="lb-n">{esc(s['label'])}:</span> {esc(s['title'])}</h1>
      <div class="lb-bottom"><span class="lb-lect">Lecturer: <a href="{C['lecturer_url']}">{esc(C['lecturer'])}</a></span><span>{esc(s.get('date') or C['parts'][s['part']]['name'])}</span></div>
    </div>
    <div class="huff" data-quiet>
  <p class="huff-bits" aria-hidden="true">{''.join(cws)}</p>
  <p class="huff-cap">The title above, Huffman-coded from its own letter frequencies: {nbits} bits, {nbits/len(s['title']):.2f} bits per character (entropy {ent:.2f}). Alternate shading separates the codewords.</p>
</div>
    <nav class="jump" aria-label="On this page" data-quiet>{jump}</nav>
  </div>
</header>
<div class="sheet-wrap wrap"><main class="sheet">
"""
    start = len(o)
    if P.get("summary") or P.get("files"):
        o += '<section class="block" id="notes" aria-labelledby="notes-h">\n'
        o += f'  <div class="block-head"><h2 id="notes-h">{"Lecture notes" if s["kind"] == "lecture" else "Material"}</h2></div>\n'
        if P.get("summary"):
            o += '  <div class="summary cn-summary"><h3 class="minor">' + P.get("summary_title", "Summary") + '</h3><ul class="tex-list">' + "".join(f"<li>{x}</li>" for x in P["summary"]) + "</ul></div>\n"
        if P.get("files"):
            btns = []
            for f in P["files"]:
                m = re.fullmatch(r"files/(lecture-\d+)-notes\.pdf", f["path"])
                if m and notes_held(m.group(1)):
                    continue
                fp = os.path.join(SRC, f["path"])
                ext = os.path.splitext(fp)[1].lstrip(".").upper()
                kind = {"IPYNB": "NB"}.get(ext, ext)
                btns.append(f'<a class="file-btn" href="{f["path"]}"><span class="file-kind">{kind}</span><span class="file-name">{esc(f["name"])}</span><span class="file-size">{kb(fp)}</span></a>')
            for l in P.get("links", []):
                btns.append(f'<a class="file-btn" href="{l["url"]}"><span class="file-kind">WEB</span><span class="file-name">{esc(l["name"])}</span><span class="file-size">page</span></a>')
            if btns:
                o += '  <div class="files">' + "".join(btns) + "</div>\n"
        if held and P.get("notes_html"):
            o += '  <p class="hint">The notes of this lecture will be posted here later.</p>\n'
        if P.get("contents") and notes:
            o += '  <h3 class="minor">Contents</h3><ol class="outline outline-links">' + "".join(
                f'<li class="o-l1"><span class="o-num">{n}</span> <a href="#cn-{n.replace(".", "-")}">{t}</a></li>' for n, t in P["contents"]) + "</ol>\n"
        elif P.get("contents"):
            o += '  <h3 class="minor">Contents</h3><ol class="outline">' + "".join(f'<li class="o-l1"><span class="o-num">{n}</span> {t}</li>' for n, t in P["contents"]) + "</ol>\n"
        if notes and P.get("draft"):
            o += ('  <p class="draft-note"><b>Beyond the slides.</b> The text marked with <span class="added-key">an orange bar</span> '
                  'is not on the slides: derivations, proofs, worked solutions and further explanations written for these notes.</p>\n')
        if notes:
            o += f'  <div class="cnotes{" show-added" if P.get("draft") else ""}">' + notes + "</div>\n"
        o += "</section>\n"
    if P.get("quiz"):
        Q = P["quiz"]; n = len(Q)
        o += f"""<section class="block" id="quiz" aria-labelledby="quiz-h">
  <div class="block-head"><h2 id="quiz-h">Quiz</h2><p class="block-sub">{n} questions &middot; one correct answer each</p></div>
  <p class="hint">Pick an answer to check it. Your answers are kept in this browser only.</p>
  <noscript><p class="hint">Turn on JavaScript to check your answers.</p></noscript>
  <div class="scoreboard" data-board>
    <div class="score-bits" data-score-bits></div>
    <p class="score-text" data-score-text>0 of {n} answered</p>
    <button type="button" class="btn-quiet" data-reset>Start again</button>
  </div>
  <ol class="quiz" data-quiz="{s['id']}">
"""
        for k, q in enumerate(Q, 1):
            key = hashlib.sha1(f"{s['id']}:{q['q']}".encode()).hexdigest()[:8]
            check = ",".join(fnv1a(f"{key}:{L}") for L in q["key"])
            opts = "".join(f'<button type="button" class="opt" data-letter="{L}"><span class="opt-letter">{L}</span><span class="opt-text">{t}</span></button>'
                           for L, t in zip("ABCDEFGH", q["opts"]))
            o += f"""<li class="q" id="q{k}" data-key="{key}" data-check="{check}">
  <div class="q-num" aria-hidden="true">Q{k}</div>
  <div class="q-body">
    <div class="q-stem"><p>{q['q']}</p></div>
    <div class="q-opts" role="group" aria-label="Answers to question {k}">{opts}</div>
    <p class="q-feedback" aria-live="polite"></p>
  </div>
</li>
"""
        o += "  </ol>\n</section>\n"
    if P.get("exercises"):
        E = P["exercises"]
        # "solutions_after" in course.json (ISO time with offset): until then the solutions are
        # base64 in the page and site.js keeps their buttons shut; they open by themselves at that time.
        lock = s.get("solutions_after")
        locked = False
        if lock:
            t_open = datetime.datetime.fromisoformat(lock)
            locked = datetime.datetime.now(datetime.timezone.utc) < t_open
            when = f"{t_open.day} {t_open.strftime('%B')} at {t_open:%H:%M}"
        o += f'<section class="block" id="exercises" aria-labelledby="exo-h">\n  <div class="block-head"><h2 id="exo-h">Exercises</h2><p class="block-sub">{len(E)} problems</p></div>\n  <ol class="problems">\n'
        for k, e in enumerate(E, 1):
            sol = ""
            if e.get("solution") and locked:
                enc = base64.b64encode(e["solution"].encode()).decode()
                sol = (f'\n  <details class="solution locked" data-after="{lock}"><summary>Solution <span class="sol-when">opens after the session, on {when}</span></summary>'
                       f'<div class="solution-body" data-enc="{enc}"></div></details>')
            elif e.get("solution"):
                sol = f'\n  <details class="solution"><summary>Solution</summary><div class="solution-body">{e["solution"]}</div></details>'
            o += f"""<li class="problem" id="p{k}">
  <h3 class="p-head"><span class="p-num">Problem {k}</span> <span class="p-title">{e['title']}</span></h3>
  <div class="p-body">{e['body']}</div>{sol}
</li>
"""
        o += "  </ol>\n</section>\n"
    REFS.update(re.findall(r"\b(?:files|figures)/[\w.%-]+", o + "".join(e.get("solution", "") for e in P.get("exercises", []))))
    gated = opening(s)
    if gated:
        o = o[:start] + gate(o[start:], *gated)
    pv = f'<a href="{prev["id"]}.html"><span class="dir">&larr; {esc(prev["label"])}</span><span class="ttl">{esc(prev["title"])}</span></a>' if prev else "<span></span>"
    nx = f'<a class="next" href="{nxt["id"]}.html"><span class="dir">{esc(nxt["label"])} &rarr;</span><span class="ttl">{esc(nxt["title"])}</span></a>' if nxt else ""
    if prev or nxt:
        o += f'<nav class="pager" aria-label="Other sessions">{pv}{nx}</nav>\n'
    o += "</main></div>\n" + footer(C)
    return o


def main():
    global VISITS_SITE
    with open(os.path.join(SRC, "course.json"), encoding="utf-8") as f:
        C = json.load(f)
    VISITS_SITE = C.get("visits_site")
    RELEASED.update(C.get("notes_released", []))
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(os.path.join(OUT, "assets"))
    for name in os.listdir(os.path.join(SRC, "assets")):
        src = os.path.join(SRC, "assets", name)
        if os.path.isdir(src):
            shutil.copytree(src, os.path.join(OUT, "assets", name))
        else:
            shutil.copy2(src, os.path.join(OUT, "assets", name))
    with open(os.path.join(OUT, "assets", "favicon.svg"), "w") as f:
        f.write(FAVICON)
    open(os.path.join(OUT, ".nojekyll"), "w").close()
    with open(os.path.join(OUT, "index.html"), "w", encoding="utf-8") as f:
        f.write(build_index(C))
    online = [s for s in C["sessions"] if has_page(s)]
    for i, s in enumerate(online):
        prev = online[i - 1] if i > 0 else None
        nxt = online[i + 1] if i + 1 < len(online) else None
        with open(os.path.join(OUT, s["id"] + ".html"), "w", encoding="utf-8") as f:
            f.write(build_session(C, s, prev, nxt))
    # only the files and figures that the pages link to (so the notes held back stay out of docs/)
    for sub in ("files", "figures"):
        d = os.path.join(SRC, sub)
        names = [n for n in sorted(os.listdir(d)) if f"{sub}/{n}" in REFS] if os.path.isdir(d) else []
        if names:
            os.makedirs(os.path.join(OUT, sub))
        for n in names:
            shutil.copy2(os.path.join(d, n), os.path.join(OUT, sub, n))
    print("built %s/: index.html +" % os.path.basename(OUT), ", ".join(s["id"] + ".html" for s in online) or "no session page")
    held = [s["id"] for s in C["sessions"] if s["kind"] == "lecture" and notes_held(s["id"])]
    if held:
        print("notes held back:", ", ".join(held))


if __name__ == "__main__":
    main()
