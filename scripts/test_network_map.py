import datetime as dt
import pathlib
import xml.etree.ElementTree as ET

import network_map as m


def run(path, conclusion, event="push"):
    return {"path": path, "conclusion": conclusion, "event": event}


def test_only_the_newest_result_of_a_workflow_counts():
    assert m.status_of([run("ci", "success"), run("ci", "failure")]) == "passed"
    assert m.status_of([run("ci", "failure"), run("ci", "success")]) == "failed"


def test_one_failing_workflow_fails_the_repository():
    assert m.status_of([run("ci", "success"), run("iac", "failure")]) == "failed"


def test_cancelled_and_scheduled_runs_are_ignored():
    runs = [run("ci", "cancelled"), run("macos", "failure", "schedule"), run("ci", "success")]
    assert m.status_of(runs) == "passed"
    assert m.status_of([]) == "unknown"


def test_every_station_is_linked_in_the_readme():
    readme = (pathlib.Path(m.ROOT) / "README.md").read_text()
    missing = [n for n in m.STATIONS if f"(https://github.com/{m.OWNER}/{n})" not in readme]
    assert missing == []


def test_map_is_valid_svg_and_reports_failures():
    statuses = dict.fromkeys(m.STATIONS, "passed") | {"orbit": "failed"}
    for theme in m.THEMES:
        svg = m.draw(theme, statuses, dt.date(2026, 12, 22))
        ET.fromstring(svg)
        assert "18 of 19 builds passing on 22 December 2026" in svg
