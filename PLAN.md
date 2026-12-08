# Implementation plan

- Inputs: the eight paired values shown in Sheet 5 for a preliminary practice run; a different, self-created eight-day dataset for the independent experiment. Change its last study hour from 5 to 25 while keeping marks unchanged. Use eight fives for the constant-vector case.
- Expected output: descriptive statistics, dot product, sample and population covariance, Pearson correlation (undefined for constant data), loss histories and test results. The outlier should increase mean and variance without changing the median.
- Order: save the first mean calculation; run the practice example; calculate independent summaries; change one value; check constant data; run gradient descent from x=0 on L(x)=(x-3)^2 for 50 updates at 0.01, 0.05 and 0.1; test and plot results; execute the notebook.
- Dependencies: Python, NumPy and Matplotlib; Jupyter/IPython only for notebook execution. No external data or ML model required.
- Missing input: Sheet 3 was not supplied. The practice example uses the Sheet 5 sample and an explicitly chosen quadratic loss instead; it is not an exact reproduction of Sheet 3. The middle rate 0.05, starting point and iteration count are local choices.
