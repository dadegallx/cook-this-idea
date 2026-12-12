#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.11"
# dependencies = ["markdown-it-py>=3,<4"]
# ///
"""Render a markdown page (spec, plan, decision record, state) as one HTML page.

The markdown is the source; the page is only a render. No template: the page is
styled by the shape of the markdown.

  first heading + first paragraph   title and lede
  ## heading                        a section, listed in the contents bar
  section with 2+ ### headings      a grid of cards, one per ### heading, when each
                                    is short (no table or code, about 90 words);
                                    otherwise plain subsections
  --- front matter ---              left out; its title: is used if there's no heading
  no heading at all                 the file name becomes the title
  list where every item opens bold  a ruled grid: the bold words, then the rest
  2+ paragraphs that open bold      the same ruled grid
  numbered list                     numbered rows
  table                             a ruled table that scrolls sideways
  ```mermaid                        a picture, drawn in the browser
  > quote                           a callout
  - [ ] / - [x]                     open and done items
  ![what it shows](shot.png)        a picture from a file beside the markdown, carried
                                    inside the page, so it shows wherever the page goes;
                                    a .mp4, .mov or .webm becomes a short looping video

Usage: render.py page.md [more.md ...] [-o page.html]
Several files become one page, in the order given.
"""
import base64
import html
import mimetypes
from string import Template
import re
import sys
from pathlib import Path

from markdown_it import MarkdownIt

md = MarkdownIt("commonmark").enable("table").enable("strikethrough")

_fence = md.renderer.rules.get("fence")


def fence(tokens, idx, options, env):
    """A ```mermaid block becomes a picture on the page; other code stays code."""
    tok = tokens[idx]
    if tok.info.strip() == "mermaid":
        return f'<pre class="mermaid">{html.escape(tok.content)}</pre>'
    return _fence(tokens, idx, options, env) if _fence else md.renderer.renderToken(tokens, idx, options, env)


md.renderer.rules["fence"] = fence

MERMAID = """<script type="module">
import mermaid from "https://cdn.jsdelivr.net/npm/mermaid@11/dist/mermaid.esm.min.mjs";
const dark = document.documentElement.dataset.theme === "dark" || matchMedia("(prefers-color-scheme: dark)").matches;
mermaid.initialize({startOnLoad: true, theme: dark ? "dark" : "neutral", fontFamily: "inherit"});
</script>"""


def blocks(tokens):
    """Split a flat token stream into top-level blocks."""
    out, i = [], 0
    while i < len(tokens):
        t, j = tokens[i], i
        if t.nesting == 1:
            depth = 1
            while depth:
                j += 1
                depth += tokens[j].nesting
        out.append(tokens[i : j + 1])
        i = j + 1
    return out


def render(toks):
    return md.renderer.render(toks, md.options, {})


def inline(children):
    return md.renderer.renderInline(children, md.options, {})


def slug(text, seen):
    s = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-") or "section"
    base, n = s, 2
    while s in seen:
        s, n = f"{base}-{n}", n + 1
    seen.add(s)
    return s


def items(block):
    """The list items of a list block, each as its own token slice."""
    return blocks(block[1:-1])


def bold_led(block):
    if block[0].type != "bullet_list_open":
        return False
    for it in items(block):
        para = it[1:-1]
        if len(para) < 2 or para[0].type != "paragraph_open":
            return False
        kids = [c for c in para[1].children or [] if not (c.type == "text" and not c.content)]
        if not kids or kids[0].type != "strong_open":
            return False
    return True


def bold_para(block):
    if block[0].type != "paragraph_open":
        return False
    kids = [c for c in block[1].children or [] if not (c.type == "text" and not c.content)]
    return bool(kids) and kids[0].type == "strong_open"


def rule_row(kids, more=""):
    kids = [c for c in kids if not (c.type == "text" and not c.content)]
    end = next(k for k, c in enumerate(kids) if c.type == "strong_close")
    term = inline(kids[1:end]).rstrip(" .:")
    rest = inline(kids[end + 1 :]).lstrip(" .:–—-")
    return f'<div class="rule"><dt>{term}</dt><dd>{rest}{more}</dd></div>'


def blocks_html(bs):
    """Render blocks; a run of 2+ paragraphs that open in bold becomes a ruled grid."""
    out, run = [], []
    for b in bs + [None]:
        if b is not None and bold_para(b):
            run.append(b)
            continue
        if len(run) >= 2:
            out.append(f'<dl class="rules">{"".join(rule_row(r[1].children) for r in run)}</dl>')
        else:
            out += [render_block(r) for r in run]
        run = []
        if b is not None:
            out.append(render_block(b))
    return "".join(out)


