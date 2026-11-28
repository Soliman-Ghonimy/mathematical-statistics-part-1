set.seed(1)
x <- matrix(rexp(50 * 1e5, 0.5),
            ncol = 50)
r <- 1 / rowMeans(x)
round(c(mean(r), sd(r)), 3)
round(0.5 / sqrt(50), 4)
