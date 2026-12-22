import xml.etree.ElementTree as ET

import stack as d


def run(path, conclusion, secs=60, event="push"):
    return {"path": path, "conclusion": conclusion, "event": event,
            "run_started_at": "2026-01-01T10:00:00Z", "updated_at": f"2026-01-01T10:{secs // 60:02d}:{secs % 60:02d}Z"}


def test_newest_result_of_each_workflow_counts():
    assert d.summarise([run("ci", "success", 90), run("ci", "failure", 500)]) == (True, 90)
    assert d.summarise([run("ci", "failure", 30), run("ci", "success", 90)]) == (False, 30)


def test_longest_workflow_is_the_build_time_and_one_failure_is_enough():
    assert d.summarise([run("ci", "success", 90), run("iac", "success", 200)]) == (True, 200)
    assert d.summarise([run("ci", "success", 90), run("iac", "failure", 10)]) == (False, 90)


def test_cancelled_and_scheduled_runs_are_ignored():
    assert d.summarise([run("ci", "cancelled"), run("nightly", "failure", event="schedule")]) is None


def test_every_repository_is_linked_in_the_readme():
    readme = (d.ROOT / "README.md").read_text()
    assert [n for n in d.REPOSITORIES if f'href="https://github.com/{d.OWNER}/{n}"' not in readme] == []
    assert len(set(d.REPOSITORIES)) == len(d.REPOSITORIES)


def test_picture_is_valid_svg_and_marks_failures():
    builds = {n: (True, 65) for n in d.REPOSITORIES}
    good = d.draw(builds)
    bad = d.draw(builds | {"orbit": (False, 65)})
    ET.fromstring(good)
    ET.fromstring(bad)
    assert d.RED not in good and d.RED in bad
    assert f"{len(builds) - 1} of {len(builds)} builds passing" in bad
