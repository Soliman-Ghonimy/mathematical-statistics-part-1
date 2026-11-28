p <- c(0.1, 0.3, 0.4, 0.2)
Fx <- cumsum(p)
set.seed(12)
u <- runif(1e5)
X <- findInterval(u, Fx)
tabulate(X + 1) / 1e5
