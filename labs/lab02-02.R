pr <- 0.01; se <- 0.95; sp <- 0.90
pos <- pr * se + (1 - pr) * (1 - sp)
round(pr * se / pos, 4)   # P(A | +)
set.seed(2026)  # repeatable draws
A <- runif(1e6) < pr      # defect?
p <- ifelse(A, se, 1 - sp)
s <- runif(1e6) < p       # signal +
round(mean(A[s]), 4)      # among +
