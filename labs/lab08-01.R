set.seed(1); u <- runif(1e5)
x <- -log(1 - u) / 2
w <- 3 * (-log(1 - u))^(1/1.5)
round(mean(x), 2)
round(mean(w), 2)
round(3 * gamma(1 + 1/1.5), 3)