def task_list(block):
    if block[0].type != "bullet_list_open":
        return False
    return all(
        len(it) > 2 and it[2].type == "inline" and re.match(r"^\[( |x|X)\] ", it[2].content)
        for it in items(block)
    )


def render_block(b):
    kind = b[0].type
    if kind == "table_open":
        return f'<div class="scroll">{render(b)}</div>'
    if kind == "blockquote_open":
        return f'<aside class="callout">{render(b[1:-1])}</aside>'
    if kind == "ordered_list_open":
        return render(b).replace("<ol", '<ol class="steps"', 1)
    if bold_led(b):
        rows = []
        for it in items(b):
            body = it[1:-1]
            rows.append(rule_row(body[1].children, render(body[3:])))
        return f'<dl class="rules">{"".join(rows)}</dl>'
    if task_list(b):
        rows = []
        for it in items(b):
            body = it[1:-1]
            done = body[1].content[1] in "xX"
            body[1].children = body[1].children[:]
            first = body[1].children[0]
            first.content = first.content[4:]
            rows.append(f'<li class="{"done" if done else "open"}">{inline(body[1].children)}{render(body[3:])}</li>')
        return f'<ul class="tasks">{"".join(rows)}</ul>'
    return render(b)


def short(bs):
    """Short enough to sit in a card: no tables, code or deeper headings, about 90 words."""
    if any(b[0].type in ("table_open", "fence", "code_block", "heading_open") for b in bs):
        return False
    return sum(len(t.content.split()) for b in bs for t in b if t.type == "inline") <= 90


def section_body(bs):
    """Body of one ## section: a card grid if it has 2+ ### headings."""
    h3 = [k for k, b in enumerate(bs) if b[0].type == "heading_open" and b[0].tag == "h3"]
    if len(h3) < 2:
        return blocks_html(bs)
    pre = blocks_html(bs[: h3[0]])
    chunks = [bs[k + 1 : (h3[n + 1] if n + 1 < len(h3) else len(bs))] for n, k in enumerate(h3)]
    if not all(short(c) for c in chunks):
        return pre + "".join(f"<h3>{inline(bs[k][1].children)}</h3>" + blocks_html(c) for k, c in zip(h3, chunks))
    cards = []
    for n, k in enumerate(h3):
        stop = h3[n + 1] if n + 1 < len(h3) else len(bs)
        title = inline(bs[k][1].children)
        body = blocks_html(bs[k + 1 : stop])
        cards.append(f'<article class="card"><h3>{title}</h3>{body}</article>')
    return f'{pre}<div class="cards">{"".join(cards)}</div>'


FRONT = re.compile(r"\A---\n(.*?)\n---\n", re.S)
MEDIA = re.compile(r"!\[([^\]]*)\]\(([^)\s]+)\)")
VIDEO = {".mp4": "video/mp4", ".mov": "video/mp4", ".webm": "video/webm"}


def carry_media(text, here):
    """Put each local picture or clip inside the page, so the page needs no files beside it."""

    def one(m):
        alt, src = m.group(1), m.group(2)
        f = here / src
        if re.match(r"[a-z]+:", src) or not f.is_file():
            return m.group(0)
        kind = VIDEO.get(f.suffix.lower()) or mimetypes.guess_type(f.name)[0] or "application/octet-stream"
        data = f"data:{kind};base64,{base64.b64encode(f.read_bytes()).decode()}"
        if f.suffix.lower() in VIDEO:
            return f'<video src="{data}" title="{html.escape(alt)}" autoplay muted loop playsinline controls></video>'
        return f"![{alt}]({data})"

    return MEDIA.sub(one, text)


