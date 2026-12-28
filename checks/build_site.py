"""Build the student website (docs/index.html, served by GitHub Pages) from the Markdown files.

Teacher use only:   python -m pip install markdown   then   python checks/build_site.py
The result is one self-contained HTML page: unit menu, rendered maths (KaTeX),
diagrams (Mermaid), show/hide answers, phone friendly. The .py files are not shown.
"""
import html
import json
import pathlib
import re
import unicodedata

import sys

import markdown

sys.path.insert(0, str(pathlib.Path(__file__).parent))
import figures  # noqa: E402

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "docs" / "index.html"

UNITS = [
    ("01-introduction", "Introduction and data warehousing"),
    ("02-data-preprocessing", "Data preprocessing"),
    ("03-association-rules", "Association rules and distances"),
    ("04-classification", "Classification and prediction"),
    ("05-cluster-analysis", "Cluster analysis"),
    ("06-text-time-series-stream-graph", "Text, time series, streams, graphs"),
    ("07-web-mining", "Web mining and privacy"),
    ("08-big-data", "Big data and Hadoop"),
]
PYQ = [
    ("README.md", "pyq", "Past papers: index"),
    ("2024_MAKAUT_PEC-IT602B.md", "pyq-2024", "MAKAUT PEC-IT602B, 2024"),
    ("2013-14_WBUT_CS-704C.md", "pyq-2013", "WBUT CS-704C, 2013-14"),
    ("2016-17_GCECT_PE-IT-701A.md", "pyq-2016", "GCECT PE(IT)701A, 2016-17"),
    ("2011_WBUT_IT_DWDM.md", "pyq-2011", "WBUT IT DWDM, 2011"),
    ("2009-2011_WBUT_IT-802A.md", "pyq-802a", "WBUT IT-802A, 2009-2011"),
]

# document key for every Markdown file
DOCS = {}
for i, (folder, title) in enumerate(UNITS, 1):
    DOCS[f"units/{folder}/README.md"] = (f"u{i}", f"Unit {i}: {title}", "Tutorial")
    DOCS[f"units/{folder}/questions.md"] = (f"q{i}", f"Unit {i}: {title}", "Practice")
for fname, key, title in PYQ:
    DOCS[f"pyq/{fname}"] = (key, title, "Past paper")
DOCS["CHEATSHEET.md"] = ("cheat", "One-page cheat sheet", "Revision")


def ascii_id(text):
    """Page anchors must be plain ASCII letters, digits and hyphens."""
    t = unicodedata.normalize("NFKD", text).encode("ascii", "ignore").decode()
    return re.sub(r"[^a-z0-9-]", "", t)


def gh_slug(text):
    t = re.sub(r"<[^>]+>", "", text).strip().lower()
    t = re.sub(r"[^\w\- ]", "", t)
    return ascii_id(t.replace(" ", "-"))


MATH = re.compile(r"\$\$.+?\$\$|\$[^\s$][^$\n]*?\$", re.S)


LIST_LINE = re.compile(r"^\s*(?:[-*+]|\d+[.)])\s+")


def blank_before_lists(text):
    """GitHub starts a list right after a paragraph line; python-markdown needs a blank line."""
    out, fence = [], False
    for line in text.split("\n"):
        if line.lstrip().startswith("```"):
            fence = not fence
        elif (not fence and LIST_LINE.match(line) and out and out[-1].strip()
              and not LIST_LINE.match(out[-1]) and not out[-1].startswith((" ", "\t", "|", ">"))):
            out.append("")
        out.append(line)
    return "\n".join(out)


def md2html(text, prefix):
    """Markdown -> HTML with maths kept intact for KaTeX."""
    text = blank_before_lists(text)
    text = re.sub(r"^<!-- fig:(\w+) -->$", lambda m: f"\n\nFIGX{m.group(1)}X\n\n", text, flags=re.M)
    store = []

    def keep(m):
        store.append(m.group(0))
        return f"MATHX{len(store) - 1}X"

    # protect code first so $ inside code stays literal
    parts = re.split(r"(```.*?```|`[^`\n]+`)", text, flags=re.S)
    text = "".join(p if p.startswith("`") else MATH.sub(keep, p) for p in parts)
    md = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc", "sane_lists"],
        extension_configs={"toc": {"slugify": lambda v, s: f"{prefix}-{gh_slug(v)}"}},
    )
    out = md.convert(text)
    out = re.sub(r"MATHX(\d+)X", lambda m: html.escape(store[int(m.group(1))], quote=False), out)
    out = re.sub(r'<pre><code class="language-mermaid">(.*?)</code></pre>',
                 r'<div class="mermaid">\1</div>', out, flags=re.S)
    out = re.sub(r"<p>FIGX(\w+)X</p>", lambda m: figures.figure_html(m.group(1)), out)
    out = re.sub(r"<table>", '<div class="scroll"><table>', out)
    out = re.sub(r"</table>", "</table></div>", out)
    return out


def inline(text, prefix):
    h = md2html(text, prefix).strip()
    return re.sub(r"^<p>(.*)</p>$", r"\1", h, flags=re.S)


