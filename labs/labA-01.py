import math as m
def C(t, k):
    p = m.prod(t-i for i in range(k))
    return p / m.factorial(k)
print(C(10, 3), C(-2, 3), C(0.5, 3))
g = m.gamma
print(round(g(4.5), 5))
print(round(g(4) * g(5) / g(9), 9))
st = lambda n:(m.tau*n)**.5*(n/m.e)**n
print(round(m.factorial(9)/st(9), 4))
