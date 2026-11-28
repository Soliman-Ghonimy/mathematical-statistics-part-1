import numpy as np, scipy.stats as st
rng = np.random.default_rng(1)
x = rng.exponential(1, (10**5, 30))
m = x.mean(1); z = 0.3 * 30**0.5
print(np.round([m.mean(),
                m.std(ddof=1)], 3))
print(round((m > 1.3).mean(), 3))
print(round(st.norm.sf(z), 4))
g = st.gamma.sf(1.3, 30, scale=1/30)
print(round(g, 4))
