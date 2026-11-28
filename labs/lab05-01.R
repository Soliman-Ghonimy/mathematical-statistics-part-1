n <- 10; p <- 0.01
exact <- 1 - pbinom(1, n, p)
round(exact, 5)        # P(X >= 2)
set.seed(2026)  # repeatable draws
x <- rbinom(1e6, n, p) # 10^6 batches
round(mean(x >= 2), 5) # simulated
