set.seed(32); N <- 1e5
U <- matrix(runif(5 * N), ncol = 5)
C <- U < 0.9
w <- (C[,1] & C[,4]) |
  (C[,2] & C[,5]) |
  (C[,1] & C[,3] & C[,5]) |
  (C[,2] & C[,3] & C[,4])
round(mean(w), 5); p <- 0.9
round(2*p^2+2*p^3-5*p^4+2*p^5, 5)
