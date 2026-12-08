# Week 02 – Study-time Statistics and Gradient Descent

## Purpose and limitations
This experiment calculates descriptive statistics and relationships for eight fictional days, checks an extreme input and a constant vector, and compares gradient descent learning rates. The small synthetic dataset cannot establish that studying longer causes better marks. The 25-hour value is intentionally impossible in a day: it represents a data-entry error, not a real observation. Gradient descent minimizes a standalone scalar quadratic, not a model fitted to quiz marks. The fastest rate here is not guaranteed to be best for other losses.

**Missing lesson material:** Sheet 3 was not available. `walkthrough_practice.py` uses the example from Sheet 5 as a local substitute, not an exact reproduction of Sheet 3. Replace or supplement this file with the actual walkthrough when available. The independent experiment uses different values, and the quadratic objective, starting point, 0.05 baseline and 50 updates were selected locally.

## Data and method
- Practice data: the fictional eight pairs printed in the assignment's Sheet 5.
- Independent data: self-created fictional pairs; no external dataset or personal information. See `study_statistics.py` for the arrays. Marks are on a 0–100 scale.
- Population variance and standard deviation use `ddof=0` (divide by 8); sample versions use `ddof=1` (divide by 7). Covariance is reported with both conventions. Pearson correlation is unitless. Dot product uses the paired vectors directly, not centered data. NumPy provides deterministic array operations; a simple derivative is used to make gradient descent transparent.

## Setup and execution
Tested with Python 3.13.5, NumPy 2.3.5 and Matplotlib 3.10.8. Python 3.11–3.13 recommended. From the `week-02` directory:

```bash
python -m venv .venv
```

Activate the virtual environment on Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

On macOS/Linux:

```bash
source .venv/bin/activate
```

Install and run in this order:

```bash
python -m pip install -r requirements.txt
python first_mean.py
python walkthrough_practice.py
python study_statistics.py
python test_statistics.py
```

The first command script saves the original mean before the independent variation. Running the scripts again regenerates the same numerical evidence. For the notebook (optional for running scripts):

```bash
python -m pip install -r requirements-notebook.txt
python -m jupyterlab
```

Open `calculations.ipynb` and select Run All with the Python kernel from this environment. No network or GPU is needed after dependency installation. Scikit-learn is a reference only and is not required for this calculation.

## Output evidence
All generated script outputs are in `outputs/`:
- `first_run.txt`: initial successful mean calculation (2.8125 hours).
- `walkthrough_practice.txt`: substitute practice results.
- `experiment_results.txt`: statistics for normal, outlier and constant cases plus optimization summaries.
- `loss_history.csv`: 153 data rows (51 per learning rate, including iteration zero).
- `loss_plot.png`: loss against iteration, log loss axis to show all three curves.
- `test_report.md`: runtime test outcomes; a failing check makes the test script exit with nonzero status.

A successful run produces these files and prints `18/18 passed`. The executed `calculations.ipynb` includes formulas, hand checks and actual outputs. `PLAN.md` describes the implementation order before the first run.

## Observations from the actual run
1. Changing the final hour from 5 to 25 increases mean from 3 to 5.5 hours and population variance from 1.5 to 55.25 hours². Median remains 3. An extreme input affects squared deviations strongly; check whether it is a recording error before using such data.
2. The normal Pearson correlation is about 0.9900, falling to 0.6629 after the outlier. The constant vector has zero standard deviation; correlation is undefined, not zero. The code returns `None` and reports the reason without a divide-by-zero warning.
3. Starting at x=0, loss 9, all rates decrease loss for all 50 steps. Final losses are 1.193576003 (0.01), 0.00023905259 (0.05), and 1.833332379e-9 (0.1). Rate 0.1 is fastest for this quadratic and these settings only.

## References consulted
- NumPy variance conventions: https://numpy.org/doc/stable/reference/generated/numpy.var.html
- NumPy correlation: https://numpy.org/doc/stable/reference/generated/numpy.corrcoef.html
- NumPy covariance: https://numpy.org/doc/stable/reference/generated/numpy.cov.html
- OpenStax, measures of spread: https://openstax.org/books/introductory-statistics-2e/pages/2-7-measures-of-the-spread-of-the-data
- Scikit-learn example index (gradient descent context): https://scikit-learn.org/stable/auto_examples/
- Scikit-learn repository (linear models and SGD context): https://github.com/scikit-learn/scikit-learn/blob/main/doc/modules/linear_model.rst
