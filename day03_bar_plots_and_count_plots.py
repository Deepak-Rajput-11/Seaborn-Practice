# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.barplot(data=tips, x="day", y="tip", errorbar=None, estimator=sum)
# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.barplot(data=tips, x="day", y="tip", errorbar="sd", hue="smoker")

# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.barplot(data=tips, x="day", y="tip", order=["Thur", "Fri", "Sat", "Sun"])

# plt.show()


# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.barplot(data=tips, x="day", y="tip", palette="Set2")

# plt.show()


import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.countplot(
    data=tips,
    x="day",
    hue="sex",
    order=["Thur", "Fri", "Sat", "Sun"],
    hue_order=["Female", "Male"],
    palette="Set2",
    stat="percent",
)

plt.show()


# barplot() compares a numerical value across categories.
# By default, barplot() calculates the mean of each category.
# estimator=sum calculates the total instead of the mean.
# errorbar controls the uncertainty or variation displayed around estimates.
# hue separates categories using different colours.
# order controls the order of categories on the axis.
# palette changes the colour scheme of the plot.
# countplot() displays the number of observations in each category.
# stat controls whether countplot() displays counts, percentages or proportions.
# hue_order controls the order of categories represented by hue.
