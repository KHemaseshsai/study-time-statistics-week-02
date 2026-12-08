"""Independent numerical experiment; all input values are fictional."""
from pathlib import Path
import csv
import platform
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = Path(__file__).resolve().parent / "outputs"
HOURS = np.array([1, 2, 2, 3, 3, 4, 4, 5], dtype=float)
MARKS = np.array([43, 54, 51, 63, 67, 75, 79, 85], dtype=float)
RATES = (0.01, 0.05, 0.1)


def summarize(values):
    return {"mean": np.mean(values), "median": np.median(values),
            "population_variance": np.var(values, ddof=0),
            "sample_variance": np.var(values, ddof=1),
            "population_std": np.std(values, ddof=0),
            "sample_std": np.std(values, ddof=1)}


def paired(x, y):
    # Pearson correlation divides by both standard deviations.
    constant = np.std(x) == 0 or np.std(y) == 0
    return {"dot_product": np.dot(x, y),
            "population_covariance": np.cov(x, y, ddof=0)[0, 1],
            "sample_covariance": np.cov(x, y, ddof=1)[0, 1],
            "correlation": None if constant else np.corrcoef(x, y)[0, 1]}


def gradient_descent(rate, start=0.0, steps=50):
    # Minimize L(x) = (x - 3)^2; derivative = 2(x - 3).
    x = float(start)
    history = [(0, x, (x - 3)**2)]
    for i in range(1, steps + 1):
        x -= rate * 2 * (x - 3)
        history.append((i, x, (x - 3)**2))
    return history


def format_results(values):
    return "\n".join(f"{key}: {value:.10g}" if value is not None
                     else f"{key}: undefined (zero standard deviation)"
                     for key, value in values.items())


def main():
    OUT.mkdir(exist_ok=True)
    outlier = HOURS.copy()
    outlier[-1] = 25
    constant = np.full(8, 5.0)
    lines = [f"Python {platform.python_version()}, NumPy {np.__version__}, Matplotlib {matplotlib.__version__}",
             f"Quiz marks: {MARKS.tolist()}", "Fictional data; variance in hours squared."]
    cases = {"Normal": HOURS, "Outlier": outlier, "Constant": constant}
    for name, values in cases.items():
        lines.extend([f"\n{name}: {values.tolist()}", format_results(summarize(values)),
                      format_results(paired(values, MARKS))])
    lines.extend(["\nGradient descent: L(x)=(x-3)^2, x0=0, 50 updates"])
    with (OUT / "loss_history.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["learning_rate", "iteration", "parameter", "loss"])
        for rate in RATES:
            history = gradient_descent(rate)
            writer.writerows((rate, *row) for row in history)
            iterations, parameters, losses = zip(*history)
            decreases = all(b < a for a, b in zip(losses, losses[1:]))
            lines.append(f"rate={rate:.2f}: initial={losses[0]:.10g}, first={losses[1]:.10g}, final={losses[-1]:.10g}, x={parameters[-1]:.10g}, strictly decreasing={decreases}")
            plt.semilogy(iterations, losses, label=f"Rate {rate}")
    plt.xlabel("Iteration (0 = before updates)")
    plt.ylabel("Loss (log scale)")
    plt.title("Gradient descent: same starting point, three learning rates")
    plt.grid(alpha=0.25)
    plt.legend()
    plt.tight_layout()
    plt.savefig(OUT / "loss_plot.png", dpi=160)
    plt.close()
    report = "\n".join(lines) + "\n"
    (OUT / "experiment_results.txt").write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()
