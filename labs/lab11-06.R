set.seed(22); N <- 1e5
y <- runif(N); u <- runif(N)
x <- y[u <= 4 * y * (1 - y)]
round(length(x) / N, 4)
round(c(mean(x), var(x)), 4)
