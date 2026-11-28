lcg <- function(a, c, m, x, n) {
  out <- x
  for (i in 1:n) {
    x <- (a * x + c) %% m
    out <- c(out, x) }
  out }
s <- lcg(5, 3, 16, 7, 17)
s[1:9]; s[10:18]
lcg(4, 1, 16, 7, 5)
