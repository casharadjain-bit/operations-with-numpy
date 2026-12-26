import numpy as np

arr = np.linspace(0, 9, 10)
print("Original Array:", arr)

new_arr = arr.copy()
new_arr[new_arr % 2 != 0] = -1
print("Array after replacing odd numbers:", new_arr)

arr_2d = arr.reshape(2, 5)
print("2D Array:", arr_2d)

even_sum = 0
for num in arr:
    if num % 2 == 0:
        even_sum += num

print("Sum of all even numbers:", even_sum)