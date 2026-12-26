# Build a text report from the averages


def _grade_label(score):
    """Return the label for one average."""
    if score >= 90:
        return "excellent"
    if score >= 70:
        return "pass"
    return "fail"


def build_report(d):
    """Return one line per student, formatted as 'name: score (label)'."""
    averages = d
    lines = []
    for name, score in averages.items():
        lines.append(f"{name}: {score} ({_grade_label(score)})\n")
    return "".join(lines)


print(build_report({"Emma": 95.0, "Liam": 75.0, "Mia": 60.0}), end="")
