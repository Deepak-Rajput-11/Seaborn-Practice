# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.scatterplot(data=tips, x="total_bill", y="tip", hue="sex")

# plt.show()


import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.scatterplot(data=tips, x="total_bill", y="tip", hue="sex", style="time")

plt.show()

# Seaborn is built on Matplotlib and simplifies statistical data visualization.
# load_dataset() loads Seaborn's built-in example dataset.
# scatterplot() displays the relationship between two numerical variables.
# hue separates categories using different colours.
# style separates categories using different marker shapes.
