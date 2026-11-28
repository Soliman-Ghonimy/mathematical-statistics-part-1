s <- 1.5
g <- function(y)
  dunif(s - y) * dunif(y)
f <- integrate(g, max(0, s - 1),
               min(1, s))$value
round(f, 4)
p <- sum(dpois(0:4,2) * dpois(4:0,3))
round(c(p, dpois(4, 5)), 4)
