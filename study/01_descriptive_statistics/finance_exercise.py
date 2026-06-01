# Finance application: descriptive statistics of daily equity returns
# Given a CSV of daily returns for a synthetic stock, compute:
# - mean daily return (proxy for expected return) and its annualised estimate
# - volatility (standard deviation of returns) and its annualised estimate
# - z-score for each trading day (how unusual was that day?)
# - conservative daily Value at Risk (VaR) via Chebyshev's theorem for k=2 and k=3
# The total number of trading days is not assumed known -- it must be calculated from the data.
#
# Quant connection: volatility (std dev of returns) is the core risk measure in finance.
# Chebyshev gives a model-free VaR: without any distribution assumption, we know that
# at most 1/k^2 of days will fall below (mean - k * std). No normality required.
#
# Course reference: docs/resumen_examen.md Section 1 (Chebyshev, z-scores, variance)

import pandas as pd
from collections import Counter

data = pd.read_csv('data/daily_returns.csv')
returns = data['daily_return'].tolist()
n = len(returns)
print("Trading days in sample:", n)

# mean daily return: the average gain per day over the sample period
mean_return = sum(returns) / n
print("Mean daily return:", round(mean_return, 6))

# annualised return: a rough estimate assuming ~252 trading days per year
# this is an approximation -- the precise formula uses compounding, but for small
# daily returns the difference is negligible
annualised_return = mean_return * 252
print("Annualised return (approx):", round(annualised_return, 4))

# volatility: standard deviation of daily returns -- the most common risk measure
variance = sum((r - mean_return) ** 2 for r in returns) / n
volatility = variance ** 0.5
print("Daily volatility:", round(volatility, 6))

# annualised volatility: scale by sqrt(252) because variance scales linearly with time
# and std dev scales with the square root
annualised_vol = volatility * (252 ** 0.5)
print("Annualised volatility (approx):", round(annualised_vol, 4))

# median return: more robust than mean to extreme outlier days
sorted_returns = sorted(returns)
if n % 2 == 1:
    median_return = sorted_returns[n // 2]
else:
    median_return = (sorted_returns[n // 2 - 1] + sorted_returns[n // 2]) / 2
print("Median daily return:", round(median_return, 6))

# z-scores for each day: how many standard deviations was that day from normal?
# a day with z < -2 is a "2-sigma event" -- unusual enough to examine closely
z_scores = [(r - mean_return) / volatility for r in returns]
worst_day_index = z_scores.index(min(z_scores))
best_day_index = z_scores.index(max(z_scores))
print(f"\nWorst day: {data['date'].iloc[worst_day_index]}  "
      f"return={returns[worst_day_index]}  z={round(z_scores[worst_day_index], 4)}")
print(f"Best day:  {data['date'].iloc[best_day_index]}  "
      f"return={returns[best_day_index]}  z={round(z_scores[best_day_index], 4)}")

# conservative Value at Risk (VaR) via Chebyshev's theorem:
# for confidence level (1 - 1/k^2), the worst guaranteed daily return is mean - k * std
# this is conservative because Chebyshev makes no assumption about the distribution shape
print("\nConservative Value at Risk (Chebyshev -- no distribution assumption):")
for k in [2, 3]:
    confidence = 1 - 1 / k ** 2
    var_threshold = mean_return - k * volatility
    days_above = sum(1 for r in returns if r >= var_threshold)
    print(f"  k={k} ({confidence * 100:.0f}% confidence): "
          f"VaR = {round(var_threshold, 4)}  |  "
          f"actual days above threshold: {days_above}/{n} = {round(days_above / n * 100, 1)}%")
