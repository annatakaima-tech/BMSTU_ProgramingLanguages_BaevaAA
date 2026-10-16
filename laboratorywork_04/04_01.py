from random import randint

n = int(input("Введите количество элементов (n): "))
arr = [randint(-10, 10) for _ in range(n)]
print("Исходный массив:", arr)

prod = 1
for i in range(0, n, 2):
    prod *= arr[i]
print("Произведение элементов с чётными номерами:", prod)

first_zero = -1
last_zero = -1
for i in range(n):
    if arr[i] == 0:
        if first_zero == -1:
            first_zero = i
        last_zero = i

if first_zero != -1 and last_zero != -1 and first_zero < last_zero:
    sum_between = sum(arr[first_zero+1:last_zero])
else:
    sum_between = 0
print("Сумма между первым и последним нулями:", sum_between)

pos = [x for x in arr if x >= 0]
neg = [x for x in arr if x < 0]
arr_new = pos + neg
print("Преобразованный массив:", arr_new)