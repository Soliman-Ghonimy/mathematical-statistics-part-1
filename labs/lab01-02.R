s <- outer(1:6, 1:6, "+") # 36 sums
round(mean(s == 11), 4)         # 1/18
round(mean(s %in% c(7, 11)), 4) # 2/9
set.seed(2026)  # repeatable draws
a <- sample(6, 1e5, replace = TRUE)
b <- sample(6, 1e5, replace = TRUE)
round(mean((a + b) %in% c(7, 11)), 4)
