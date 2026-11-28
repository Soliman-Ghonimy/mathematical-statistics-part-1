r <- 1/40  # rate = 1/mean
round(pexp(30, r), 4)
p <- pexp(60, r, lower.tail = FALSE)
round(p, 4)
round(qexp(0.90, r), 4)
