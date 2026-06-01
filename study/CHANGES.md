# CHANGES — scripts/study/

> Manual changelog — this repo is not git-tracked.
> Add a new dated entry at the top of this file each time anything under `study/` is created or modified.
> Sections per entry: `### Added`, `### Modified`, `### Removed`, `### Verified`.

---

## 2026-05-31 — Changelog and workflow scaffolding

### Added
- `CHANGES.md` — this file; manual git substitute.
- `WORKFLOW.md` — step-by-step handshake for adding a new exercise to any module.

### Modified
- `02_kmeans_clustering/README.md` — replaced fixed two-exercise template with an on-demand model; removed pre-planned dataset list.
- `README.md` — added pointers to `WORKFLOW.md` and `CHANGES.md` under "How to extend".

---

## 2026-05-30 — Study base created

### Added
- `README.md` — master index, course→finance topic map, extension instructions.
- `01_descriptive_statistics/README.md` — theory summary (mean/median/mode/variance/std/z-score/Chebyshev), finance mapping to VaR and Sharpe, traceability table.
- `01_descriptive_statistics/course_exercise.py` — mean, median, mode, population variance, std, z-scores, Chebyshev verification on student exam grades.
- `01_descriptive_statistics/finance_exercise.py` — same statistics on daily returns; annualised return and volatility; worst/best day by z-score; conservative VaR via Chebyshev for k=2 and k=3.
- `01_descriptive_statistics/data/student_grades.csv` — 25 rows (5 students × 5 subjects: Math, History, Science, English, Statistics), grades 55–94.
- `01_descriptive_statistics/data/daily_returns.csv` — 30 trading days for synthetic ticker SYNTH, returns ranging from -0.031 to 0.025.
- `02_kmeans_clustering/README.md` — skeleton placeholder with theory formulas and finance mapping.

### Verified
- `01_descriptive_statistics/course_exercise.py` runs cleanly. Key outputs: mean=76.52, median=77, mode=[88, 75] (tie), variance=118.0096, std=10.8632.
- `01_descriptive_statistics/finance_exercise.py` runs cleanly. Key outputs: mean_return=0.0015, daily_vol≈0.01526, annualised_vol≈0.2422.
