set.seed(52); N <- 1e5
mean(rnorm(N) > 4)
y <- rnorm(N, mean = 4)
w <- dnorm(y) / dnorm(y, 4)
v <- (y > 4) * w
signif(c(mean(v), sd(v) / sqrt(N)), 4)
signif(pnorm(4, lower = FALSE), 4)
