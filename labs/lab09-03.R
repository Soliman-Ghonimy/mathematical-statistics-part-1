n <- c(5, 10, 25, 50, 100)
x <- qchisq(0.90, n)
fi <- pnorm(sqrt(2*x) - sqrt(2*n - 1))
cl <- pnorm((x - n) / sqrt(2*n))
m <- round(cbind(fi, cl), 4)
rownames(m) <- n; m
