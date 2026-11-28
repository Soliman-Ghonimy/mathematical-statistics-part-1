f <- function(x, y) (6 - x - y) / 8
inner <- function(s) integrate(
  function(y) f(s, y),
  max(2, 3 - s), min(4, 4 - s))$value
g <- function(x) sapply(x, inner)
round(integrate(g, 0, 2)$value, 4)
