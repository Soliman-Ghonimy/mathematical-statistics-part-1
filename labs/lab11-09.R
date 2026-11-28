set.seed(31)
for (N in c(1e2, 1e4, 1e6)) {
  v <- exp(runif(N)^2)
  se <- sd(v) / sqrt(N)
  cat(N, round(mean(v), 5),
      round(se, 5), "\n") }
f <- function(x) exp(x^2)
round(integrate(f, 0, 1)$value, 6)
