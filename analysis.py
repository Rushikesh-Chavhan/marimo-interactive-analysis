# analysis.py
# Author: Rushikesh Chavhan
# Email: 24f3002795@ds.study.iitm.ac.in
# Interactive Data Analysis Notebook using Marimo

import marimo as mo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---
# Cell 1: Dataset creation
# This cell defines a synthetic dataset. Other cells depend on this data.
x = np.linspace(0, 10, 200)
y = 3 * x + np.random.normal(0, 2, 200)
data = pd.DataFrame({"x": x, "y": y})
data.head()
# ---

# ---
# Cell 2: Interactive widget
# User can select sample size from dataset using a slider.
sample_size = mo.ui.slider(10, 200, value=50, label="Select Sample Size")
sample_size
# ---

# ---
# Cell 3: Variable dependency
# This cell depends on both dataset (Cell 1) and sample_size (Cell 2).
sample = data.sample(sample_size.value, random_state=42)
sample.describe()
# ---

# ---
# Cell 4: Visualization
# Plot sampled data. Depends on sample (Cell 3).
fig, ax = plt.subplots()
ax.scatter(sample["x"], sample["y"], c="blue", alpha=0.6, label="Sampled Points")
ax.set_xlabel("X values")
ax.set_ylabel("Y values")
ax.set_title(f"Scatter plot of {sample_size.value} samples")
ax.legend()
fig
# ---

# ---
# Cell 5: Dynamic Markdown
# Output changes reactively with slider value.
mo.md(f"### 📊 Current sample size: **{sample_size.value}** points")
# ---

