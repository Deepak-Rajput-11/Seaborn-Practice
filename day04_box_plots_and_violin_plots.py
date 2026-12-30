# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.boxplot(data=tips, x="day", y="total_bill")

# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.boxplot(
#     data=tips,
#     x="day",
#     y="total_bill",
#     hue="sex",
#     palette="Set2",
#     order=["Thur", "Fri", "Sat", "Sun"],
#     width=0.6,
#     linewidth=1.5,
#     showfliers=True,
# )

# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.violinplot(data=tips, x="day", y="total_bill")

# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# # Mini box plot inside
# sns.violinplot(data=tips, x="day", y="total_bill", inner="box")

# # Quartile lines
# sns.violinplot(data=tips, x="day", y="total_bill", inner="quart")

# # Individual points
# sns.violinplot(data=tips, x="day", y="total_bill", inner="point")

# # Individual lines
# sns.violinplot(data=tips, x="day", y="total_bill", inner="stick")

# # No inner representation
# sns.violinplot(data=tips, x="day", y="total_bill", inner=None)

# plt.show()


import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.violinplot(
    data=tips,
    x="day",
    y="total_bill",
    hue="sex",
    palette="Set2",
    inner="quart",
    split=True,
    density_norm="width",
    bw_adjust=0.8,
    cut=0,
    linewidth=1.5,
)

plt.show()


# boxplot() summarizes numerical data using median, quartiles, whiskers and outliers.
# showfliers controls whether outlier points are displayed.
# whis controls the range of the whiskers.
# violinplot() displays the distribution and concentration of numerical data.
# Wider violin sections indicate a higher concentration of observations.
# inner controls the representation displayed inside the violin.
# split displays two hue categories on opposite halves of a violin.
# density_norm controls how violin widths are scaled.
# bw_adjust controls the smoothness of the violin shape.
# cut controls how far the violin extends beyond the observed data range.
# orient controls the direction of the plot.
