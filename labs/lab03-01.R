p <- c(0.6, 0.3, 0.1)  # polls 1, 2, 3
cumsum(p)              # F at 1, 2, 3
F <- stepfun(1:3, c(0, cumsum(p)))
F(2.5)                 # P(X <= 2.5)
