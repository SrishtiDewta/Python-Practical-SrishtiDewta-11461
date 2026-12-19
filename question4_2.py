import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict

# STEP 1: Create a CSV file with student records

students = [
    [101, "Aarav", "CSE", 85, "Pass"],
    [102, "Priya", "IT", 92, "Pass"],
    [103, "Rahul", "CSE", 65, "Fail"],
    [104, "Sneha", "AIML", 88, "Pass"],
    [105, "Rohan", "IT", 72, "Pass"],
    [106, "Ananya", "AIML", 95, "Pass"],
    [107, "Karan", "CSE", 58, "Fail"],
    [108, "Meera", "IT", 81, "Pass"],
    [109, "Ishita", "AIML", 76, "Pass"],
    [110, "Arjun", "CSE", 90, "Pass"],
    [111, "Neha", "IT", 68, "Fail"],
    [112, "Vikram", "AIML", 84, "Pass"]
]

fields = ["ID", "Name", "Branch", "Score", "Status"]

with open("students.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(fields)
    writer.writerows(students)

print("CSV file created successfully!")


# STEP 2: Read CSV file

records = []

with open("students.csv", "r", newline="") as file:
    reader = csv.DictReader(file)

    for row in reader:
        row["ID"] = int(row["ID"])
        row["Score"] = float(row["Score"])
        records.append(row)

print("\nTotal Students:", len(records))


# STEP 3: Calculate summary statistics

scores = [student["Score"] for student in records]

mean_score = sum(scores) / len(scores)
minimum_score = min(scores)
maximum_score = max(scores)

print("\nOVERALL STATISTICS")
print("--------------------------")
print("Total Students:", len(records))
print("Mean Score:", round(mean_score, 2))
print("Minimum Score:", minimum_score)
print("Maximum Score:", maximum_score)


# STEP 4: Group students by branch

branch_data = defaultdict(list)

for student in records:
    branch_data[student["Branch"]].append(student["Score"])

print("\nBRANCH-WISE STATISTICS")
print("--------------------------")

for branch, branch_scores in branch_data.items():
    branch_mean = sum(branch_scores) / len(branch_scores)

    print("\nBranch:", branch)
    print("Count:", len(branch_scores))
    print("Mean:", round(branch_mean, 2))
    print("Minimum:", min(branch_scores))
    print("Maximum:", max(branch_scores))


# STEP 5: Filter students scoring 70 or above

threshold = 70

filtered_records = [
    student for student in records
    if student["Score"] >= threshold
]

print("\nStudents scoring 70 or above:",
      len(filtered_records))


# STEP 6: Export filtered records to JSON

with open("students.json", "w") as file:
    json.dump(filtered_records, file, indent=4)

print("JSON file created successfully!")


# STEP 7: Export filtered records to XML

root = ET.Element("Students")

for student in filtered_records:
    student_element = ET.SubElement(root, "Student")

    for key, value in student.items():
        child = ET.SubElement(student_element, key)
        child.text = str(value)

tree = ET.ElementTree(root)

ET.indent(tree, space="    ", level=0)

tree.write(
    "students.xml",
    encoding="utf-8",
    xml_declaration=True
)

print("XML file created successfully!")


# STEP 8: Generate styled HTML report

html_content = """
<!DOCTYPE html>
<html>
<head>
    <title>Student Performance Report</title>

    <style>
        body {
            font-family: Arial, sans-serif;
            background-color: #f2f4f8;
            padding: 25px;
        }

        h1 {
            text-align: center;
            color: #243b55;
        }

        table {
            width: 85%;
            margin: 25px auto;
            border-collapse: collapse;
            background-color: white;
        }

        th, td {
            border: 1px solid #ddd;
            padding: 12px;
            text-align: center;
        }

        th {
            background-color: #243b55;
            color: white;
        }

        tr:nth-child(even) {
            background-color: #eaf0f6;
        }

        .summary {
            text-align: center;
            font-size: 18px;
        }
    </style>
</head>

<body>

<h1>Student Performance Report</h1>

<div class="summary">
    <p>Total Students: TOTAL</p>
    <p>Mean Score: MEAN</p>
    <p>Minimum Score: MIN</p>
    <p>Maximum Score: MAX</p>
    <p>Filter: Score >= THRESHOLD</p>
</div>

<table>
    <tr>
        <th>ID</th>
        <th>Name</th>
        <th>Branch</th>
        <th>Score</th>
        <th>Status</th>
    </tr>

    TABLE_ROWS

</table>

</body>
</html>
"""

# Create HTML table rows
table_rows = ""

for student in filtered_records:
    table_rows += "<tr>"
    for field in fields:
        table_rows += (
            f"<td>{student[field]}</td>"
        )
    table_rows += "</tr>\n"

# Replace placeholders with actual values
html_content = html_content.replace(
    "TOTAL", str(len(records))
)
html_content = html_content.replace(
    "MEAN", str(round(mean_score, 2))
)
html_content = html_content.replace(
    "MIN", str(minimum_score)
)
html_content = html_content.replace(
    "MAX", str(maximum_score)
)
html_content = html_content.replace(
    "THRESHOLD", str(threshold)
)
html_content = html_content.replace(
    "TABLE_ROWS", table_rows
)

with open("students.html", "w", encoding="utf-8") as file:
    file.write(html_content)

print("HTML report created successfully!")

print("\nAll files generated successfully!")