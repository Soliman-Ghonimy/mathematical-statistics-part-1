ch <- 2^100 / 3^75
ex <- pbinom(74, 100, 0.5,
             lower.tail = FALSE)
cb <- 25 / 625
signif(c(ch, ex, cb), 3)
round(ch / ex, 1)
round(cb / ex, -3)
