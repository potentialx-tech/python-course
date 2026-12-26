# Build a text report from the averages


def level(average):
    if average >= 90:
        return "excellent"
    if average >= 70:
        return "pass"
    return "fail"


def build_report(averages):
    lines = [
        f"{name}: {average} ({level(average)})\n"
        for name, average in averages.items()
    ]
    return "".join(lines)


print(build_report({"Emma": 95.0, "Liam": 75.0, "Mia": 60.0}), end="")
