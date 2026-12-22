"""Draws the repository map in the profile README as a transit network.

Lines are topics, stations are repositories, interchanges are repositories that
belong to two topics. The fill of a station is the result of its latest build on
main, read from the GitHub API. Text is converted to outlines, because an SVG
inside an <img> cannot load web fonts.

    python scripts/network_map.py            # read build results from GitHub
    python scripts/network_map.py --offline  # draw every station as unknown
"""

import json
import os
import pathlib
import re
import sys
import urllib.error
import urllib.request
from functools import lru_cache

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.ttLib import TTFont

OWNER = "devdatapl"
ROOT = pathlib.Path(__file__).resolve().parent.parent
W, H = 1000, 606


def row(n: float) -> float:
    return 84 + 46 * n


# name -> (x, y, label dx, label dy)
STATIONS = {
    "experiment-platform": (40, row(0), 20, 6),
    "energy-data-lakehouse": (40, row(1), 20, 6),
    "emberkv": (40, row(2), 20, 6),
    "eu-decoupling-study": (130, row(3), -66, 30),
    "orbit": (268, row(0), 20, 6),
    "pr-sentinel": (268, row(1), 20, 6),
    "einvoice-lens": (268, row(2), 20, 6),
    "docintel": (268, row(3), 18, -11),
    "leakscan": (500, row(0), 20, 6),
    "netguard": (500, row(1), 20, 6),
    "satcheck": (500, row(2), 20, 6),
    "alert-triage-agent": (500, row(4), 18, -11),
    "detection-as-code": (500, row(6), 20, 6),
    "cloud-native-service-cicd": (732, row(0), 20, 6),
    "gitops-kubernetes-platform": (732, row(1), 20, 6),
    "preview-operator": (732, row(2), 20, 6),
    "observability-otel-stack": (732, row(3), 20, 6),
    "azure-terraform-platform": (732, row(4), 20, 6),
    "ansible-linux-provisioning": (732, row(5), 20, 6),
    "llmops-inference-gateway": (732, row(6), 20, 6),
    "workload-identity-zero-secrets": (732, row(8), 20, 6),
    "secure-gitops-platform": (732, row(9), 20, 6),
    "aws-landing-zone": (732, row(10), 20, 6),
}
INTERCHANGES = {"docintel", "alert-triage-agent", "detection-as-code", "llmops-inference-gateway"}
SHARED_TRACK = {"workload-identity-zero-secrets", "secure-gitops-platform", "aws-landing-zone"}

# title, title position, colour on light, colour on dark, corner points of the line
LINES = [
    ("Data", (40, 44), "#0a6fb8", "#4aa8ee",
     [(40, row(0)), (40, row(3)), (330, row(3)), (330 + 138, row(6)), (500, row(6))]),
    ("AI and full-stack", (268, 44), "#c2255c", "#f0709c",
     [(268, row(0)), (268, row(4)), (604, row(4)), (604 + 92, row(6)), (732, row(6))]),
    ("Security", (500, 44), "#b45f06", "#f2a33c",
     [(500, row(0)), (500, row(7.5)), (720, row(7.5)), (720, row(10))]),
    ("Platform", (732, 44), "#23824a", "#4cc27b",
     [(732, row(0)), (732, row(10))]),
]
THEMES = {
    "light": {"bg": "#ffffff", "ink": "#1f2328", "soft": "#59636e", "pick": 2},
    "dark": {"bg": "#0d1117", "ink": "#f0f6fc", "soft": "#9198a1", "pick": 3},
}


@lru_cache
def font(weight: int):
    f = TTFont(ROOT / f"scripts/fonts/overpass-latin-{weight}-normal.woff")
    return f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm


@lru_cache
def glyph(weight: int, ch: str) -> tuple[str, float]:
    glyphs, cmap, _ = font(weight)
    g = glyphs[cmap[ord(ch)]]
    pen = SVGPathPen(glyphs)
    g.draw(pen)
    return pen.getCommands(), g.width


def text(s: str, x: float, y: float, size: float, fill: str, weight: int = 600) -> str:
    """Text as references to glyph outlines, which draw() collects in <defs>."""
    k, pos, uses = size / font(weight)[2], 0, []
    for ch in s:
        if ch != " ":
            uses.append(f'<use href="#g{weight}-{ord(ch)}" x="{pos}"/>')
        pos += glyph(weight, ch)[1]
    return f'<g fill="{fill}" transform="translate({x} {y}) scale({k:.5f} {-k:.5f})">{"".join(uses)}</g>'


def glyph_defs(svg: str) -> str:
    used = sorted({(int(w), int(c)) for w, c in re.findall(r"#g(\d+)-(\d+)", svg)})
    return "<defs>" + "".join(f'<path id="g{w}-{c}" d="{glyph(w, chr(c))[0]}"/>' for w, c in used) + "</defs>"


