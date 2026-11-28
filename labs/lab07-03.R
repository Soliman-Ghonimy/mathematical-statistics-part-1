set.seed(1); n <- 1e6
z1 <- rnorm(n); z2 <- rnorm(n)
x <- 25 + 3 * z1
y <- 35 + 4 * (0.8 * z1 + 0.6 * z2)
round(cor(x, y), 3)
round(mean(x > 28 & y > 40), 4)
