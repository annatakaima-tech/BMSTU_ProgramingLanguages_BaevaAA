from math import exp

print('Введите Xbeg, Xend, Dx и Eps')
xb = float(input('Xbeg='))
xe = float(input('Xend='))
dx = float(input('Dx='))
eps = float(input('Eps='))


xt = xb
while xt <= xe:
    n = 0
    an = 1.0
    y = an
    while True:
        n += 1
        an *= xt / n
        y += an
        if abs(an) < eps:
            break
    print("I{0:7.2f} I{1:7.4f} I{2:4d} I".format(xt, y, n))
    xt += dx