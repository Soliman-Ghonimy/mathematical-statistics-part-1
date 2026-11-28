miner <- function(t = 0) {
  repeat {
    d <- sample(3, 1)
    if (d == 1) return(t + 3)
    t <- t + c(0, 5, 7)[d]
  }
}
set.seed(1)
x <- replicate(1e5, miner())
round(mean(x), 1)
