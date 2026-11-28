set.seed(51); N <- 1e5; U <- runif(N)
V <- U^2; h <- exp(V)
a <- (h + exp((1 - U)^2)) / 2
round(var(h) / (2 * var(a)), 2)
b <- cov(h, V) / var(V)
cv <- h - b * (V - 1/3)
r <- var(h) / var(cv)
round(c(b, r, mean(cv)), 4)
