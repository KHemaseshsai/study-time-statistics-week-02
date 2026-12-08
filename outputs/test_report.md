# Test report

Numerical tolerance: relative and absolute 1e-9. Results are evaluated at runtime.

| Case | Input | Expected behavior | Actual behavior | Result |
|---|---|---|---|---|
| T01 | Normal hours: sum 24 / 8 | 3 | 3 | PASS |
| T02 | Normal hours: middle pair 3, 3 | 3 | 3 | PASS |
| T03 | Squared deviations sum 12 / 8 | 1.5 | 1.5 | PASS |
| T04 | Squared deviations sum 12 / 7 | 1.7142857142857142 | 1.71428571429 | PASS |
| T05 | Paired normal vectors | 1684 | 1684 | PASS |
| T06 | Paired normal vectors: centered product sum 133 / 7 | 19 | 19 | PASS |
| T07 | Normal vectors: centered sums 133, 12, 1503.875 | 0.9900454861042769 | 0.990045486104 | PASS |
| T08 | Last hour 5 -> 25 | 5.5 | 5.5 | PASS |
| T09 | Last hour 5 -> 25 | 3 | 3 | PASS |
| T10 | Last hour 5 -> 25; squared deviations sum 442 | 55.25 | 55.25 | PASS |
| T11 | Eight fives | 0 | 0 | PASS |
| T12 | Eight fives with marks | None (undefined) | None | PASS |
| T13 | x0=0, gradient=-6, rate=0.1 | 0.6 | 0.6 | PASS |
| T14 | First loss: (0.6-3)^2 | 5.76 | 5.76 | PASS |
| T15 | Rate 0.01; 50 updates | 51 finite losses, each smaller than previous | 51 losses; final=1.193576003; decreasing=True | PASS |
| T16 | Rate 0.05; 50 updates | 51 finite losses, each smaller than previous | 51 losses; final=0.00023905259; decreasing=True | PASS |
| T17 | Rate 0.1; 50 updates | 51 finite losses, each smaller than previous | 51 losses; final=1.833332379e-09; decreasing=True | PASS |
| T18 | Rates 0.01, 0.05, 0.1 | final loss: 0.01 > 0.05 > 0.1 | [1.1935760030527789, 0.00023905258998828394, 1.8333323787185533e-09] | PASS |

**18/18 passed.**

Sheet 3 reproduction: BLOCKED — original inputs/code not provided. Sheet 5 practice alternative executed separately.
