# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.pairplot(data=tips)

# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.pairplot(
#     data=tips,
#     vars=["total_bill", "tip", "size"],
#     hue="sex",
#     palette="Set2",
#     kind="scatter",
#     diag_kind="hist",
#     corner=True,
#     height=3,
#     aspect=1,
# )

# plt.show()


import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.jointplot(data=tips, x="total_bill", y="tip", kind="kde")

plt.show()

# pairplot() compares relationships between multiple numerical columns.
# Diagonal plots show individual variable distributions.
# hue separates categories using different colours.
# vars selects specific columns for pairplot().
# corner=True removes duplicate mirrored plots.
# jointplot() shows the relationship between two numerical variables.
# kind controls the type of central plot in jointplot().
# reg adds a regression line to show the overall trend.
# hist displays relationships using rectangular bins.
# kde displays data concentration using smooth density contours.
# hex displays data concentration using hexagonal bins.
