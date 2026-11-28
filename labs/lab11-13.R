set.seed(45); B <- 1e5
v <- function(X) apply(X, 1, var)
a <- v(matrix(rnorm(10 * B), B))
b <- v(matrix(rexp(10 * B), B))
round(c(var(a), var(b)), 4)
round(mean(a > 2), 4)
round(pchisq(18, 9, lower = FALSE), 4)
