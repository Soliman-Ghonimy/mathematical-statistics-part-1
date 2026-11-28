set.seed(13); N <- 1e5
g <- floor(log(runif(N)) / log(0.8))
round(mean(g), 3)
E <- matrix(rexp(20 * N, 3), N)
S <- t(apply(E, 1, cumsum))
k <- rowSums(S <= 1)
round(c(mean(k), var(k)), 3)
