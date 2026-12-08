"""Run independent numerical checks and write the observed test results."""
import math
import numpy as np
from study_statistics import HOURS, MARKS, OUT, RATES, summarize, paired, gradient_descent


def main():
    rows = []
    def check(case, inputs, expected, actual, passed):
        rows.append((case, inputs, str(expected), str(actual), "PASS" if passed else "FAIL"))
    def exact(case, inputs, expected, actual):
        check(case, inputs, expected, f"{actual:.12g}",
              math.isclose(actual, expected, rel_tol=1e-9, abs_tol=1e-9))

    normal = summarize(HOURS)
    exact("T01", "Normal hours: sum 24 / 8", 3, normal["mean"])
    exact("T02", "Normal hours: middle pair 3, 3", 3, normal["median"])
    exact("T03", "Squared deviations sum 12 / 8", 1.5, normal["population_variance"])
    exact("T04", "Squared deviations sum 12 / 7", 12/7, normal["sample_variance"])
    exact("T05", "Paired normal vectors", 1684, paired(HOURS, MARKS)["dot_product"])
    exact("T06", "Paired normal vectors: centered product sum 133 / 7", 19, paired(HOURS, MARKS)["sample_covariance"])
    r = paired(HOURS, MARKS)["correlation"]
    exact("T07", "Normal vectors: centered sums 133, 12, 1503.875", 133/math.sqrt(12*1503.875), r)
    changed = HOURS.copy()
    changed[-1] = 25
    s = summarize(changed)
    exact("T08", "Last hour 5 -> 25", 5.5, s["mean"])
    exact("T09", "Last hour 5 -> 25", 3, s["median"])
    exact("T10", "Last hour 5 -> 25; squared deviations sum 442", 55.25, s["population_variance"])
    constant = np.full(8, 5.0)
    exact("T11", "Eight fives", 0, summarize(constant)["population_std"])
    r = paired(constant, MARKS)["correlation"]
    check("T12", "Eight fives with marks", "None (undefined)", r, r is None)
    first = gradient_descent(0.1)[1]
    exact("T13", "x0=0, gradient=-6, rate=0.1", 0.6, first[1])
    exact("T14", "First loss: (0.6-3)^2", 5.76, first[2])
    finals = []
    for i, rate in enumerate(RATES, 15):
        history = gradient_descent(rate)
        losses = [row[2] for row in history]
        ok = len(losses) == 51 and all(b < a for a, b in zip(losses, losses[1:]))
        check(f"T{i}", f"Rate {rate}; 50 updates", "51 finite losses, each smaller than previous",
              f"{len(losses)} losses; final={losses[-1]:.10g}; decreasing={ok}", ok and all(map(math.isfinite, losses)))
        finals.append(losses[-1])
    check("T18", "Rates 0.01, 0.05, 0.1", "final loss: 0.01 > 0.05 > 0.1", finals, finals[0] > finals[1] > finals[2])
    OUT.mkdir(exist_ok=True)
    count = sum(row[-1] == "PASS" for row in rows)
    report = ["# Test report", "", "Numerical tolerance: relative and absolute 1e-9. Results are evaluated at runtime.", "",
              "| Case | Input | Expected behavior | Actual behavior | Result |", "|---|---|---|---|---|"]
    report += ["| " + " | ".join(row) + " |" for row in rows]
    report += ["", f"**{count}/{len(rows)} passed.**", "", "Sheet 3 reproduction: BLOCKED — original inputs/code not provided. Sheet 5 practice alternative executed separately."]
    (OUT / "test_report.md").write_text("\n".join(report)+"\n", encoding="utf-8")
    print(f"{count}/{len(rows)} passed. See outputs/test_report.md")
    if count != len(rows):
        raise SystemExit(1)


if __name__ == "__main__":
    main()
