#!/usr/bin/env python3
"""Build the Second Anthology site into docs/ for GitHub Pages.

Needs pandoc (3.x) and PyYAML. Run from the repository root:  python3 build.py
"""
import html
import os
import re
import shutil
import subprocess
import sys

import yaml

ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")
TEMPLATE = os.path.join(ROOT, "site", "template.html")

# Pandoc reader: the papers write maths in Unicode and use $ for currency and
# ^ and ~ in plain text, so TeX maths, sub- and superscript are switched off.
READER = "markdown-tex_math_dollars-tex_math_single_backslash-subscript-superscript"

# Companion papers and reviews, in reading order: (file stem, label, group).
COMPANIONS = [
    ("measures-that-hold", "G1", "Companion papers"),
    ("what-personhood-verifies", "S1", "Companion papers"),
    ("what-a-bot-is-for", "G2", "Companion papers"),
    ("the-gain-that-shows", "C1", "Companion papers"),
    ("goodhart-asymptotic-review", "Review", "Reviews and reports"),
    ("sybil-identity-review", "Review", "Reviews and reports"),
    ("the-gain-that-shows-coldread", "Report", "Reviews and reports"),
]


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read()


def write(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)


def front_matter(text):
    m = re.match(r"^---\n(.*?)\n---\n", text, re.S)
    meta = yaml.safe_load(m.group(1)) if m else {}
    if "title" not in meta:
        h = re.search(r"^# (.+)$", text, re.M)
        meta["title"] = h.group(1).strip() if h else "Untitled"
    return meta


def esc(s):
    return html.escape(str(s), quote=True)


def pandoc(src_text, extra_vars, toc=True):
    args = ["pandoc", "-f", READER, "-t", "html5", "--template", TEMPLATE,
            "--wrap=none", "--highlight-style=tango"]
    if toc:
        args += ["--toc", "--toc-depth=2"]
    for k, v in extra_vars.items():
        args += ["-V", f"{k}={v}"]
    r = subprocess.run(args, input=src_text, capture_output=True, text=True, encoding="utf-8")
    if r.returncode:
        sys.exit(f"pandoc failed: {r.stderr}")
    return r.stdout


def parse_plan_parts(plan):
    """Return [(part heading, [paper numbers])] from PLAN.md section 4."""
    sec = plan.split("## 4.", 1)[1].split("\n## 5.", 1)[0]
    parts = []
    for block in re.split(r"\n### ", sec)[1:]:
        heading = block.split("\n", 1)[0].strip()
        nums = [int(n) for n in re.findall(r"^(\d+)\. \*\*", block, re.M)]
        if nums:
            parts.append((heading, nums))
    return parts


def page(body, title, depth, active=""):
    """Wrap hand-built HTML in the site chrome (for index and code pages)."""
    up = "../" * depth
    return pandoc("", {"pagetitle": title, "root": up, "active": active,
                       "rawbody": "true"}, toc=False).replace("<!--RAWBODY-->", body)


def code_page_for(folder, rel_up, title):
    """Render a code folder: an index plus one highlighted page per file."""
    src = os.path.join(ROOT, "code", folder)
    dst = os.path.join(OUT, "code", folder)
    os.makedirs(dst, exist_ok=True)
    files = sorted(os.listdir(src), key=lambda f: (not f.endswith(".py"), f))
    items = []
    for f in files:
        shutil.copy(os.path.join(src, f), os.path.join(dst, f))
        lang = {"py": "python", "json": "json"}.get(f.rsplit(".", 1)[-1], "")
        body = read(os.path.join(src, f))
        fence = "`" * 4
        md = f"{fence}{lang}\n{body}\n{fence}\n"
        html_out = pandoc(md, {"pagetitle": f"{folder}/{f}", "root": "../../",
                               "active": "code", "wide": "true",
                               "crumbs": f'<a href="index.html">code/{folder}</a> / {esc(f)} · <a href="{esc(f)}">raw</a>'},
                          toc=False)
        write(os.path.join(dst, f + ".html"), html_out)
        items.append(f'<li><a href="{esc(f)}.html"><code>{esc(f)}</code></a> '
                     f'<span class="muted">· <a href="{esc(f)}">raw</a></span></li>')
    body = (f'<h1><code>code/{esc(folder)}</code></h1>'
            f'<p>Scripts and output for <a href="{rel_up}">{esc(title)}</a>. '
            f'Each script runs with plain Python 3 and reproduces <code>output.txt</code>.</p>'
            f'<ul class="files">{"".join(items)}</ul>')
    write(os.path.join(dst, "index.html"), page(body, f"code/{folder}", 2, "code"))


