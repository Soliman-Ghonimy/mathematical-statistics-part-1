set.seed(24); n <- 5e4
r <- sqrt(-2 * log(runif(n)))
a <- 2 * pi * runif(n)
z <- c(r * cos(a), r * sin(a))
round(c(mean(z), sd(z)), 3)
round(mean(abs(z) > 1.96), 4)
U <- matrix(runif(12e5), ncol = 12)
s <- rowSums(U) - 6
round(mean(abs(s) > 3), 5)
