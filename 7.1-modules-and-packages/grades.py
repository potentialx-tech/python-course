# Functions for working with grades

PASSING_GRADE = 60


def average(scores):
    return sum(scores) / len(scores)


def passed(score):
    return score >= PASSING_GRADE


if __name__ == "__main__":
    print("Test:", average([100, 80]))
