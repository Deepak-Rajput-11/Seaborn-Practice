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

# corr() calculates the correlation between numerical columns.
# heatmap() visualizes numerical data using colours.
# annot=True displays values inside heatmap cells.
# fmt controls the numerical format displayed in cells.
# cmap controls the colour scheme.
# vmin and vmax set the minimum and maximum colour-scale values.
# center sets the middle value of the colour scale.
# linewidths and linecolor customize cell borders.
