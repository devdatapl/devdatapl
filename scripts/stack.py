"""Draws the picture in the profile README from the build results on GitHub.

A closed slab opens into four plates, like an exploded drawing: applications,
data, security, platform. Every repository is a block that rises from its plate.
The height of a block is the length of its latest build on main, and a failing
build is red. Viewers who prefer reduced motion see the open drawing at once.
Text is converted to outlines, because an SVG inside an <img> cannot load fonts.

    python scripts/stack.py            # read build results from GitHub
"""

import datetime as dt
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
YELLOW, BLACK, WHITE, RED = "#ffd000", "#000000", "#ffffff", "#b3000c"

# topics from top to bottom, the first repository stands at the top right
LAYERS = {
    "AI and full-stack": ["docintel", "orbit", "einvoice-lens", "pr-sentinel", "alert-triage-agent",
                          "llmops-inference-gateway"],
    "Data": ["energy-data-lakehouse", "experiment-platform", "eu-decoupling-study", "emberkv"],
    "Security": ["netguard", "leakscan", "satcheck", "detection-as-code", "workload-identity-zero-secrets",
                 "secure-gitops-platform"],
    "Platform": ["cloud-native-service-cicd", "gitops-kubernetes-platform", "preview-operator",
                 "observability-otel-stack", "azure-terraform-platform", "ansible-linux-provisioning",
                 "aws-landing-zone"],
}
REPOSITORIES = [name for names in LAYERS.values() for name in names]

W, LEFT = 1000, 190  # picture, left corner of the plates
SLOTS, STEP, BLOCK = 7, 46, 27  # places on a plate, distance between them, side of a block
DEPTH, THICK = 66, 25  # plate
LAYER = 166  # vertical distance between the open plates
FIRST = 236  # left corner of the first plate
LABEL = 590  # left edge of the names
H = FIRST + LAYER * (len(LAYERS) - 1) + 86
COS, SIN = 3**0.5 / 2, 0.5


@lru_cache
def font(weight: int):
    f = TTFont(ROOT / f"scripts/fonts/barlow-semi-condensed-latin-{weight}-normal.woff")
    return f.getGlyphSet(), f.getBestCmap(), f["head"].unitsPerEm


@lru_cache
def glyph(weight: int, ch: str) -> tuple[str, float]:
    glyphs, cmap, _ = font(weight)
    g = glyphs[cmap[ord(ch)]]
    pen = SVGPathPen(glyphs)
    g.draw(pen)
    return pen.getCommands(), g.width


def width(s: str, size: float, weight: int) -> float:
    return sum(glyph(weight, ch)[1] for ch in s) * size / font(weight)[2]


def text(s: str, x: float, y: float, size: float, weight: int, fill: str = BLACK, right: bool = False) -> str:
    """Text as references to glyph outlines, which draw() collects in <defs>."""
    if right:
        x -= width(s, size, weight)
    k, pos, uses = size / font(weight)[2], 0, []
    for ch in s:
        if ch != " ":
            uses.append(f'<use href="#g{weight}-{ord(ch)}" x="{pos}"/>')
        pos += glyph(weight, ch)[1]
    return f'<g fill="{fill}" transform="translate({x:.1f} {y:.1f}) scale({k:.5f} {-k:.5f})">{"".join(uses)}</g>'


def glyph_defs(svg: str) -> str:
    used = sorted({(int(w), int(c)) for w, c in re.findall(r"#g(\d+)-(\d+)", svg)})
    return "<defs>" + "".join(f'<path id="g{w}-{c}" d="{glyph(w, chr(c))[0]}"/>' for w, c in used) + "</defs>"


def seconds(run: dict) -> int:
    start, end = (dt.datetime.fromisoformat(run[k]) for k in ("run_started_at", "updated_at"))
    return round((end - start).total_seconds())


def summarise(runs: list[dict]) -> tuple[bool, int] | None:
    """(passed, seconds) from the newest result of each workflow, or None without a result.

    Workflows run side by side, so the longest one is the length of the build.
    """
    newest: dict[str, dict] = {}
    for run in runs:  # the API returns newest first
        if run["event"] in ("push", "workflow_dispatch") and run["conclusion"] not in ("cancelled", "skipped"):
            newest.setdefault(run["path"], run)
    if not newest:
        return None
    return all(r["conclusion"] == "success" for r in newest.values()), max(map(seconds, newest.values()))


def read_builds(repo: str) -> tuple[bool, int] | None:
    url = f"https://api.github.com/repos/{OWNER}/{repo}/actions/runs?branch=main&status=completed&per_page=30"
    req = urllib.request.Request(url, headers={"Accept": "application/vnd.github+json"})
    if token := os.environ.get("GITHUB_TOKEN"):
        req.add_header("Authorization", f"Bearer {token}")
    try:
        with urllib.request.urlopen(req, timeout=20) as r:
            return summarise(json.load(r)["workflow_runs"])
    except (urllib.error.URLError, TimeoutError) as e:
        print(f"{repo}: {e}", file=sys.stderr)
        return None


def point(y0: float, u: float, v: float, z: float = 0) -> tuple[float, float]:
    """Isometric projection: u runs up and to the right, v down and to the right, z up."""
    return LEFT + (u + v) * COS, y0 + (v - u) * SIN - z


def polygon(points, fill: str, stroke: str = BLACK, extra: str = "") -> str:
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.3" stroke-linejoin="round"{extra}/>'


