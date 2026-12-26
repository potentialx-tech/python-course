# Grade report with openpyxl
from openpyxl import load_workbook
from openpyxl.styles import Font, PatternFill

book = load_workbook("grades.xlsx")
sheet = book["Class A"]
sheet["E1"] = "Average"
sheet["F1"] = "Status"
count = {"Passed": 0, "Failed": 0, "Incomplete": 0}
red = PatternFill(fill_type="solid", start_color="F8D7DA")

for row in sheet.iter_rows(min_row=2):
    grades = [cell.value for cell in row[1:4]]
    if None in grades:
        status = "Incomplete"
    else:
        average = sum(grades) / len(grades)
        row[4].value = average
        row[4].number_format = "0.0"
        if average >= 70:
            status = "Passed"
        else:
            status = "Failed"
            for cell in row:
                cell.fill = red
    row[5].value = status
    count[status] += 1

for cell in sheet[1]:
    cell.font = Font(bold=True, color="FFFFFF")
    cell.fill = PatternFill(fill_type="solid", start_color="1F4E78")
sheet.column_dimensions["A"].width = 22
sheet.freeze_panes = "A2"

last = sheet.max_row
sheet.cell(row=last + 2, column=4, value="Class average")
sheet.cell(row=last + 2, column=5, value=f"=AVERAGE(E2:E{last})")

book.save("report.xlsx")
print(count)
print("Saved: report.xlsx")
