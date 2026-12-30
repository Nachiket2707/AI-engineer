number = 5

cube= lambda x: x**3
print(cube(number))


a = 45
b = 78

maxi = lambda a, b: a if a > b else b
print(maxi(a, b))

temperatures = [0, 10, 20, 30, 40]

c_to_F = list(map(lambda  c: c * 9 / 5 + 32, temperatures))

print(c_to_F)

marks = [35, 45, 78, 23, 90, 40, 12]

passing_marks = list(filter(lambda m: m >= 40, marks))

print(passing_marks)


employees = [
    {"name": "A", "salary": 30000},
    {"name": "B", "salary": 50000},
    {"name": "C", "salary": 40000}
]

sorted_employees = sorted(
    employees,
    key=lambda e: e["salary"],
    reverse=True
)
print(sorted_employees)


predictions = [0.92, 0.45, 0.87, 0.32, 0.76, 0.95, 0.80]

filtered_predictions = sorted(filter(lambda p: p >= 0.80, predictions), reverse=True)
convert_into_percentage = list(map(lambda p: p * 100, filtered_predictions))
print(convert_into_percentage)