def edge_text(s: str, y0: float, u: float, size: float, weight: int) -> str:
    """Text on the front edge of a plate."""
    x, y = point(y0, u, DEPTH)
    flat = text(s, 0, 0, size, weight)
    return f'<g transform="matrix({COS:.4f} {-SIN} 0 1 {x:.1f} {y + THICK / 2 + size * 0.35:.1f})">{flat}</g>'


def plate(y0: float) -> str:
    u = SLOTS * STEP + 14
    a, b, c, d = (point(y0, *p) for p in ((0, 0), (u, 0), (u, DEPTH), (0, DEPTH)))
    down = [(x, y + THICK) for x, y in (a, d, c)]
    return (polygon([a, d, c, down[2], down[1], down[0]], WHITE) + polygon([a, b, c, d], WHITE)
            + f'<path d="M{d[0]:.1f} {d[1]:.1f}v{THICK}" stroke="{BLACK}" stroke-width="1.3"/>')


def block(y0: float, slot: int, secs: int, passed: bool, n: int) -> tuple[str, tuple[float, float]]:
    """A block with its rise animation, and the point where the leader line starts."""
    u, v, z = 12 + slot * STEP, 12, 7 + secs * 0.25
    base = [point(y0, u, v + BLOCK), point(y0, u + BLOCK, v + BLOCK), point(y0, u + BLOCK, v), point(y0, u, v)]
    left, front, right, back = base[3], base[0], base[1], base[2]
    top = [(x, y - z) for x, y in (left, front, right, back)]
    faces = (polygon([left, front, top[1], top[0]], BLACK)
             + polygon([front, right, top[2], top[1]], WHITE if passed else RED)
             + polygon(top, YELLOW if passed else RED))
    # the clip hides the part of the block that is still below the plate
    clip = [(left[0] - 2, left[1]), (front[0], front[1] + 1.2), (right[0] + 2, right[1]),
            (right[0] + 2, y0 - 900), (left[0] - 2, y0 - 900)]
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in clip)
    svg = (f'<clipPath id="c{n}"><polygon points="{pts}"/></clipPath><g clip-path="url(#c{n})">'
           f'<g class="rise" style="--z:{z + BLOCK + 4:.0f}px;animation-duration:{0.5 + secs / 120:.2f}s">{faces}</g></g>')
    return svg, ((front[0] + right[0]) / 2, (front[1] + right[1]) / 2)


def draw(builds: dict[str, tuple[bool, int]]) -> str:
    passing = sum(ok for ok, _ in builds.values())
    far, last = SLOTS * STEP + 14, len(LAYERS) - 1
    out = [f'<rect width="{W}" height="{H}" fill="{WHITE}"/>', '<g class="late">']
    for u, v in ((0, 0), (0, DEPTH), (far, DEPTH), (far, 0)):  # guide lines of the exploded drawing
        x, y = point(FIRST, u, v)
        out.append(f'<path d="M{x:.1f} {y:.1f}v{LAYER * last}" stroke="{BLACK}" stroke-dasharray="1.5 5"/>')
    out.append("</g>")
    names, n = [], 0
    for i in range(last, -1, -1):  # from the bottom, so that upper plates cover lower ones while closed
        title, y0 = list(LAYERS)[i], FIRST + LAYER * i
        out.append(f'<g class="plate" style="--y:{(last / 2 - i) * (LAYER - THICK):.0f}px">')
        out.append(plate(y0))
        out.append(edge_text(title, y0, 9, 15.5, 700))
        for j, name in enumerate(LAYERS[title]):
            passed, secs = builds[name]
            shape, (x, y) = block(y0, SLOTS - 1 - j, secs, passed, n)
            n += 1
            out.append(shape)
            ink = BLACK if passed else RED
            names.append(f'<path d="M{x:.1f} {y:.1f}H{LABEL - 12}" stroke="{ink}" stroke-width=".8"/>'
                         f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.2" fill="{ink}"/>'
                         + text(name, LABEL, y + 6.2, 19, 500, ink))
        out.append("</g>")
    out += ['<g class="late">', *names, "</g>"]
    body = "\n".join(out)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">\n'
            f"<title>Exploded drawing of {len(builds)} repositories on four plates: AI and full-stack, data, "
            f"security, platform. {passing} of {len(builds)} builds passing.</title>\n"
            "<style>.plate{animation:open 1.6s .9s cubic-bezier(.65,0,.2,1) both}"
            ".rise{animation:rise 1s 2.3s cubic-bezier(.2,.7,.2,1) both}.late{animation:show .9s 2.9s both}"
            "@keyframes open{from{transform:translateY(var(--y))}to{transform:none}}"
            "@keyframes rise{from{transform:translateY(var(--z))}to{transform:none}}"
            "@keyframes show{from{opacity:0}to{opacity:1}}"
            "@media (prefers-reduced-motion:reduce){.plate,.rise,.late{animation:none}}</style>\n"
            f"{glyph_defs(body)}\n{body}\n</svg>\n")


def main() -> None:
    builds = {name: read_builds(name) for name in REPOSITORIES}
    print(json.dumps(builds, indent=2))
    if None in builds.values():
        sys.exit("Some builds could not be read, keeping the previous picture.")
    (ROOT / "assets/stack.svg").write_text(draw(builds))


if __name__ == "__main__":
    main()
