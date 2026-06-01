# Personal Study Plan — From P3 Course to Quant Finance

An extensible, self-contained study base built on top of the ORT P3 course material.
Each module pairs a **course-style exercise** (same format and scope as the professor's)
with a **finance-applied exercise** (same technique, quant scenario).

---

## Design principles

- **Course-only scope to start.** Modules 01–06 use only the libraries and techniques
  already taught in P3 (`numpy`, `pandas`, `sklearn` basics, `matplotlib`,
  `scipy.interpolate`). New tools are introduced in later modules as explicit additions.
- **Extensible.** Each module is independent. Adding a new topic means creating a new
  folder — nothing else changes. See "How to extend" below.
- **Course style.** Code is written as a junior student: narrative comments in English,
  explicit manual loops where the professor would use them, `random_state=42`,
  no type hints, no long docstrings.
- **English throughout.** This directory is intended as a professional portfolio for
  international quant roles. The rest of the course repo stays in Spanish.

---

## Module index

| #  | Module                        | Status      | Course anchors                                           | Finance variant                                     |
|----|-------------------------------|-------------|----------------------------------------------------------|-----------------------------------------------------|
| 01 | Descriptive statistics        | ✅ complete | `docs/intro.md`, `docs/resumen_examen.md` §1             | Daily return stats + Value at Risk (Chebyshev)      |
| 02 | KMeans clustering             | 🔲 skeleton | `partial_practice/class3.py`, `partial/ejercicio2.py`   | Cluster stocks by mean return + volatility          |
| 03 | KNN classification            | 🔲 pending  | `partial_practice/class1.py`, `class2.py`               | Classify market regime (bull/bear/sideways)         |
| 04 | Decision trees                | 🔲 pending  | `partial_practice/class4.py`, `partial/ejercicio1.py`   | Predict next-day direction (up/down)                |
| 05 | Lagrange interpolation        | 🔲 pending  | `interpolation/lagrang_example.py`                      | Reconstruct yield curve between maturities          |
| 06 | Linear regression             | 🔲 pending  | `docs/interpolation&linear_regresion.md`                | Stock beta vs index (CAPM)                          |

Future modules (add when relevant):

| #  | Topic (proposed)              | Prerequisite modules |
|----|-------------------------------|----------------------|
| 07 | Outlier detection (IQR/z)     | 01                   |
| 08 | Manual cross-validation       | 04                   |
| 09 | Bootstrapping                 | 01                   |
| 10 | Time series (moving averages) | 01, 06               |

---

## How to extend

When you want to add a new topic (from a new class, a book, an interview, etc.):

1. Add a row to the module index table above (this file). Fill in: number, topic,
   status = `🔲 pending`, course anchors (even if external), finance variant.
2. Create the folder `0N_topic_name/` with this structure:
   ```
   0N_topic_name/
   ├── README.md          ← theory + finance mapping + traceability table
   ├── course_exercise.py ← problem statement in top comment + solution
   ├── finance_exercise.py
   └── data/
       ├── *.csv          ← datasets ship with the repo (no external APIs)
   ```
3. Write `course_exercise.py` first (anchored to a real course exercise or exam problem),
   then `finance_exercise.py` (same technique, finance framing).
4. Done — no other file needs to change.

For the per-exercise addition workflow (within an existing module), see `WORKFLOW.md`.
Record every file change in `CHANGES.md` (manual changelog — this repo is not git-tracked).

### Dataset convention

- Keep datasets small (20–100 rows). They live in `data/` inside the module.
- Course-style datasets: flat CSV, simple columns, integer or float values.
- Finance datasets: columns `date, ticker, <numeric_feature>` (e.g. `daily_return`,
  `close_price`). Pre-computed and checked in; no live data fetching.

---

## Running exercises

Each `.py` file runs from its own module folder:

```
cd study/01_descriptive_statistics
python course_exercise.py
python finance_exercise.py
```

No extra setup — only standard P3 libraries required.
