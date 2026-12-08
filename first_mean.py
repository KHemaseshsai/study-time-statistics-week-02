"""First operation using the sample values from Sheet 5."""
from pathlib import Path
import numpy as np

hours = np.array([1.0, 1.5, 2.0, 2.5, 3.0, 3.5, 4.0, 5.0])
result = f"Input: {hours.tolist()}\nMean: {np.mean(hours):.6f} hours\n"
out = Path(__file__).resolve().parent / "outputs"
out.mkdir(exist_ok=True)
(out / "first_run.txt").write_text(result, encoding="utf-8")
print(result, end="")
