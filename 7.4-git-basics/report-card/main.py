import grades
from utils.formatting import header

header("Report card: Ana")
scores = [80, 70, 90, 60]
final = grades.average(scores)
print(f"Average: {final:.2f}")
if grades.passed(final):
    print("Result: passed")
else:
    print("Result: failed")
