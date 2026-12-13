import scipy.stats as stats

p1 = 1 - stats.poisson.cdf(20,15)
print("Probability of getting more than 20 calls",p1)

p = stats.poisson.cdf(21,15) - stats.poisson.cdf(16,15)
print("Probability between 17 to 21 is",p)