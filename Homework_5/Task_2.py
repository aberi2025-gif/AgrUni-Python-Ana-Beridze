employees = [
    {"name": "Alice", "tasks": [5, 7, 9], "department": "IT"},
    {"name": "Bob", "tasks": [2, 3, 4], "department": "Sales"},
    {"name": "Charlie", "tasks": [8, 7, 6], "department": "IT"},
    {"name": "Diana", "tasks": [9, 8, 10], "department": "Marketing"},
    {"name": "George", "tasks": [2, 7, 6], "department": "IT"}
]

# 1) Create new list with average_tasks using map + lambda
avg_employees = list(map(
    lambda emp: {
        "name": emp["name"],
        "department": emp["department"],
        "average_tasks": sum(emp["tasks"]) / len(emp["tasks"])
    },
    employees
))

print("1) Employees with average tasks:")
for emp in avg_employees:
    print(emp)

print("\n----------------------------------\n")

# 2) Sort by average_tasks in descending order
sorted_employees = sorted(
    avg_employees,
    key=lambda emp: emp["average_tasks"],
    reverse=True
)

print("2) Sorted by average_tasks (descending):")
for emp in sorted_employees:
    print(emp)

print("\n----------------------------------\n")

# 3) Employee with highest average_tasks
top_employee = max(avg_employees, key=lambda emp: emp["average_tasks"])
print("3) Employee with highest average_tasks:")
print(top_employee)

print("\n----------------------------------\n")

# 4) IT employees with average_tasks > 6 using filter + lambda
filtered_it = list(filter(
    lambda emp: emp["department"] == "IT" and emp["average_tasks"] > 6,
    avg_employees
))

print("4) IT employees with average_tasks > 6:")
for emp in filtered_it:
    print(emp)
