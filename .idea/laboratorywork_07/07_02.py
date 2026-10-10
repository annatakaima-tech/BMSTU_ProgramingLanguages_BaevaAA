import turtle as tr
from math import floor, ceil, log10


def ask(prompt, default):
    s = input("{0} [{1}]: ".format(prompt, default)).strip().replace(",", ".")
    return float(s) if s else float(default)


def nice_step(span, target):
    raw = span / max(target, 1)
    p = 10 ** floor(log10(raw))
    for m in (1, 2, 5, 10):
        if raw <= m * p:
            return m * p
    return 10 * p


def fmt_tick(v, step):
    if abs(v) < step * 1e-6:
        v = 0.0
    if step >= 1:
        return str(int(round(v)))
    d = max(0, -floor(log10(step)))
    return "{0:.{1}f}".format(v, d)


def frange(a, b, step):
    k = ceil(a / step - 1e-9)
    while k * step <= b + step * 1e-9:
        yield k * step
        k += 1


def setup_plot(xmin, xmax, ymin, ymax, title, pad=0.12):
    if xmax - xmin < 1e-9:
        xmin -= 1
        xmax += 1
    if ymax - ymin < 1e-9:
        ymin -= 1
        ymax += 1
    dxp = (xmax - xmin) * pad
    dyp = (ymax - ymin) * pad
    xmin -= dxp
    xmax += dxp
    ymin -= dyp
    ymax += dyp
    tr.setup(0.85, 0.85)
    tr.title(title)
    W = tr.window_width()
    H = tr.window_height()
    k = W / H
    w = xmax - xmin
    h = ymax - ymin
    cx = (xmax + xmin) / 2
    cy = (ymax + ymin) / 2
    if w / h < k:
        w = h * k
    else:
        h = w / k
    xl, xr = cx - w / 2, cx + w / 2
    yl, yr = cy - h / 2, cy + h / 2
    tr.setworldcoordinates(xl, yl, xr, yr)
    tr.hideturtle()
    tr.tracer(0, 0)
    return xl, yl, xr, yr


def draw_axes(xl, yl, xr, yr, xname="X", yname="Y"):
    w = xr - xl
    h = yr - yl
    W = tr.window_width()
    H = tr.window_height()
    px = w / W
    py = h / H
    ax = 0.0 if xl < 0 < xr else xl + 0.06 * w
    ay = 0.0 if yl < 0 < yr else yl + 0.08 * h
    xe = xr - 0.02 * w
    ye = yr - 0.03 * h
    font = ("Arial", 9, "normal")

    tr.color("blue")
    tr.width(2)
    tr.up()
    tr.goto(xl + 0.01 * w, ay)
    tr.down()
    tr.goto(xe, ay)
    tr.up()
    tr.goto(ax, yl + 0.01 * h)
    tr.down()
    tr.goto(ax, ye)
    tr.up()

    # стрелки
    for pts in (((xe, ay), (xe - 16 * px, ay + 5 * py), (xe - 16 * px, ay - 5 * py)),
                ((ax, ye), (ax - 5 * px, ye - 16 * py), (ax + 5 * px, ye - 16 * py))):
        tr.goto(pts[0])
        tr.begin_fill()
        tr.down()
        tr.goto(pts[1])
        tr.goto(pts[2])
        tr.goto(pts[0])
        tr.end_fill()
        tr.up()

    sx = nice_step(w, W / 80)
    sy = nice_step(h, H / 55)
    both_zero = (ax == 0.0 and ay == 0.0)

    for v in frange(xl + 0.01 * w, xe - 18 * px, sx):
        tr.goto(v, ay - 5 * py)
        tr.down()
        tr.goto(v, ay + 5 * py)
        tr.up()
        if both_zero and abs(v) < sx * 1e-6:
            continue
        tr.goto(v, ay - 18 * py)
        tr.write(fmt_tick(v, sx), align="center", font=font)
    for v in frange(yl + 0.02 * h, ye - 18 * py, sy):
        tr.goto(ax - 5 * px, v)
        tr.down()
        tr.goto(ax + 5 * px, v)
        tr.up()
        if both_zero and abs(v) < sy * 1e-6:
            continue
        tr.goto(ax - 8 * px, v - 6 * py)
        tr.write(fmt_tick(v, sy), align="right", font=font)
    if both_zero:
        tr.goto(-8 * px, -18 * py)
        tr.write("0", align="right", font=font)

    tr.goto(xe, ay - 32 * py)
    tr.write(xname, align="center", font=("Arial", 14, "bold"))
    tr.goto(ax + 12 * px, ye - 14 * py)
    tr.write(yname, align="left", font=("Arial", 14, "bold"))
    tr.up()


def sample(func, xa, xb, n=1000):
    dx = (xb - xa) / n
    pts = []
    for i in range(n + 1):
        x = xa + i * dx
        pts.append((x, func(x)))
    return pts


def y_range(pts):
    ys = [y for _, y in pts if y is not None]
    return min(ys), max(ys)


def plot_points(pts, color="green", width=3):
    tr.color(color)
    tr.width(width)
    tr.up()
    for x, y in pts:
        if y is None:
            tr.up()
            continue
        tr.goto(x, y)
        tr.down()
    tr.up()
from random import uniform

X_RANGE = (-1.0, 4.0)
Y_RANGE = (-1.0, 10.0)
S_REAL = 253 / 12


def f_line(x):
    return 2 * x + 2


def f_cubic(x):
    return x ** 3 - 4 * x ** 2 + x + 6


def in_area(x, y):
    if -1 <= x < 1:
        return f_line(x) <= y <= f_cubic(x)
    if 1 <= x <= 4:
        return f_cubic(x) <= y <= f_line(x)
    return False


def main():
    n_max = int(ask("Число испытаний (до 10000)", 10000))
    n_max = max(1, min(n_max, 10000))
    xl, yl, xr, yr = setup_plot(X_RANGE[0], X_RANGE[1], Y_RANGE[0], Y_RANGE[1],
                                "Лабораторная работа 7. Задание 2: метод Монте-Карло")
    tr.up()
    hits = 0
    for _ in range(n_max):
        x = uniform(*X_RANGE)
        y = uniform(*Y_RANGE)
        tr.goto(x, y)
        if in_area(x, y):
            tr.dot(3, "green")
            hits += 1
        else:
            tr.dot(3, "#ffccff")

    plot_points(sample(f_line, -1, 4, 200), "black", 1)
    plot_points(sample(f_cubic, -1, 4, 200), "black", 1)
    plot_points([(X_RANGE[0], Y_RANGE[0]), (X_RANGE[1], Y_RANGE[0]),
                 (X_RANGE[1], Y_RANGE[1]), (X_RANGE[0], Y_RANGE[1]),
                 (X_RANGE[0], Y_RANGE[0])], "gray", 1)

    draw_axes(xl, yl, xr, yr)

    s_box = (X_RANGE[1] - X_RANGE[0]) * (Y_RANGE[1] - Y_RANGE[0])
    sf = s_box * hits / n_max
    er = sf / S_REAL * 100
    msg = ("N = {0:d}\nNf = {1:d}\nSf (Монте-Карло) = {2:.3f}\n"
           "S реальная = {3:.3f}\nSf / S = {4:.2f}%").format(n_max, hits, sf, S_REAL, er)
    tr.color("blue")
    tr.goto(xl + 0.02 * (xr - xl), yr - 0.25 * (yr - yl))
    tr.write(msg, font=("Arial", 12, "bold"))
    print(msg)
    tr.update()
    tr.done()


if __name__ == "__main__":
    main()