def page(texts, look="pass", name="Untitled"):
    bs, title, lede = [], name, ""
    for t in texts:
        m = FRONT.match(t)
        if m:
            t = t[m.end() :]
            got = re.search(r"^title:\s*(.+)$", m.group(1), re.M)
            title = html.escape(got.group(1).strip().strip("'\"")) if got and title == name else title
        bs += blocks(md.parse(t))
    if bs and bs[0][0].type == "heading_open":
        title = inline(bs.pop(0)[1].children)
        if bs and bs[0][0].type == "paragraph_open" and not bold_para(bs[0]):
            lede = inline(bs.pop(0)[1].children)
    intro, sections, cur = [], [], None
    for b in bs:
        if b[0].type == "heading_open" and b[0].tag in ("h1", "h2"):
            cur = [b[1], []]
            sections.append(cur)
        elif cur is None:
            intro.append(b)
        else:
            cur[1].append(b)
    seen, nav, body = set(), [], []
    for n, (head, content) in enumerate(sections, 1):
        name = inline(head.children)
        sid = slug(head.content, seen)
        nav.append(f'<a href="#{sid}">{name}</a>')
        body.append(f'<section id="{sid}"><h2 data-n="{n}">{name}</h2>{section_body(content)}</section>')
    plain_title = re.sub(r"<[^>]+>", "", title)
    navbar = f'<nav class="toc">{"".join(nav)}</nav>' if len(nav) > 1 else ""
    fonts, css = LOOKS[look]
    return Template(TEMPLATE).substitute(
        look=look,
        fonts=fonts,
        base=BASE,
        css=css,
        title=html.escape(html.unescape(plain_title)),
        h1=title,
        lede=f'<p class="lede">{lede}</p>' if lede else "",
        intro=section_body(intro),
        nav=navbar,
        body="".join(body) + (MERMAID if 'class="mermaid"' in "".join(body) + section_body(intro) else ""),
    )




# Shared by every look: layout mechanics only, no colour or type.
BASE = """
*{box-sizing:border-box;min-width:0}
html{scroll-padding-top:80px}
body{margin:0;overflow-x:clip;-webkit-text-size-adjust:100%}
img,video{max-width:100%}
p{margin:0 0 12px}
section>h3{margin-top:26px}
.scroll{overflow-x:auto;margin:10px 0 20px}
table{border-collapse:collapse;width:100%}
th,td{text-align:left;vertical-align:top}
pre{overflow-x:auto}
code{overflow-wrap:anywhere}
pre code{overflow-wrap:normal}
.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,250px),1fr))}
.card>:last-child,.callout>:last-child,.rule dd>:last-child{margin-bottom:0}
.rules{margin:10px 0 20px;display:grid;grid-template-columns:fit-content(14em) minmax(0,1fr);column-gap:24px}
.rule{grid-column:1/-1;display:grid;grid-template-columns:subgrid;row-gap:4px}
.rule dd{margin:0}
.steps,.tasks{list-style:none;padding:0;margin:10px 0 20px}
.steps>li,.tasks>li{position:relative}
.steps>li::before{content:counter(list-item);position:absolute;left:0;font-variant-numeric:tabular-nums}
.steps>li>p{margin:0}
.tasks>li::before{content:"";position:absolute;left:0}
.toc a{text-decoration:none}
@media(max-width:600px){.rules{grid-template-columns:1fr}.toc{flex-wrap:nowrap!important;overflow-x:auto;scrollbar-width:none}.toc a{flex:none}}
"""

LOOKS = {}

