# analysis.py
# Email: 22f3002203@ds.study.iitm.ac.in

import marimo as mo
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# Cell 1: Load dataset and basic preprocessing
# Data flow: raw -> dataframe -> numeric arrays
df = pd.DataFrame({
    "x": np.linspace(0, 10, 100),
    "y": np.sin(np.linspace(0, 10, 100))
})

# Cell 2: Interactive slider widget
# Controls number of data points shown in plot
slider = mo.ui.slider(start=10, stop=100, step=10, value=50)

# Cell 3: Plot depends on both df and slider
subset = df.iloc[:slider.value]

fig, ax = plt.subplots()
ax.plot(subset["x"], subset["y"], label="y = sin(x)")
ax.set_title(f"Interactive sine wave (first {slider.value} points)")
ax.legend()

mo.ui.pyplot(fig)

# Cell 4: Dynamic markdown output based on widget state
mo.md(f"""
### 📊 Interactive Analysis

Showing **{slider.value}** data points out of {len(df)}.

Slider position: {slider.value} {"🟢" * (slider.value // 10)}
""")
