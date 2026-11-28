h <- function(x) x^2 / 18
round(integrate(h, -1, 1)$value, 4)
round(pexp(3, 2) - pexp(1, 2), 4)
f <- function(x) ifelse(x <= 12,
  (x + 1) / 123, 1170 / 123 / x^2)
round(integrate(f, 8, 14)$value, 4)