# The pass: the kitchen's own world. Each section is a ticket on the rail, on a steel counter.
LOOKS["pass"] = (
    "family=IBM+Plex+Mono:wght@500;600&family=IBM+Plex+Sans:wght@400;500;600",
    """
/* VOICE the kitchen pass at service: brisk, readable at arm's length
   IDEA order tickets clipped to the rail above a steel counter
   PICTURE every section a paper ticket with torn edges; contents as the rail of tickets
   COLOUR brushed steel ground, white ticket paper, black ink, ticket red
   TYPE IBM Plex Mono for headings and numbers, Plex Sans for text
   LAYOUT a steel rail of tabs on top, tickets in one column under it */
:root{color-scheme:light dark;--bg:light-dark(#c9cdd0,#1b1d1f);--steel:light-dark(#b9bec2,#26292c);--paper:light-dark(#fffefb,#2b2e31);--ink:light-dark(#141414,#ecebe6);--mute:light-dark(#5b5e61,#a3a6a8);--rule:light-dark(#d9d6cf,#41454a);--red:light-dark(#d7261e,#ff6b5f)}
body{background:var(--bg) linear-gradient(90deg,transparent,color-mix(in srgb,#fff 10%,transparent) 50%,transparent);color:var(--ink);font:16px/1.6 "IBM Plex Sans",system-ui,sans-serif}
.page{max-width:860px;margin:0 auto;padding:clamp(24px,5vw,56px) max(4vw,12px) 96px}
.intro,section{background:var(--paper);padding:clamp(22px,4vw,40px) clamp(18px,4vw,44px);box-shadow:0 2px 0 color-mix(in srgb,var(--ink) 12%,transparent);--edge:radial-gradient(circle at 8px 0,transparent 7px,#000 7.5px) 0 0/16px 100%;-webkit-mask:var(--edge);mask:var(--edge)}
.intro{border-top:10px solid var(--red)}
h1{font:600 clamp(28px,4.6vw,44px)/1.08 "IBM Plex Mono",monospace;letter-spacing:-.03em;margin:0 0 14px;text-wrap:balance}
.lede{font-size:clamp(17px,2vw,19px);margin:0 0 18px}
h2{font:600 21px/1.2 "IBM Plex Mono",monospace;letter-spacing:-.02em;margin:0 0 18px;padding-bottom:12px;border-bottom:2px dashed var(--rule);display:flex;gap:12px;align-items:baseline}
h2::before{content:attr(data-n);color:var(--red)}
h3{font:600 15px/1.3 "IBM Plex Mono",monospace;margin:0 0 8px}
section{margin-top:22px}
a{color:var(--red)}
code{font:.88em "IBM Plex Mono",monospace;background:color-mix(in srgb,var(--ink) 7%,transparent);padding:1px 5px}
.toc{position:sticky;top:0;z-index:2;display:flex;gap:8px;overflow-x:auto;padding:12px 2px 14px;margin:18px 0 0;background:var(--steel);border-radius:0 0 6px 6px;box-shadow:inset 0 3px 0 color-mix(in srgb,var(--ink) 25%,transparent);scrollbar-width:none}
.toc a{flex:none;font:500 13.5px "IBM Plex Mono",monospace;color:var(--ink);background:var(--paper);padding:8px 12px 10px;border-top:3px solid var(--red);white-space:nowrap}
.toc a:hover{background:var(--ink);color:var(--paper)}
.cards{gap:12px;margin-top:12px}
.card{border:1.5px dashed var(--mute);padding:16px 18px}
.rules{border-top:2px solid var(--ink)}
.rule{padding:10px 0;border-bottom:1px dashed var(--rule)}
.rule dt{font:600 14.5px/1.6 "IBM Plex Mono",monospace}
.steps>li{padding:9px 0 9px 44px;border-bottom:1px dashed var(--rule)}
.steps>li::before{top:9px;font:600 15px "IBM Plex Mono",monospace;color:var(--red)}
.tasks>li{padding:8px 0 8px 32px;border-bottom:1px dashed var(--rule)}
.tasks>li::before{top:13px;width:16px;height:16px;border:2px solid var(--ink)}
.tasks>li.done{color:var(--mute);text-decoration:line-through}
.tasks>li.done::before{background:var(--ink)}
.callout{border:2.5px solid var(--red);color:var(--red);padding:14px 18px;margin:16px 0 22px;font-weight:600;transform:rotate(-.6deg)}
.callout strong{color:inherit}
table{font-size:14.5px}
th,td{padding:9px 14px 9px 0;border-bottom:1px dashed var(--rule)}
thead th{font:600 13.5px "IBM Plex Mono",monospace;border-bottom:2px solid var(--ink)}
@media(prefers-reduced-motion:no-preference){.toc a{transition:background .15s}}
""",
)

TEMPLATE = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>$title</title>
<meta name="claude:search" content="A working document rendered from markdown: a title and summary, a contents bar, then sections of text, cards, ruled lists, numbered steps and tables. Reads like a product spec, plan or decision record.">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link href="https://fonts.googleapis.com/css2?$fonts&display=swap" rel="stylesheet">
<style>$base
:root[data-theme=light]{color-scheme:light}:root[data-theme=dark]{color-scheme:dark}
$css</style></head>
<body class="look-$look"><div class="page">
<header class="intro"><h1>$h1</h1>$lede$intro</header>
$nav
<main class="body">$body</main>
</div></body></html>
"""


def main(argv):
    out, look = None, "pass"
    for flag in ("-o", "--look"):
        if flag in argv:
            k = argv.index(flag)
            val = argv[k + 1]
            argv = argv[:k] + argv[k + 2 :]
            if flag == "-o":
                out = Path(val)
            else:
                look = val
    if not argv or look not in LOOKS:
        sys.exit(__doc__)
    srcs = [Path(a) for a in argv]
    out = out or srcs[0].with_suffix(".html")
    name = srcs[0].stem.replace("-", " ").replace("_", " ").capitalize()
    out.write_text(page([carry_media(s.read_text(), s.parent) for s in srcs], look, name))
    print(out)


if __name__ == "__main__":
    main(sys.argv[1:])
