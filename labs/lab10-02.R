set.seed(1)
x <- matrix(rexp(30 * 1e5), ncol = 30)
m <- rowMeans(x)
round(c(mean(m), sd(m)), 3)
round(mean(m > 1.3), 3)
round(1 - pnorm(0.3 * sqrt(30)), 4)
round(pgamma(1.3, 30, 30,
             lower.tail = FALSE), 4)
