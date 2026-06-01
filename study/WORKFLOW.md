# WORKFLOW — adding a new exercise to scripts/study/

This file defines the exact handshake for adding a solved exercise to any module.

---

## Your side (Lucas)

1. **Paste the exercise statement.** Spanish is fine — only the solution file will be in English.
2. **Name the course-material anchor** if you know it. For example:
   - "like `clustering/clusters_exercise1.py`"
   - "like Exercise 1 from `partial_practice/Examen P3 Sergio Carbajal ejercicio1 y 2.py`"
   - If you don't know, just say the topic (e.g. "KMeans with the rule of thumb").
3. **Say whether you want a finance variant.** Default is course-style only unless you ask.

---

## My side (Claude)

1. **Identify the module folder** from the topic (e.g. `02_kmeans_clustering/`).
2. **Read the anchor file** plus its sibling course material before writing a line of code,
   so the style stays consistent with the course (per `CLAUDE.md`).
3. **Determine the exercise number.** If no `course_exercise_*.py` exists yet, start at `01`.
   Otherwise use the next available number.
4. **Write the solution** as `<module>/course_exercise_NN.py`.
   - Problem statement in a top-of-file comment block (professor's format).
   - If a dataset is needed and not already present, create it under `<module>/data/`.
5. **If a finance variant was requested**, write `<module>/finance_exercise_NN.py` with the matching number.
6. **Run the new file(s)** and paste the actual output in the reply.
7. **Append a dated entry to `CHANGES.md`** listing every new or modified file.

---

## Naming rules

| Thing | Convention |
|---|---|
| Solution files | `course_exercise_01.py`, `course_exercise_02.py`, ... |
| Finance variants | `finance_exercise_01.py`, `finance_exercise_02.py`, ... (same number as the course file) |
| Datasets | Descriptive English name, inside `<module>/data/` |
| Identifiers in code | English (exception to the rest of the course repo) |
| Comments in code | English |

---

## Hard constraints (per CLAUDE.md)

- Only libraries already in the course: `numpy`, `pandas`, `matplotlib.pyplot`, `math`,
  `collections.Counter`, `scipy.interpolate.lagrange`, `scipy.interpolate.interp1d`,
  `sklearn.cluster.KMeans`, `sklearn.neighbors.KNeighborsClassifier`,
  `sklearn.tree.DecisionTreeClassifier`, `sklearn.model_selection.train_test_split`,
  `sklearn.preprocessing.StandardScaler`, `sklearn.metrics.accuracy_score`.
- No `RandomForest`, `XGBoost`, `FastAPI`, `PyTorch`, `yfinance`, `seaborn`, `plotly`.
- `random_state=42` in every `KMeans`, `DecisionTreeClassifier`, and `train_test_split`.
- Manual explicit loops where the professor would use them (triple loop for diameters, etc.).
- No type hints, no long docstrings, no logging.
