# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.histplot(data=tips, x="total_bill", bins=10, kde=True,stat="probability")

# plt.show()

# import seaborn as sns
# import matplotlib.pyplot as plt

# tips = sns.load_dataset("tips")

# sns.histplot(data=tips, x="total_bill", hue="smoker", multiple="dodge")

# plt.show()

import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

sns.histplot(
    data=tips,
    x="total_bill",
    bins=20,
    kde=True,
    hue="smoker",
    multiple="stack",
    element="bars",
)

plt.show()

# histplot() creates histograms to understand data distributions.
# bins controls the number of intervals.
# kde=True adds a smooth density curve.
# stat controls what the Y-axis represents.
# multiple controls how categories are displayed.
# element controls the appearance of histogram bars.
