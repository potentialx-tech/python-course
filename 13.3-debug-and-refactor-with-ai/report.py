# Build a text report from the averages


def build_report(d):
    t = ""
    for k in d:
        if d[k] >= 90:
            t = t + k + ": " + str(d[k]) + " (excellent)\n"
        elif d[k] >= 70:
            t = t + k + ": " + str(d[k]) + " (pass)\n"
        else:
            t = t + k + ": " + str(d[k]) + " (fail)\n"
    return t


print(build_report({"Emma": 95.0, "Liam": 75.0, "Mia": 60.0}), end="")
