set.seed(41); B <- 1e5; n <- 10
c0 <- qt(0.975, n - 1) / sqrt(n)
cover <- function(X, mu) {
  h <- c0 * apply(X, 1, sd)
  d <- abs(rowMeans(X) - mu)
  round(mean(d <= h), 4) }
cover(matrix(rnorm(B*n,10,2), B), 10)
cover(matrix(rexp(B * n), B), 1)
