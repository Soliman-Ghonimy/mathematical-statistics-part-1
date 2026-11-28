set.seed(23); N <- 1e5
s <- sample(c(-1, 1), N, TRUE)
y <- -log(runif(N)) * s
u <- runif(N)
x <- y[u <= exp(-(abs(y) - 1)^2/2)]
round(length(x) / N, 4)
round(c(mean(x), sd(x)), 4)
round(1 / sqrt(2 * exp(1) / pi), 4)
