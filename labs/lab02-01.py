from math import comb, factorial, prod
print(comb(52, 5))  # poker hands
print(factorial(10) //  # STATISTICS
    (factorial(3)**2 * factorial(2)))
def shared(n):  # P(shared birthday)
    return 1 - prod((365 - k) / 365
                    for k in range(n))
print(round(shared(23), 4))
print(min(n for n in range(2, 100)
          if shared(n) >= 0.9))
