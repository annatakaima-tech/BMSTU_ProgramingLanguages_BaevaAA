from math import sin, cos

def z1(alpha):
    return (sin(2*alpha) + sin(5*alpha) - sin(3*alpha)) / (cos(alpha) + 1 - 2*sin(2*alpha)**2)

def z2(alpha):
    return 2 * sin(alpha)

with open("input.txt", "r") as fin, open("output.txt", "w") as fout:
    header = "  alpha      z1        z2"
    print(header)
    fout.write(header + "\n")
    for line in fin:
        if line.strip() == "":
            continue
        parts = line.split()
        alpha = float(parts[0])
        res1 = z1(alpha)
        res2 = z2(alpha)
        out_line = "{0:7.3f} {1:9.5f} {2:9.5f}".format(alpha, res1, res2)
        print(out_line)
        fout.write(out_line + "\n")