def practice_to_html(text, prefix):
    """Turn a questions.md file into HTML where every answer is folded away."""
    out = []
    sections = re.split(r"(?m)^(## .*)$", text)
    out.append(md2html(sections[0], prefix))
    for i in range(1, len(sections), 2):
        head, body = sections[i], sections[i + 1]
        out.append(md2html(head, prefix))
        if head.startswith("## A."):
            out.append(mcq_html(body, prefix))
        else:
            out.append(qa_html(body, prefix))
    return "\n".join(out)


def mcq_html(body, prefix):
    lines = body.strip("\n").split("\n")
    items, cur = [], None
    for ln in lines:
        m = re.match(r"^(\d+)\. (.*)$", ln)
        if m:
            cur = [m.group(2)]
            items.append(cur)
        elif cur is not None and ln.strip():
            cur.append(ln.strip())
    rows = []
    for it in items:
        full = " ".join(it)
        if "**Answer" in full:
            q, a = full.split("**Answer", 1)
            a = "**Answer" + a
        elif " — **" in full:
            k = full.rindex(" — **")
            q, a = full[:k], full[k + 3:]
        else:
            q, a = full, ""
        ans = f'<details><summary>Answer</summary><div>{inline(a, prefix)}</div></details>' if a else ""
        rows.append(f"<li><div>{inline(q, prefix)}</div>{ans}</li>")
    return '<ol class="mcq">' + "".join(rows) + "</ol>"


def qa_html(body, prefix):
    chunks = re.split(r"(?m)^(?=\*\*[QP]\d)", body)
    out = []
    for ch in chunks:
        if not ch.strip():
            continue
        if not ch.startswith("**"):
            out.append(md2html(ch, prefix))
            continue
        end = ch.index("**", 2)
        q, rest = ch[2:end], ch[end + 2:].strip()
        qh = f'<p class="q"><strong>{inline(q, prefix)}</strong></p>'
        if rest:
            qh += f'<details><summary>Show answer</summary><div>{md2html(rest, prefix)}</div></details>'
        out.append(qh)
    return "\n".join(out)


def fix_links(h, src):
    base = (ROOT / src).parent

    def rep(m):
        href = m.group(1)
        if href.startswith(("http://", "https://")):
            return f'href="{href}" target="_blank" rel="noopener"'
        path, _, frag = href.partition("#")
        if path:
            rel = (base / path).resolve().relative_to(ROOT).as_posix()
        else:
            rel = src
        if rel not in DOCS:
            return 'href="#home"'
        key = DOCS[rel][0]
        return f'href="#{key}-{ascii_id(frag)}"' if frag else f'href="#{key}"'

    return re.sub(r'href="([^"]+)"', rep, h)


def build():
    sections, nav = [], []
    for src, (key, title, kind) in DOCS.items():
        text = (ROOT / src).read_text(encoding="utf-8")
        text = re.sub(r"\n➡️ Practice: \[questions.md\]\(questions.md\)\n?", "\n", text)
        if src.endswith("questions.md"):
            body = practice_to_html(text, key)
        else:
            body = md2html(text, key)
        body = fix_links(body, src)
        tabs = ""
        if key[0] in "uq" and key[1:].isdigit():
            n = key[1:]
            tabs = (f'<div class="tabs"><a href="#u{n}" class="{"on" if key[0]=="u" else ""}">Tutorial</a>'
                    f'<a href="#q{n}" class="{"on" if key[0]=="q" else ""}">Practice and answers</a>'
                    + ('<button type="button" class="all" data-open="0">Show all answers</button>' if key[0] == "q" else "")
                    + f'<button type="button" class="done" data-unit="{n}">Mark unit as revised</button></div>')
        prev_next = ""
        if key[0] in "uq" and key[1:].isdigit():
            n = int(key[1:])
            p = f'<a href="#u{n-1}">← Unit {n-1}</a>' if n > 1 else '<a href="#home">← Home</a>'
            nx = f'<a href="#u{n+1}">Unit {n+1} →</a>' if n < 8 else '<a href="#pyq">Past papers →</a>'
            prev_next = f'<nav class="pn">{p}{nx}</nav>'
        sections.append(f'<section id="{key}" data-kind="{html.escape(kind)}" hidden>{tabs}<article>{body}</article>{prev_next}</section>')
    unit_links = "".join(f'<a href="#u{i}" data-u="{i}"><span>{i}</span>{t}</a>' for i, (_, t) in enumerate(UNITS, 1))
    pyq_links = "".join(f'<a href="#{k}">{t}</a>' for _, k, t in PYQ)
    page = TEMPLATE.replace("%%SECTIONS%%", "\n".join(sections)).replace("%%UNITS%%", unit_links).replace("%%PYQ%%", pyq_links).replace("%%FIGCSS%%", (ROOT / "checks" / "figures.css").read_text(encoding="utf-8"))
    OUT.parent.mkdir(exist_ok=True)
    OUT.write_text(page, encoding="utf-8")
    print("wrote", OUT, round(len(page) / 1024), "KB,", len(DOCS), "documents")


TEMPLATE = (ROOT / "checks" / "site_template.html").read_text(encoding="utf-8")

if __name__ == "__main__":
    build()
