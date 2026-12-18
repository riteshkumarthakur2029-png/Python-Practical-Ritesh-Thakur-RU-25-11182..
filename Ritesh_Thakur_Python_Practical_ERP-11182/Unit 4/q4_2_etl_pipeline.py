"""Unit 4 - Extract, transform and load student data into multiple formats."""
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape
from pathlib import Path

BASE = Path(__file__).parent
CSV_FILE = BASE / "students.csv"

SAMPLE_ROWS = [
    {"StudentID": "S101", "Name": "Aarav", "Branch": "CSE", "Score": "86"},
    {"StudentID": "S102", "Name": "Meera", "Branch": "AIML", "Score": "92"},
    {"StudentID": "S103", "Name": "Kabir", "Branch": "CSE", "Score": "64"},
    {"StudentID": "S104", "Name": "Diya", "Branch": "DS", "Score": "78"},
    {"StudentID": "S105", "Name": "Ishaan", "Branch": "AIML", "Score": "71"},
]

def main():
    with CSV_FILE.open("w", newline="", encoding="utf-8") as file:
        writer = csv.DictWriter(file, fieldnames=SAMPLE_ROWS[0].keys())
        writer.writeheader()
        writer.writerows(SAMPLE_ROWS)

    with CSV_FILE.open(newline="", encoding="utf-8") as file:
        students = list(csv.DictReader(file))

    for student in students:
        student["Score"] = int(student["Score"])
    passed = [student for student in students if student["Score"] >= 70]

    branch_scores = defaultdict(list)
    for student in students:
        branch_scores[student["Branch"]].append(student["Score"])
    statistics = {
        branch: {"student_count": len(scores), "average_score": round(sum(scores) / len(scores), 2)}
        for branch, scores in branch_scores.items()
    }

    (BASE / "students_passed.json").write_text(json.dumps(passed, indent=4), encoding="utf-8")

    root = ET.Element("Students")
    for student in passed:
        node = ET.SubElement(root, "Student")
        for key, value in student.items():
            ET.SubElement(node, key).text = str(value)
    ET.ElementTree(root).write(BASE / "students_passed.xml", encoding="utf-8", xml_declaration=True)

    rows = "\n".join(
        f"<tr><td>{escape(s['StudentID'])}</td><td>{escape(s['Name'])}</td>"
        f"<td>{escape(s['Branch'])}</td><td>{s['Score']}</td></tr>" for s in passed
    )
    html = ("<!doctype html><html><head><meta charset='utf-8'><title>Student Results</title></head>"
            "<body><h1>Students scoring 70 or above</h1><table border='1'>"
            "<tr><th>ID</th><th>Name</th><th>Branch</th><th>Score</th></tr>"
            + rows + "</table></body></html>")
    (BASE / "students_report.html").write_text(html, encoding="utf-8")

    print("ETL completed successfully.")
    print("Total students:", len(students), "| Students scoring >= 70:", len(passed))
    print("Branch statistics:", dict(statistics))
    print("Created: students.csv, students_passed.json, students_passed.xml, students_report.html")

if __name__ == "__main__":
    main()
