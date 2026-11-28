round(c(pgamma(4000, 36, 1/100,
          lower.tail = FALSE),
        1 - pnorm(400 / 600)), 4)
s <- sqrt(4.2); k <- 0:20
b <- pbinom(k, 20, 0.3)
n0 <- pnorm((k - 6) / s)
n1 <- pnorm((k + 0.5 - 6) / s)
round(c(b[5], n0[5], n1[5]), 4)
round(c(max(abs(b - n0)),
        max(abs(b - n1))), 3)
