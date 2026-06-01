# Module 01 — Descriptive Statistics

## Theory summary

The foundational tools for characterising any dataset numerically before applying any model.

```
Mean (arithmetic):
  µ = (1/n) * Σ xi

Median:
  n odd   →  x[(n+1)/2]   (middle element of sorted array)
  n even  →  (x[n/2] + x[n/2+1]) / 2

Mode:
  value(s) with the highest frequency; ties are all valid answers

Variance (population):
  σ² = (1/n) * Σ (xi − µ)²
     = (1/n * Σ xi²) − µ²      ← alternative form, useful by hand

Standard deviation:
  σ = √σ²

Z-score (standardised position):
  zi = (xi − µ) / σ
  Reconstruct: xi = µ + zi * σ
  Property: mean of z-scores = 0, std of z-scores = 1

Coefficient of variation:
  cv = σ / µ

Chebyshev's theorem:
  For any dataset and any k ≥ 1:
    at least (1 − 1/k²) of values lie within (µ − k*σ, µ + k*σ)
    at most  1/k²       of values lie outside that range

  k=2 → at least 75% inside  (at most 25% outside)
  k=3 → at least 88.9% inside (at most 11.1% outside)

Properties (for constant c):
  mean(x + c) = mean(x) + c     std(x + c)  = std(x)
  mean(c * x) = c * mean(x)     std(c * x)  = |c| * std(x)
  var(x + c)  = var(x)          var(c * x)  = c² * var(x)
```

Course material references:
- `docs/intro.md` — full theory slides with derivations.
- `docs/resumen_examen.md` §1 — worked examples (vector [4,8,6,5,3,2,8,9,2,5], z-score series).

---

## Finance mapping

Every risk and return calculation in quantitative finance starts here.

- **Mean return** (µ) is the expected daily (or annual) gain of an asset.
- **Volatility** (σ of returns) is the single most important risk measure in finance. It
  appears everywhere: option pricing (Black-Scholes), portfolio risk (Markowitz), and the
  Sharpe ratio (`(µ − risk-free rate) / σ`).
- **Chebyshev's theorem** gives a *model-free* (no normality assumption) lower bound on
  the worst expected loss. In finance this is called a **conservative Value at Risk (VaR)**:
  for any asset, at most 1/k² of days will have a return worse than `µ − k*σ`.
- **Z-scores** are used in factor models and anomaly detection ("this day had a -3.2σ return
  — how unusual is that?").

Related quant concepts: volatility, Sharpe ratio, Value at Risk (VaR), log-returns,
annualisation (`µ_annual ≈ µ_daily * 252`, `σ_annual ≈ σ_daily * √252`).

---

## Course-style exercise (`course_exercise.py`)

**Problem**: given a CSV of student exam grades, compute all standard descriptive
statistics for the grade column. Total number of records must not be hardcoded —
calculate it from the data. Verify Chebyshev's theorem for k=2 and k=3.

Dataset: `data/student_grades.csv`

---

## Finance-applied exercise (`finance_exercise.py`)

**Problem**: given a CSV of daily returns for a synthetic equity, compute the same
descriptive statistics reframed as financial quantities:
- mean daily return and its annualised proxy
- daily volatility and its annualised proxy
- z-score of each day (how unusual was it?)
- conservative daily Value at Risk (VaR) using Chebyshev for k=2 and k=3
- verify how many days the Chebyshev bound actually protected against

Dataset: `data/daily_returns.csv`

---

## Traceability table

| Code block                          | Course file that backs it up                                       |
|-------------------------------------|--------------------------------------------------------------------|
| manual mean/median/mode             | `docs/resumen_examen.md` §1 worked examples                        |
| `(xi - mean) ** 2 / n` variance     | `docs/intro.md` — variance formula                                 |
| Chebyshev loop for k=2,3            | `docs/resumen_examen.md` §1 Exercise 1.2                           |
| z-score formula `(x - µ) / σ`      | `docs/resumen_examen.md` §1 Exercise 1.3                           |
| `Counter` for mode                  | standard library; no course analog (simplest correct approach)     |