def rounded(points, r=26) -> str:
    """Polyline with rounded corners."""
    d = [f"M{points[0][0]} {points[0][1]}"]
    for a, b, c in zip(points, points[1:], points[2:]):
        def toward(p):
            dx, dy = p[0] - b[0], p[1] - b[1]
            n = (dx * dx + dy * dy) ** 0.5
            t = min(r, n / 2) / n
            return b[0] + dx * t, b[1] + dy * t
        (x1, y1), (x2, y2) = toward(a), toward(c)
        d.append(f"L{x1:.1f} {y1:.1f}Q{b[0]} {b[1]} {x2:.1f} {y2:.1f}")
    d.append(f"L{points[-1][0]} {points[-1][1]}")
    return "".join(d)


def build_status(repo: str) -> str:
    """passed, failed or unknown for the newest finished builds on main."""
    url = (f"https://api.github.com/repos/{OWNER}/{repo}/actions/runs"
           "?branch=main&status=completed&per_page=20")
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            runs = json.load(r)["workflow_runs"]
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"{repo}: {e}", file=sys.stderr)
        return "unknown"
    return status_of(runs)


def status_of(runs: list[dict]) -> str:
    """Newest result per workflow; one failing workflow makes the repository failed."""
    newest: dict[str, str] = {}
    for run in runs:  # the API returns newest first
        if run["event"] not in ("push", "workflow_dispatch"):
            continue
        if run["conclusion"] in ("cancelled", "skipped"):
            continue
        newest.setdefault(run["path"], run["conclusion"])
    if not newest:
        return "unknown"
    return "passed" if all(c == "success" for c in newest.values()) else "failed"


def station(name, status, t, colour) -> str:
    x, y, dx, dy = STATIONS[name]
    fill = {"passed": t["bg"], "failed": "#d1242f", "unknown": t["soft"]}[status]
    if name in SHARED_TRACK:
        mark = (f'<rect x="{x - 21}" y="{y - 9}" width="30" height="18" rx="9" '
                f'fill="{fill}" stroke="{t["ink"]}" stroke-width="3.5"/>')
    elif name in INTERCHANGES:
        mark = f'<circle cx="{x}" cy="{y}" r="10" fill="{fill}" stroke="{t["ink"]}" stroke-width="3.5"/>'
    else:
        mark = f'<circle cx="{x}" cy="{y}" r="7" fill="{fill}" stroke="{colour}" stroke-width="3.5"/>'
    return mark + text(name, x + dx, y + dy, 16.5, t["ink"])


def draw(theme: str, statuses: dict[str, str]) -> str:
    t = THEMES[theme]
    passed = sum(s == "passed" for s in statuses.values())
    total = len(STATIONS)
    summary = f"{passed} of {total} builds passing"
    out = [
        f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">',
        f"<title>Map of {total} repositories on four lines: data, AI and full-stack, "
        f"security, platform. {summary}.</title>",
        "<style>.train{animation:run 26s ease-in-out infinite alternate}"
        "@keyframes run{from{offset-distance:0%}to{offset-distance:100%}}"
        "@media (prefers-reduced-motion:reduce){.train{display:none}}</style>",
    ]
    trains = []
    for i, line in enumerate(LINES):
        title, (tx, ty), colour, pts = line[0], line[1], line[t["pick"]], line[4]
        d = rounded(pts)
        out.append(f'<path d="{d}" fill="none" stroke="{t["bg"]}" stroke-width="15"/>'
                   f'<path d="{d}" fill="none" stroke="{colour}" stroke-width="8" stroke-linecap="round"/>')
        out.append(text(title, tx - 7, ty, 22, colour, 800))
        trains.append(f'<rect class="train" x="-8" y="-2" width="16" height="4" rx="2" fill="{t["bg"]}" '
                      f"style=\"offset-path:path('{d}');animation-delay:-{i * 7}s\"/>")
    out += trains
    for name in STATIONS:
        x = STATIONS[name][0]
        colour = next((l for l in LINES if l[1][0] == x), LINES[0])[t["pick"]]
        out.append(station(name, statuses[name], t, colour))

    # headline and key, in the free corner under the data line
    out.append(text("What I build,", 33, 438, 42, t["ink"], 800))
    out.append(text("and where it connects", 33, 482, 42, t["ink"], 800))
    out.append(text("Black rings are projects that serve two topics."
                    if theme == "light" else "White rings are projects that serve two topics.",
                    33, 520, 17, t["soft"], 400))
    out.append(text(summary + ".", 33, 544, 17, t["soft"], 400))
    if "failed" in statuses.values():
        out.append(text("Red stations need a fix.", 33, 568, 17, t["soft"], 400))
    out.insert(3, glyph_defs("".join(out)))
    out.append("</svg>")
    return "\n".join(out) + "\n"


def main() -> None:
    offline = "--offline" in sys.argv
    statuses = {n: "unknown" if offline else build_status(n) for n in STATIONS}
    print(json.dumps(statuses, indent=2))
    if not offline and "unknown" in statuses.values():
        sys.exit("Some builds could not be read, keeping the previous map.")
    for theme in THEMES:
        (ROOT / f"assets/network-{theme}.svg").write_text(draw(theme, statuses))


if __name__ == "__main__":
    main()