def main():
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    shutil.copy(os.path.join(ROOT, "site", "style.css"), os.path.join(OUT, "style.css"))
    write(os.path.join(OUT, ".nojekyll"), "")

    code_dirs = sorted(os.listdir(os.path.join(ROOT, "code")))
    by_num = {int(d[:2]): d for d in code_dirs if d[:2].isdigit()}

    # Papers 1–40
    papers = {}
    paper_files = sorted(f for f in os.listdir(os.path.join(ROOT, "papers")) if f.endswith(".md"))
    for f in paper_files:
        n = int(f[:2])
        text = read(os.path.join(ROOT, "papers", f))
        meta = front_matter(text)
        slug = f[:-3]
        papers[n] = dict(meta, slug=slug, file=f)
    for i, n in enumerate(sorted(papers)):
        p = papers[n]
        prev_n = sorted(papers)[i - 1] if i else None
        next_n = sorted(papers)[i + 1] if i + 1 < len(papers) else None
        links = []
        if n in by_num:
            links.append(f'<a href="../code/{by_num[n]}/index.html">Code and output</a>')
        links.append(f'<a href="https://github.com/{{REPO}}/blob/main/papers/{p["file"]}">Markdown source</a>')
        pager = ""
        if prev_n:
            pager += f'<a class="prev" href="{papers[prev_n]["slug"]}.html">← {prev_n}. {esc(papers[prev_n]["title"])}</a>'
        if next_n:
            pager += f'<a class="next" href="{papers[next_n]["slug"]}.html">{next_n}. {esc(papers[next_n]["title"])} →</a>'
        out = pandoc(read(os.path.join(ROOT, "papers", p["file"])), {
            "root": "../", "active": "papers", "pagetitle": p["title"],
            "crumbs": f'<a href="../index.html">The Second Anthology</a> / Paper {n} · {esc(p.get("version", ""))}',
            "paperlinks": " · ".join(links), "pager": pager})
        write(os.path.join(OUT, "papers", p["slug"] + ".html"), out)

    # Companion papers and reviews
    comps = []
    for stem, label, group in COMPANIONS:
        path = os.path.join(ROOT, "companions", stem + ".md")
        if not os.path.exists(path):
            continue
        text = read(path)
        meta = front_matter(text)
        links = []
        m = re.search(r"code/([\w-]+)/", str(meta.get("code", "")))
        if m:
            links.append(f'<a href="../code/{m.group(1)}/index.html">Code and output</a>')
        links.append(f'<a href="https://github.com/{{REPO}}/blob/main/companions/{stem}.md">Markdown source</a>')
        out = pandoc(text, {
            "root": "../", "active": "companions", "pagetitle": meta["title"],
            "crumbs": f'<a href="../index.html">The Second Anthology</a> / {esc(label)} · {esc(meta.get("version", meta.get("date", "")))}',
            "paperlinks": " · ".join(links)})
        write(os.path.join(OUT, "companions", stem + ".html"), out)
        comps.append(dict(meta, stem=stem, label=label, group=group,
                          codedir=m.group(1) if m else None))

    # Plan and errata
    for name, title in (("PLAN", "Plan of the series"), ("errata", "Errata")):
        out = pandoc(read(os.path.join(ROOT, name + ".md")), {
            "root": "", "active": name.lower(), "pagetitle": title,
            "crumbs": f'<a href="index.html">The Second Anthology</a> / {title}'})
        write(os.path.join(OUT, name.lower() + ".html"), out)

    # Code pages
    titles_for_code = {by_num[n]: (f"../../papers/{papers[n]['slug']}.html", f"Paper {n}. {papers[n]['title']}")
                       for n in papers if n in by_num}
    for c in comps:
        if c["codedir"] and c["codedir"] not in titles_for_code:
            titles_for_code[c["codedir"]] = (f"../../companions/{c['stem']}.html", f"{c['label']}. {c['title']}")
    code_items = []
    for d in code_dirs:
        url, t = titles_for_code.get(d, ("../../index.html", d))
        code_page_for(d, url, t)
        code_items.append(f'<li><a href="{esc(d)}/index.html"><code>{esc(d)}</code></a> '
                          f'<span class="muted">· {esc(t)}</span></li>')
    write(os.path.join(OUT, "code", "index.html"),
          page(f'<h1>Code</h1><p>Every computation in the series is a short Python script '
               f'whose printed output is kept beside it, so any number in a paper can be rerun.</p>'
               f'<ul class="files">{"".join(code_items)}</ul>', "Code", 1, "code"))

    # Index
    plan = read(os.path.join(ROOT, "PLAN.md"))
    parts = parse_plan_parts(plan)
    sections = []
    for heading, nums in parts:
        rows = []
        for n in nums:
            if n not in papers:
                continue
            p = papers[n]
            rows.append(
                f'<li><span class="num">{n}</span><div><a href="papers/{p["slug"]}.html">{esc(p["title"])}</a>'
                f'<div class="sub">{esc(p.get("subtitle", ""))}</div>'
                f'<div class="meta">{esc(p.get("version", ""))} · {esc(p.get("date", ""))}'
                + (f' · <a href="code/{by_num[n]}/index.html">code</a>' if n in by_num else "")
                + '</div></div></li>')
        sections.append(f'<section><h2>{esc(heading)}</h2><ol class="papers">{"".join(rows)}</ol></section>')
    groups = {}
    for c in comps:
        groups.setdefault(c["group"], []).append(c)
    for g, items in groups.items():
        rows = []
        for c in items:
            rows.append(
                f'<li><span class="num">{esc(c["label"])}</span><div><a href="companions/{c["stem"]}.html">{esc(c["title"])}</a>'
                f'<div class="sub">{esc(c.get("subtitle", ""))}</div>'
                f'<div class="meta">{esc(c.get("version", ""))}{" · " if c.get("version") else ""}{esc(c.get("date", ""))}'
                + (f' · <a href="code/{c["codedir"]}/index.html">code</a>' if c["codedir"] else "")
                + '</div></div></li>')
        anchor = {"Companion papers": "companions", "Reviews and reports": "reviews"}[g]
        sections.append(f'<section id="{anchor}"><h2>{esc(g)}</h2><ol class="papers">{"".join(rows)}</ol></section>')

    intro = (
        '<header class="hero"><p class="kicker">A series of self-contained investigations</p>'
        '<h1>The Second Anthology</h1>'
        '<p class="lede">Forty papers on the web3 space, written from first principles and from a holistic '
        'standpoint. Each one can be picked up, read alone and trusted: every claim is cited to outside '
        'literature, derived in the paper, or measured with a method the paper states, and each paper ends '
        'with a claim-status table and what it declines to claim.</p>'
        f'<p class="links"><a href="plan.html">The plan</a> · <a href="errata.html">Errata</a> · '
        f'<a href="code/index.html">Code</a> · <a href="https://github.com/{{REPO}}">Source on GitHub</a></p>'
        f'<p class="muted">{len(papers)} papers in {len(parts)} parts, and {len(comps)} companion papers and reviews. '
        'All papers are drafts (v0.2 unless marked), each cold-read and reference-audited before release.</p></header>')
    sections[0] = sections[0].replace("<section>", '<section id="papers">', 1)
    write(os.path.join(OUT, "index.html"), page(intro + "".join(sections), "Papers", 0, "home"))

    # Fill in the repository name for source links.
    repo = os.environ.get("SITE_REPO", "idl3o/second-anthology")
    for dp, _, fs in os.walk(OUT):
        for f in fs:
            if f.endswith(".html"):
                path = os.path.join(dp, f)
                t = read(path)
                if "{REPO}" in t:
                    write(path, t.replace("{REPO}", repo))
    print(f"Built {len(papers)} papers, {len(comps)} companions, {len(code_dirs)} code folders into docs/")


if __name__ == "__main__":
    main()
