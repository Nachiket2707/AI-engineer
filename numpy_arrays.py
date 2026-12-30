import numpy as np

arr = np.array([

    [[1, 2, 3], [4, 5, 6]],
    [[7, 8, 9], [10, 11, 12]]
], dtype=np.int32)

print(arr.ndim)
print(arr.shape)
print(arr.size)
print(arr.nbytes)

arr = np.array([10, 20.5, 30])

print(arr)
print(arr.dtype)
arr = np.array([
    [1,  2,  3,  4],
    [5,  6,  7,  8],
    [9, 10, 11, 12],
    [13,14, 15, 16]
])

print(arr[2,2])
print(arr[1])
print(arr[:,2])
print(arr[2:])
print(arr[:,::2])
print(arr[::-1])
print(arr[arr % 2 == 0])
