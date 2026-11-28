f <- function(x) x * dexp(x, 2)
round(integrate(f, 0, Inf)$value, 4)
S <- function(x) 1 - pexp(x, 2)
round(integrate(S, 0, Inf)$value, 4)
g <- function(m) pgamma(m, 2) - 0.5
round(uniroot(g, c(0, 5))$root, 4)
