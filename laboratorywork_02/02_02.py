print('Введите координаты X и Y для точки:')
x = float(input('X='))
y = float(input('Y='))

line = 2 * x + 2
cubic = x ** 3 - 4 * x ** 2 + x + 6

if (-1 <= x < 1 and line <= y <= cubic) or (1 <= x <= 4 and cubic <= y <= line):
    flag = True
else:
    flag = False

print("Точка X={0: 6.2f} Y={1: 6.2f}".format(x, y), end=" ")
if flag:
    print("попадает", end=" ")
else:
    print("не попадает", end=" ")
print("в область.")