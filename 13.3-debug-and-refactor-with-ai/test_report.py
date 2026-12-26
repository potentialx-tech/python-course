# Tests written BEFORE refactoring: they pin down what build_report does today
from report import build_report


def test_all_three_levels():
    averages = {"Emma": 95.0, "Liam": 75.0, "Mia": 60.0}
    expected = (
        "Emma: 95.0 (excellent)\n" "Liam: 75.0 (pass)\n" "Mia: 60.0 (fail)\n"
    )
    assert build_report(averages) == expected


def test_the_boundaries():
    assert build_report({"Eva": 90}) == "Eva: 90 (excellent)\n"
    assert build_report({"Eva": 70}) == "Eva: 70 (pass)\n"


def test_no_students():
    assert build_report({}) == ""
