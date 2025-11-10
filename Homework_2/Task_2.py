subjects = {
    'math': {'George': 85, 'Salome': 78, 'David': 92},
    'physics': {'George': 90, 'David': 75, 'Salome': 88},
    'chemistry': {'David': 82, 'George': 80, 'Salome': 91}
}

result = {}

for subject, students in subjects.items():
    for student, score in students.items():
        if student not in result:
            result[student] = {}
        result[student][subject] = score

print(result)
