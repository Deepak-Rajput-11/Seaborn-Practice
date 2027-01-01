# Day 7 — Final Practice


# 1. Scatter Plot

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.scatterplot(data=tips, x="total_bill", y="tip", hue="sex", style="time")

# plt.show()


# 2. Histogram

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")
# sns.histplot(data=tips, x="total_bill", bins=20, kde=True, hue="sex", multiple="stack")

# plt.show()


# 3. Bar Plot

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.barplot(data=tips, x="day", y="tip", hue="sex", estimator=sum,palette="Set2")
# plt.show()


# 4. Box Plot

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.boxplot(data=tips, x="day", y="total_bill",hue="sex",showfliers=False,palette="Set2")

# plt.show()


# 5. Heatmap and Correlation

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# correlation = tips.corr(numeric_only=True)

# print(correlation)


# sns.heatmap(
#     correlation,
#     annot=True,
#     fmt=".2f",
#     cmap="coolwarm",
#     vmin=-1,
#     vmax=1,
#     center=0,
# )

# plt.show()


# 6. Pairplot

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.pairplot(
#     data=tips,
#     vars=["total_bill", "tip", "size"],
#     hue="sex",
#     palette="Set2",
#     corner=True,
#     height=3,

# )

# plt.show()


# 7. Jointplot

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.jointplot(data=tips, x="total_bill", y="tip", kind="reg")

# plt.show()


# Key Learning Points

# scatterplot() displays relationships between two numerical variables.
# hue separates categories using different colours.
# style separates categories using different marker shapes.
# histplot() visualizes numerical data distributions.
# bins controls the number of histogram intervals.
# kde=True adds a smooth density curve.
# barplot() compares numerical values across categories.
# estimator=sum calculates totals instead of averages.
# boxplot() summarizes data using median, quartiles and whiskers.
# showfliers=False hides outlier points.
# corr() calculates correlations between numerical columns.
# heatmap() visualizes numerical values using colours.
# pairplot() compares relationships between multiple numerical columns.
# jointplot() displays the relationship between two variables and their distributions.
# kind controls the type of central plot in jointplot().
