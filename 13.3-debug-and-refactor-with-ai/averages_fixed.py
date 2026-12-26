# Average grade per student, read from a file


def read_averages(path):
    totals = {}
    counts = {}
    with open(path, encoding="utf-8") as file:
        for number, line in enumerate(file, start=1):
            name, grade = line.strip().split(",")
            if grade == "":
                print(f"Line {number}: {name} has no grade, skipping it")
                continue
            totals[name] = totals.get(name, 0) + int(grade)
            counts[name] = counts.get(name, 0) + 1
    return {name: totals[name] / counts[name] for name in totals}


print(read_averages("grades.txt"))
