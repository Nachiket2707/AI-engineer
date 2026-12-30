import numpy as np

a = np.array([10, 20, 30, 40, 50])
b = np.array([2, 4, 5, 8, 10])

print(a+b)
print(a*b)
print(a/b)
print(a//b)
print(np.sqrt(a))
print(np.power(b,3))

print(np.remainder(a,3))

arr = np.array([-4, -9, 16, -25, 36])
print(np.abs(arr))
print(np.sqrt(np.abs(arr)))
print(np.maximum(arr, -arr))

c = np.array([10, 40, 20, 80])
d = np.array([30, 20, 50, 60])
print(np.maximum(c,d))
print(np.minimum(c, d))

arr1 = np.array([1.2345, 2.6789, 3.4567])

print(np.round(arr1,2))
salary = np.array([25000, 35000, 45000, 55000, 65000])
print(salary)

Incriment = salary * .10
print(Incriment)

New_salary = salary + Incriment
print(New_salary)

New_salary = New_salary *12
print(New_salary)

# Calculate the total annual salary expenditure.
print(np.sum(New_salary))
