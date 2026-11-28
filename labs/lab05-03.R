n <- 500; p <- 0.15
m <- n*p; s <- sqrt(n*p*(1-p))
F <- function(x) pnorm(x, m, s)
ap <- c(F(80.5) - F(79.5),
        F(80.5), F(59.5))
ex <- c(dbinom(80, n, p),
        pbinom(c(80, 59), n, p))
round(ap, 4)   # approximation
round(ex, 4)   # exact
