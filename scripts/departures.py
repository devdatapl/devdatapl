"""Draws the timetable in the profile README from the build results on GitHub.

The poster follows the yellow departure sheets in German railway stations. The
time in front of a repository is the length of its latest build on main, in
minutes and seconds. A failing build gets a white correction strip, as on paper.
Text is converted to outlines, because an SVG inside an <img> cannot load fonts.

    python scripts/departures.py            # read build results from GitHub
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

# topic -> [(repository, stops on the way)]
LEFT = {
    "Data": [
        ("energy-data-lakehouse", "Python, dbt, DuckDB, Dagster"),
        ("experiment-platform", "Java 21, Kubernetes, Prometheus"),
        ("eu-decoupling-study", "Python, pandas, SciPy"),
        ("emberkv", "C, C++20, libFuzzer"),
    ],
    "AI and full-stack": [
        ("docintel", "FastAPI, pgvector, Next.js"),
        ("orbit", "NestJS, PostgreSQL, Next.js"),
        ("einvoice-lens", "TypeScript, React, Vite"),
        ("pr-sentinel", "TypeScript, Express, GitHub App"),
        ("alert-triage-agent", "TypeScript, LLM tools, evaluation"),
        ("llmops-inference-gateway", "FastAPI, Ollama, OpenTelemetry"),
    ],
}
RIGHT = {
    "Security": [
        ("netguard", "C++20, pcap, libFuzzer"),
        ("leakscan", "Rust, git, SARIF"),
        ("satcheck", "C++20, secp256k1, Taproot"),
        ("detection-as-code", "Sigma, Go, DuckDB"),
        ("workload-identity-zero-secrets", "Terraform, OIDC, Python"),
        ("secure-gitops-platform", "Argo CD, Kyverno, cosign"),
    ],
    "Platform": [
        ("cloud-native-service-cicd", "Python, Trivy, SBOM, cosign"),
        ("gitops-kubernetes-platform", "Argo CD, Helm, Kyverno"),
        ("preview-operator", "Go, Kubernetes"),
        ("observability-otel-stack", "OpenTelemetry, Prometheus, Grafana"),
        ("azure-terraform-platform", "Terraform, AKS, Key Vault"),
        ("ansible-linux-provisioning", "Ansible, Molecule, k3s"),
        ("aws-landing-zone", "Terraform, OPA, CloudTrail"),
    ],
}
REPOSITORIES = [name for column in (LEFT, RIGHT) for rows in column.values() for name, _ in rows]

W, PAD, GAP = 1000, 36, 36
COL = (W - 2 * PAD - GAP) / 2
TOP, ROW, BAR, AFTER_BAR, AFTER_SECTION = 146, 43, 32, 4, 18
H = TOP + sum(BAR + AFTER_BAR + ROW * len(r) + AFTER_SECTION for r in RIGHT.values()) + 14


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


def column(sections: dict, x: float, builds: dict) -> tuple[list[str], float]:
    out, y = [], TOP
    for title, rows in sections.items():
        out.append(f'<rect x="{x}" y="{y}" width="{COL}" height="{BAR}" fill="{BLACK}"/>')
        out.append(text(title, x + 10, y + 23, 21, 700, YELLOW))
        y += BAR + AFTER_BAR
        for i, (name, via) in enumerate(rows):
            passed, secs = builds[name]
            if not passed:
                out.append(f'<rect x="{x}" y="{y + 2}" width="{COL}" height="{ROW - 4}" fill="{WHITE}"/>')
            ink = BLACK if passed else RED
            out.append(text(f"{secs // 60}:{secs % 60:02d}", x + 54, y + 29, 25, 700, ink, right=True))
            out.append(text(name, x + 72, y + 19, 19.5, 700, ink))
            out.append(text(f"via {via}" if passed else "build failing, repair in progress", x + 72, y + 36, 15, 500, ink))
            if i < len(rows) - 1:
                out.append(f'<path d="M{x} {y + ROW}h{COL}" stroke="{BLACK}"/>')
            y += ROW
        y += AFTER_SECTION
    return out, y


def draw(builds: dict[str, tuple[bool, int]]) -> str:
    passing = sum(ok for ok, _ in builds.values())
    summary = f"{passing} of {len(builds)} builds passing"
    out = [f'<rect width="{W}" height="{H}" fill="{YELLOW}"/>']
    out.append(text("Departures", PAD - 5, 106, 96, 800))
    out.append(text(summary, W - PAD, 80, 25, 700, right=True))
    out.append(text("Time: length of the latest build, tests included", W - PAD, 106, 18, 500, right=True))
    left, y = column(LEFT, PAD, builds)
    right, _ = column(RIGHT, PAD + COL + GAP, builds)
    out += left + right
    # the free corner of the sheet holds a reading example
    name, _ = LEFT["AI and full-stack"][0]
    secs = builds[name][1]
    out.append(f'<path d="M{PAD} {y}h{COL}" stroke="{BLACK}" stroke-width="3"/>')
    for i, line in enumerate(("How to read this sheet",
                              f"{name} needs {secs // 60} min {secs % 60:02d} s from commit to result.",
                              "The stops after “via” are its main tools.")):
        out.append(text(line, PAD, y + 28 + 23 * i, 17, 500 if i else 700))
    body = "\n".join(out)
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" role="img">\n'
            f"<title>Timetable of {len(builds)} repositories with the length of their latest build. {summary}.</title>\n"
            f"{glyph_defs(body)}\n{body}\n</svg>\n")


def main() -> None:
    builds = {name: read_builds(name) for name in REPOSITORIES}
    print(json.dumps(builds, indent=2))
    if None in builds.values():
        sys.exit("Some builds could not be read, keeping the previous timetable.")
    (ROOT / "assets/departures.svg").write_text(draw(builds))


if __name__ == "__main__":
    main()
