set.seed(2026)  # repeatable draws
x <- rbinom(2000, 1, 0.5) # head = 1
f <- cumsum(x) / seq_along(x)
round(f[c(100, 2000)], 3)
