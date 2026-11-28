set.seed(2026)
s <- replicate(1e4,
  sum(sample(1:6, 3, replace = TRUE)))
p <- mean(s >= 15)
se <- sqrt(p * (1 - p) / 1e4)
round(c(p, se), 4)
round(20 / 216, 4)
