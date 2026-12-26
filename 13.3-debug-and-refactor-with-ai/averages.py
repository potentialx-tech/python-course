# Average grade per student, read from a file


def read_averages(path):
    totals = {}
    counts = {}
    with open(path, encoding="utf-8") as file:
        for line in file:
            name, grade = line.strip().split(",")
            totals[name] = totals.get(name, 0) + int(grade)
            counts[name] = counts.get(name, 0) + 1
    return {name: totals[name] / counts[name] for name in totals}


print(read_averages("grades.txt"))
