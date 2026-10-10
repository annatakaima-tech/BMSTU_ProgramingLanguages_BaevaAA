from math import sin, cos, pi

alpha = float(input("Введите alpha: "))

z1 = (sin(2*alpha) + sin(5*alpha) - sin(3*alpha)) / (cos(alpha) + 1 - 2*sin(2*alpha)**2)
z2 = 2 * sin(alpha)

print("z1 = {:.6f}".format(z1))
print("z2 = {:.6f}".format(z2))