# Diagrams

| # | Figure | Used in |
|---|---|---|
| 01 | System architecture (C4 container view) | `README.md`, `docs/architecture.md` |
| 02 | C engine (components of libspinwright) | `docs/architecture.md` |
| 03 | Spin lifecycle | `README.md`, `docs/protocol.md` |
| 04 | Audit pipeline, pre-registered vs exploratory | `README.md`, `docs/protocol.md` |
| 05 | Blinded experiment protocol and dataset provenance | `docs/protocol.md` |
| 06 | Data flow between browser, Python and C | `docs/architecture.md` |
| 07 | `rand() % 100 + 1` | `docs/simulation.md` |
| 08 | A tiny generator, `x = (3x + 1) mod 10` | `docs/simulation.md` |
| 09 | Same seed, same numbers | `docs/simulation.md` |

`svg/` has a light and a dark version of each, for `<picture>` with `prefers-color-scheme`. `pdf/` has paper versions (light, no in-figure title). Status date: 28 Dec 2026, checked against commit `ac9dc7e`.

Key used in 01–06: filled box = in `src/` today, dashed box = planned, thick blue border = decides spin outcomes.

## Rebuild

The TikZ files in `src/` are the source. `src/spinwright-diagram.tex` holds fonts, colours and sizes for all nine.

```sh
cd docs/diagrams/src
python3 build.py        # all figures
python3 build.py 05     # one figure
```

Needs TeX Live with `lualatex`, TikZ, `fontspec` and `standalone`, and `pdf2svg`. Optional: `SVGO=$(which svgo)` (svgo 3) makes the SVGs about 55 % smaller. Fonts: IBM Plex in `src/fonts/`, SIL Open Font License.

When a planned part is built, change `plan` to `impl` on its box, update the "TODAY" band and rebuild.
