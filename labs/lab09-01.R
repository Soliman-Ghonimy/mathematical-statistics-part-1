set.seed(1); N <- 1e5
x <- matrix(rnorm(6*N, 3, 2), N)
u <- matrix(runif(6*N, 0, 6), N)
d <- function(m) (rowMeans(m) - 3)^2
v <- function(m) apply(m, 1, var)
round(cor(d(x), v(x)), 2)
round(cor(d(u), v(u)), 2)
