set.seed(21)
e <- -log(runif(1e5)) / 0.5
round(c(mean(e), var(e)), 3)
w <- 3 * (-log(runif(1e5)))^(1/2)
round(mean(w), 3)
round(3 * gamma(1.5), 3)
