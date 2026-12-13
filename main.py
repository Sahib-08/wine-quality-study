import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import seaborn as sns
import scipy

df = pd.read_csv(snakemake.input[0])

df_quality_1 = df[df["quality"] == 1]
df_quality_2 = df[df["quality"] == 2]
df_quality_3 = df[df["quality"] == 3]
df_quality_4 = df[df["quality"] == 4]
df_quality_5 = df[df["quality"] == 5]
df_quality_6 = df[df["quality"] == 6]
df_quality_7 = df[df["quality"] == 7]
df_quality_8 = df[df["quality"] == 8]
df_quality_9 = df[df["quality"] == 9]
df_quality_10 = df[df["quality"] == 10]

plt.boxplot([df_quality_1["fixed.acidity"], df_quality_2["fixed.acidity"], df_quality_3["fixed.acidity"], df_quality_4["fixed.acidity"], df_quality_5["fixed.acidity"], df_quality_6["fixed.acidity"], df_quality_7["fixed.acidity"], df_quality_8["fixed.acidity"], df_quality_9["fixed.acidity"], df_quality_10["fixed.acidity"]])
plt.title("Fixed Acidity by Quality")
plt.savefig(snakemake.output.fixed_acidity)
plt.show()

plt.boxplot([df_quality_1["volatile.acidity"], df_quality_2["volatile.acidity"], df_quality_3["volatile.acidity"], df_quality_4["volatile.acidity"], df_quality_5["volatile.acidity"], df_quality_6["volatile.acidity"], df_quality_7["volatile.acidity"], df_quality_8["volatile.acidity"], df_quality_9["volatile.acidity"], df_quality_10["volatile.acidity"]])
plt.title("Volatile Acidity by Quality")
plt.savefig(snakemake.output.volatile_acidity)
plt.show()

plt.boxplot([df_quality_1["citric.acid"], df_quality_2["citric.acid"], df_quality_3["citric.acid"], df_quality_4["citric.acid"], df_quality_5["citric.acid"], df_quality_6["citric.acid"], df_quality_7["citric.acid"], df_quality_8["citric.acid"], df_quality_9["citric.acid"], df_quality_10["citric.acid"]])
plt.title("Citric Acid by Quality")
plt.savefig(snakemake.output.citric_acid)
plt.show()

plt.boxplot([df_quality_1["residual.sugar"], df_quality_2["residual.sugar"], df_quality_3["residual.sugar"], df_quality_4["residual.sugar"], df_quality_5["residual.sugar"], df_quality_6["residual.sugar"], df_quality_7["residual.sugar"], df_quality_8["residual.sugar"], df_quality_9["residual.sugar"], df_quality_10["residual.sugar"]])
plt.title("Residual Sugar by Quality")
plt.savefig(snakemake.output.residual_sugar)
plt.show()

plt.boxplot([df_quality_1["chlorides"], df_quality_2["chlorides"], df_quality_3["chlorides"], df_quality_4["chlorides"], df_quality_5["chlorides"], df_quality_6["chlorides"], df_quality_7["chlorides"], df_quality_8["chlorides"], df_quality_9["chlorides"], df_quality_10["chlorides"]])
plt.title("Chlorides by Quality")
plt.savefig(snakemake.output.chlorides)
plt.show()

plt.boxplot([df_quality_1["free.sulfur.dioxide"], df_quality_2["free.sulfur.dioxide"], df_quality_3["free.sulfur.dioxide"], df_quality_4["free.sulfur.dioxide"], df_quality_5["free.sulfur.dioxide"], df_quality_6["free.sulfur.dioxide"], df_quality_7["free.sulfur.dioxide"], df_quality_8["free.sulfur.dioxide"], df_quality_9["free.sulfur.dioxide"], df_quality_10["free.sulfur.dioxide"]])
plt.title("Free Sulfur Dioxide by Quality")
plt.savefig(snakemake.output.free_sulfur_dioxide)
plt.show()

plt.boxplot([df_quality_1["total.sulfur.dioxide"], df_quality_2["total.sulfur.dioxide"], df_quality_3["total.sulfur.dioxide"], df_quality_4["total.sulfur.dioxide"], df_quality_5["total.sulfur.dioxide"], df_quality_6["total.sulfur.dioxide"], df_quality_7["total.sulfur.dioxide"], df_quality_8["total.sulfur.dioxide"], df_quality_9["total.sulfur.dioxide"], df_quality_10["total.sulfur.dioxide"]])
plt.title("Total Sulfur Dioxide by Quality")
plt.savefig(snakemake.output.total_sulfur_dioxide)
plt.show()

plt.boxplot([df_quality_1["density"], df_quality_2["density"], df_quality_3["density"], df_quality_4["density"], df_quality_5["density"], df_quality_6["density"], df_quality_7["density"], df_quality_8["density"], df_quality_9["density"], df_quality_10["density"]])
plt.title("Density by Quality")
plt.savefig(snakemake.output.density)
plt.show()

plt.boxplot([df_quality_1["pH"], df_quality_2["pH"], df_quality_3["pH"], df_quality_4["pH"], df_quality_5["pH"], df_quality_6["pH"], df_quality_7["pH"], df_quality_8["pH"], df_quality_9["pH"], df_quality_10["pH"]])
plt.title("pH by Quality")
plt.savefig(snakemake.output.ph)
plt.show()

plt.boxplot([df_quality_1["sulphates"], df_quality_2["sulphates"], df_quality_3["sulphates"], df_quality_4["sulphates"], df_quality_5["sulphates"], df_quality_6["sulphates"], df_quality_7["sulphates"], df_quality_8["sulphates"], df_quality_9["sulphates"], df_quality_10["sulphates"]])
plt.title("Sulphates by Quality")
plt.savefig(snakemake.output.sulphates)
plt.show()

plt.boxplot([df_quality_1["alcohol"], df_quality_2["alcohol"], df_quality_3["alcohol"], df_quality_4["alcohol"], df_quality_5["alcohol"], df_quality_6["alcohol"], df_quality_7["alcohol"], df_quality_8["alcohol"], df_quality_9["alcohol"], df_quality_10["alcohol"]])
plt.title("Alcohol by Quality")
plt.savefig(snakemake.output.alcohol)
plt.show()

print(df_quality_3["alcohol"].mean())
print(df_quality_5["alcohol"].mean())
print(df_quality_9["alcohol"].mean())

print(len(df))
print(len(df_quality_3))
print(len(df_quality_4))
print(len(df_quality_5))
print(len(df_quality_6))
print(len(df_quality_7))
print(len(df_quality_8))
print(len(df_quality_9))

matrix = df.corr(method="spearman", numeric_only=True)
plt.figure(figsize=(16, 9))
sns.heatmap(matrix, cmap="coolwarm", annot=True)
plt.savefig(snakemake.output.heatmap)
plt.show()

p_matrix = pd.DataFrame(scipy.stats.spearmanr(df).pvalue, index=df.columns, columns=df.columns)
plt.figure(figsize=(16, 9))
sns.heatmap(p_matrix, cmap="coolwarm", annot=True)
plt.savefig(snakemake.output.p_heatmap)
plt.show()