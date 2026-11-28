lam <- 2.24; x <- 0:60
# P(X > 60) is negligible
f <- dpois(x, lam)
round(ppois(4, lam), 4)      # (a)
round(1 - ppois(5, lam), 4)  # (b)
# pmin: the smaller of x and 5
h <- sum(pmin(x, 5) * f)     # hired
round(h, 4)
round(100*(lam - h)/lam, 2)  # %
