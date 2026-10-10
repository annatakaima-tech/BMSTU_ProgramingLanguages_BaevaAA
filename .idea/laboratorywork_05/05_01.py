from random import randint

n = int(input("Введите количество строк: "))
m = int(input("Введите количество столбцов: "))

matrix = [[randint(-5, 5) for _ in range(m)] for _ in range(n)]
print("Матрица:")
for row in matrix:
    print(row)

count_zero_cols = 0
for j in range(m):
    for i in range(n):
        if matrix[i][j] == 0:
            count_zero_cols += 1
            break
print("Столбцов, содержащих нуль:", count_zero_cols)

max_len = 0
best_row = -1
for i in range(n):
    row = matrix[i]
    cur_len = 1
    cur_max = 1
    for j in range(1, m):
        if row[j] == row[j-1]:
            cur_len += 1
        else:
            cur_len = 1
        if cur_len > cur_max:
            cur_max = cur_len
    if cur_max > max_len:
        max_len = cur_max
        best_row = i

print("Строка с самой длинной серией одинаковых элементов (индекс):", best_row)