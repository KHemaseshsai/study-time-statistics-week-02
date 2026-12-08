"""Practice substitute: Sheet 5 sample data, not the unavailable Sheet 3."""
import numpy as np
from study_statistics import summarize, paired, gradient_descent, format_results, OUT

hours = np.array([1, 1.5, 2, 2.5, 3, 3.5, 4, 5], dtype=float)
marks = np.array([42, 48, 55, 62, 68, 74, 81, 88], dtype=float)
history = gradient_descent(0.05)
report = (f"Sheet 5 practice sample (Sheet 3 unavailable)\nHours: {hours.tolist()}\n"
          f"Marks: {marks.tolist()}\n{format_results(summarize(hours))}\n"
          f"{format_results(paired(hours, marks))}\n"
          f"Quadratic practice, rate 0.05: initial loss={history[0][2]:.10g}, final loss={history[-1][2]:.10g}\n")
OUT.mkdir(exist_ok=True)
(OUT / "walkthrough_practice.txt").write_text(report, encoding="utf-8")
print(report, end="")
