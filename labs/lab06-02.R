p <- pgamma(12, 4, rate = 0.5,
            lower.tail = FALSE)
round(p, 4)
round(qgamma(0.99, 4, rate = 0.5), 4)
round(1 - pbeta(0.2, 2, 18), 4)
round(pbinom(1, 19, 0.2), 4)
