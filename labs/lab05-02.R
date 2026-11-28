n <- 40; p <- 0.05
f <- dbinom(0:4, n, p)    # x = 0..4
# R counts from 1: f[3] is x = 2
round(f, 4)
round(1 - sum(f[1:4]), 4) # (a)
round(f[3]^3, 4)          # (c)
