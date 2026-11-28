x <- 1:6; p <- rep(1/6, 6)   # die
mu <- sum(x * p)
m <- function(r) sum((x - mu)^r * p)
round(c(mu, m(2)), 4)  # mean, var
round(m(3) / m(2)^1.5, 4)    # gamma1
round(m(4) / m(2)^2 - 3, 4)  # gamma2
