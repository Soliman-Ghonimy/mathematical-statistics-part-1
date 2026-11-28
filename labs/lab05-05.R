set.seed(2026)
g <- function() sum(rgeom(3, 0.3))
s <- replicate(1e5, g())  # NB(3, .3)
round(c(mean(s), 3*.7/.3), 3)
round(c(var(s), 3*.7/.3^2), 2)
round(c(mean(s == 4),
        dnbinom(4, 3, 0.3)), 4)
