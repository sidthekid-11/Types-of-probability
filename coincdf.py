import scipy.stats as stats

p = 1 - stats.binom.cdf(6,10,0.5)

print("Probability of getting 6 heads from 10 flips: ",p)