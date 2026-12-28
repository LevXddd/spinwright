#!/usr/bin/env python3
"""Build every Spinwright figure in light and dark themes.

Needs: lualatex (TeX Live with TikZ, fontspec, standalone), pdf2svg.
Optional: svgo 3 to shrink SVGs (set SVGO to its path) and
node + @resvg/resvg-js for PNG previews (set RESVG_JS to tools/render.js).

    python3 build.py            # all figures
    python3 build.py 03         # figures whose name starts with 03

Outputs go to ../svg, ../pdf and ../preview.
"""
import os, re, subprocess, sys, shutil, pathlib

HERE = pathlib.Path(__file__).resolve().parent
OUT = HERE.parent
TMP = OUT / "build"
FIGS = sorted(p for p in HERE.glob("[0-9][0-9]-*.tex"))
TITLES = {}  # filled from the first "% title:" comment of each figure
THEMES = {"light": "ffffff", "dark": "0d1117"}

def run(cmd, **kw):
    r = subprocess.run(cmd, capture_output=True, text=True, **kw)
    if r.returncode != 0:
        sys.stderr.write(r.stdout[-3000:] + r.stderr[-2000:])
        raise SystemExit(f"failed: {' '.join(map(str, cmd))}")
    return r

def add_a11y(svg_path, title, desc):
    s = svg_path.read_text()
    s = re.sub(r'<svg ', '<svg role="img" aria-labelledby="t d" ', s, count=1)
    s = re.sub(r'<title id="t">.*?</title><desc id="d">.*?</desc>', '', s, flags=re.S)
    s = re.sub(r"(<svg[^>]*>)", r'\1\n<title id="t">%s</title><desc id="d">%s</desc>' % (title, desc), s, count=1)
    svg_path.write_text(s)

def main(prefix=""):
    for d in ("svg", "pdf", "preview"):
        (OUT / d).mkdir(exist_ok=True)
    TMP.mkdir(exist_ok=True)
    for fig in FIGS:
        if not fig.name.startswith(prefix):
            continue
        text = fig.read_text()
        title = re.search(r"^% title: (.*)$", text, re.M).group(1)
        desc = re.search(r"^% desc: (.*)$", text, re.M).group(1)
        for theme, bg in THEMES.items():
            job = f"{fig.stem}.{theme}"
            run(["lualatex", "-interaction=nonstopmode", "-halt-on-error",
                 f"-output-directory={TMP}", f"-jobname={job}",
                 rf"\def\swtheme{{{theme}}}\input{{{fig.name}}}"], cwd=HERE)
            pdf = TMP / f"{job}.pdf"
            svg = OUT / "svg" / f"{fig.stem}.{theme}.svg"
            run(["pdf2svg", str(pdf), str(svg)])
            svgo = os.environ.get("SVGO")  # optional: path to svgo, config in svgo.config.js
            if svgo:
                run([svgo, "--config", str(HERE / "svgo.config.js"), "-i", str(svg), "-o", str(svg)])
            add_a11y(svg, title, desc)
            if theme == "light":
                # paper version: same figure without the in-figure title and caption
                run(["lualatex", "-interaction=nonstopmode", "-halt-on-error",
                     f"-output-directory={TMP}", f"-jobname={fig.stem}.paper",
                     rf"\def\swtheme{{light}}\def\swpaperbuild{{1}}\input{{{fig.name}}}"], cwd=HERE)
                shutil.copy(TMP / f"{fig.stem}.paper.pdf", OUT / "pdf" / f"{fig.stem}.pdf")
            js = os.environ.get("RESVG_JS")
            if js:
                run(["node", js, str(svg), str(OUT / "preview" / f"{fig.stem}.{theme}.png"), "3", "#" + bg])
        print("built", fig.stem)

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "")
