from analysis import analyze_student

skills = {
    "Python": 4,
    "SQL": 2,
    "Excel": 5,
    "Statistics": 3,
    "Pandas": 2,
    "Data Visualization": 4
}

result, readiness = analyze_student(
    "Data Analyst",
    skills
)

print(result)
print("Readiness:", readiness)