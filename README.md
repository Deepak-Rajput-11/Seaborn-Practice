# Seaborn Practice

A practical journey of learning Seaborn for statistical data visualization in Python, covering charts, plots, and data analysis techniques.

## Topics Covered

### Day 1 — Introduction to Seaborn

**File:** `day01_introduction_to_seaborn.py`

- Introduction to Seaborn and its relationship with Matplotlib.
- Loading built-in datasets using `sns.load_dataset()`.
- Creating scatter plots using `sns.scatterplot()`.
- Understanding `data`, `x`, and `y` parameters.
- Using `hue` to distinguish categories through colours.
- Using `style` to distinguish categories through marker shapes.
- Understanding statistical data visualization.

### Day 2 — Histograms and Distributions

**File:** `day02_histograms_and_distributions.py`

- Understanding data distributions and histograms.
- Creating histograms using `sns.histplot()`.
- Controlling intervals using `bins`.
- Adding density curves using `kde`.
- Understanding `stat`: count, frequency, density and probability.
- Comparing categories using `hue`.
- Displaying distributions using `multiple`: layer, dodge, stack and fill.
- Changing histogram appearance using `element`: bars, step and poly.

### Day 3 — Bar Plots and Count Plots

**File:** `day03_bar_plots_and_count_plots.py`

- Creating bar plots using `sns.barplot()`.
- Understanding the default mean estimator and using `estimator=sum`.
- Understanding error bars: confidence intervals and standard deviation.
- Comparing categories using `hue`.
- Customizing category order using `order`.
- Changing plot colours using `palette`.
- Creating count plots using `sns.countplot()`.
- Controlling category order using `hue_order`.
- Displaying counts and percentages using `stat`.

### Day 4 — Box Plots and Violin Plots

**File:** `day04_box_plots_and_violin_plots.py`

- Creating box plots using `sns.boxplot()`.
- Understanding median, quartiles, whiskers and outliers.
- Customizing box plots using `hue`, `order`, `palette` and `width`.
- Controlling outlier visibility using `showfliers`.
- Creating violin plots using `sns.violinplot()`.
- Understanding data distribution and concentration.
- Exploring `inner`: box, quart, point, stick and None.
- Comparing categories using `hue` and `split`.
- Controlling violin width using `density_norm`.
- Adjusting violin smoothness using `bw_adjust` and `cut`.

### Day 5 — Heatmaps and Correlation

**File:** `day05_heatmaps_and_correlation.py`

- Understanding correlation between numerical variables.
- Calculating correlation using Pandas `corr()`.
- Understanding positive, negative and zero correlation.
- Visualizing correlation matrices using `sns.heatmap()`.
- Displaying values using `annot` and `fmt`.
- Customizing heatmaps using `cmap`, `vmin`, `vmax` and `center`.
- Customizing cell borders and colour bars.

### Day 6 — Pairplot and Jointplot

**File:** `day06_pairplot_and_jointplot.py`

- Creating pairplots using `sns.pairplot()`.
- Comparing multiple numerical variables in one grid.
- Understanding diagonal distributions and scatterplots.
- Customizing pairplots using `hue`, `vars`, `palette`, and `corner`.
- Creating jointplots using `sns.jointplot()`.
- Exploring jointplot types: scatter, reg, hist, kde, and hex.
- Understanding regression lines and data concentration.

### Day 7 — Final Practice and Review

**File:** `day07_final_practice.py`

- Practising scatter plots using `sns.scatterplot()`.
- Practising histograms using `sns.histplot()`.
- Practising bar plots using `sns.barplot()`.
- Revising box plots using `sns.boxplot()`.
- Practising correlation heatmaps using `sns.heatmap()`.
- Revising pairplots using `sns.pairplot()`.
- Practising jointplots using `sns.jointplot()`.
- Reviewing important Seaborn concepts and parameters.

## Status

Completed — 7-Day Seaborn Learning Sprint.

## Learning Outcome

- Learned to create and customize common statistical visualizations using Seaborn.
- Practised exploring distributions, comparing categories, and examining relationships between numerical variables.
- Gained practical experience using Seaborn with Pandas and Matplotlib for data visualization.
