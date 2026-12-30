import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

correlation = tips.corr(numeric_only=True)

print(correlation)


sns.heatmap(
    correlation,
    annot=True,
    fmt=".2f",
    cmap="coolwarm",
    vmin=-1,
    vmax=1,
    center=0,
    linewidths=0.5,
    linecolor="white",
)

plt.show()
