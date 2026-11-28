set.seed(33); N <- 1e5
L <- matrix(rexp(5 * N, 1e-3), N)
S <- pmax(pmin(L[,1], L[,4]),
  pmin(L[,2], L[,5]),
  pmin(L[,1], L[,3], L[,5]),
  pmin(L[,2], L[,3], L[,4]))
se <- sd(S) / sqrt(N)
round(c(mean(S), se), 1)
round(mean(S > 1000), 4)
round(1000*(1+2/3-5/4+2/5), 1)
