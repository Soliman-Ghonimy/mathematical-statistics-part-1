g <- c(0, rep(1/6, 6))  # P(X=0..6)
s <- convolve(g, rev(g), type = "o")
round(s[c(8, 11)], 4)   # S = 7, 10
