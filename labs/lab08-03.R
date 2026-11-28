p <- 1 - exp(-1)
round(sum(dbinom(0:2, 5, p)), 4)
round(1000 * sum(1 / (3:5)), 1)
set.seed(1)
x <- matrix(rexp(5e5, 1e-3), nc = 5)
t3 <- apply(x, 1, sort)[3, ]
round(mean(t3), 0)
