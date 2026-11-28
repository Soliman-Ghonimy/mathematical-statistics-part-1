def lcg(a, c, m, x, n):
    out = [x]
    for i in range(n):
        x = (a * x + c) % m
        out.append(x)
    return out
s = lcg(5, 3, 16, 7, 17)
print(*s[:9]); print(*s[9:])
print(*lcg(4, 1, 16, 7, 5))
