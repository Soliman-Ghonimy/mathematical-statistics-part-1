S <- pweibull(5000, 1.5, 1e4,
              lower.tail = FALSE)
round(S, 4)
p <- plnorm(8, log(3), 0.6,
            lower.tail = FALSE)
round(p, 4)
round(qweibull(0.10, 1.5, 1e4), 1)
