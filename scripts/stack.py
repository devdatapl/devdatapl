"""Draws the picture in the profile README from the build results on GitHub.

Four plates stand on top of each other like the parts of an exploded drawing:
applications, data, security, platform. Every repository is a block, and its
height is the length of its latest build on main. In a browser the blocks rise
once, one second for each minute of build time. A failing build is red. Text is
converted to outlines, because an SVG inside an <img> cannot load fonts.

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

# topic, top to bottom -> [(repository, main tools)], first entry at the top right
LAYERS = {
    "AI and full-stack": [
        ("docintel", "FastAPI, pgvector, Next.js"),
        ("orbit", "NestJS, PostgreSQL, Next.js"),
        ("einvoice-lens", "TypeScript, React, Vite"),
        ("pr-sentinel", "TypeScript, Express, GitHub App"),
        ("alert-triage-agent", "TypeScript, LLM tools"),
        ("llmops-inference-gateway", "FastAPI, Ollama"),
    ],
    "Data": [
        ("energy-data-lakehouse", "dbt, DuckDB, Dagster"),
        ("experiment-platform", "Java 21, Prometheus"),
        ("eu-decoupling-study", "Python, pandas, SciPy"),
        ("emberkv", "C, C++20, libFuzzer"),
    ],
    "Security": [
        ("netguard", "C++20, pcap, libFuzzer"),
        ("leakscan", "Rust, git, SARIF"),
        ("satcheck", "C++20, secp256k1"),
        ("detection-as-code", "Sigma, Go, DuckDB"),
        ("workload-identity-zero-secrets", "Terraform, OIDC"),
        ("secure-gitops-platform", "Kyverno, cosign"),
    ],
    "Platform": [
        ("cloud-native-service-cicd", "Trivy, SBOM, cosign"),
        ("gitops-kubernetes-platform", "Argo CD, Helm"),
        ("preview-operator", "Go, Kubernetes"),
        ("observability-otel-stack", "OpenTelemetry, Grafana"),
        ("azure-terraform-platform", "Terraform, AKS"),
        ("ansible-linux-provisioning", "Ansible, Molecule, k3s"),
        ("aws-landing-zone", "Terraform, OPA"),
    ],
}
REPOSITORIES = [name for rows in LAYERS.values() for name, _ in rows]

W, PAD = 1000, 40
SLOTS, STEP, BLOCK = 7, 50, 30  # places on a plate, distance between them, side of a block
DEPTH, THICK = 74, 30  # plate
LAYER = 190  # vertical distance between plates
FIRST = 396  # left corner of the first plate
LABEL = 476  # left edge of the label column
H = FIRST + LAYER * (len(LAYERS) - 1) + 104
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
    return PAD + (u + v) * COS, y0 + (v - u) * SIN - z


def polygon(points, fill: str, stroke: str = BLACK, extra: str = "") -> str:
    pts = " ".join(f"{x:.1f},{y:.1f}" for x, y in points)
    return f'<polygon points="{pts}" fill="{fill}" stroke="{stroke}" stroke-width="1.6" stroke-linejoin="round"{extra}/>'


def edge_text(s: str, y0: float, u: float, size: float, weight: int) -> str:
    """Text on the front edge of a plate."""
    x, y = point(y0, u, DEPTH)
    flat = text(s, 0, 0, size, weight, YELLOW)
    return f'<g transform="matrix({COS:.4f} {-SIN} 0 1 {x:.1f} {y + THICK / 2 + size * 0.35:.1f})">{flat}</g>'


def plate(y0: float) -> str:
    u = SLOTS * STEP + 14
    a, b, c, d = (point(y0, *p) for p in ((0, 0), (u, 0), (u, DEPTH), (0, DEPTH)))
    down = [(x, y + THICK) for x, y in (a, d, c)]
    return polygon([a, d, c, down[2], down[1], down[0]], BLACK) + polygon([a, b, c, d], WHITE)


def block(y0: float, slot: int, secs: int, passed: bool, n: int) -> tuple[str, tuple[float, float]]:
    """A block with its rise animation, and the point where the leader line starts."""
    u, v, z = 12 + slot * STEP, 14, 8 + secs * 0.27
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
           f'<g class="rise" style="--z:{z + BLOCK:.0f}px;animation-duration:{max(secs / 60, 0.3):.2f}s">{faces}</g></g>')
    return svg, ((front[0] + right[0]) / 2, (front[1] + right[1]) / 2)


def draw(builds: dict[str, tuple[bool, int]]) -> str:
    passing = sum(ok for ok, _ in builds.values())
    summary = f"{passing} of {len(builds)} builds passing"
    out = [f'<rect width="{W}" height="{H}" fill="{YELLOW}"/>']
    out.append(text("What I build,", PAD - 3, 82, 58, 800))
    out.append(text("and what it stands on", PAD - 3, 138, 58, 800))
    n = 0
    far = SLOTS * STEP + 14
    # guide lines of the exploded drawing, behind the plates
    for u, v in ((0, 0), (0, DEPTH), (far, DEPTH), (far, 0)):
        x, y = point(FIRST, u, v)
        out.append(f'<path d="M{x:.1f} {y:.1f}v{LAYER * (len(LAYERS) - 1)}" stroke="{BLACK}" stroke-dasharray="2 5"/>')
    for i, (title, rows) in enumerate(LAYERS.items()):
        y0 = FIRST + LAYER * i
        out.append(plate(y0))
        out.append(edge_text(title, y0, 12, 23, 700))
        for j, (name, tools) in enumerate(rows):
            passed, secs = builds[name]
            ink = BLACK if passed else RED
            shape, (x, y) = block(y0, SLOTS - 1 - j, secs, passed, n)
            n += 1
            out.append(shape)
            out.append(f'<path d="M{x:.1f} {y:.1f}H{LABEL - 10}" stroke="{ink}"/>'
                       f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.6" fill="{ink}"/>')
            out.append(text(f"{secs // 60}:{secs % 60:02d}", LABEL + 34, y + 6.5, 19, 700, ink, right=True))
            out.append(text(name, LABEL + 46, y + 6.5, 19, 700, ink))
            out.append(text(tools if passed else "build failing", W - PAD, y + 6, 15.5, 500, ink, right=True))
    out.append(text(summary, W - PAD, 112, 21, 700, right=True))
    out.append(text("Height and time: latest build, tests included", W - PAD, 137, 16, 500, right=True))
    body = "\n".join(out)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">\n'
            f"<title>Exploded drawing of {len(builds)} repositories on four plates: AI and full-stack, data, "
            f"security, platform. {summary}.</title>\n"
            "<style>.rise{animation:rise 1s cubic-bezier(.2,.7,.2,1) both}"
            "@keyframes rise{from{transform:translateY(var(--z))}to{transform:none}}"
            "@media (prefers-reduced-motion:reduce){.rise{animation:none}}</style>\n"
            f"{glyph_defs(body)}\n{body}\n</svg>\n")


def main() -> None:
    builds = {name: read_builds(name) for name in REPOSITORIES}
    print(json.dumps(builds, indent=2))
    if None in builds.values():
        sys.exit("Some builds could not be read, keeping the previous picture.")
    (ROOT / "assets/stack.svg").write_text(draw(builds))


if __name__ == "__main__":
    main()
