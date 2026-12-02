import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns 
from sklearn.model_selection import StratifiedShuffleSplit
url ="https://raw.githubusercontent.com/ageron/handson-ml2/master/datasets/housing/housing.csv"

df = pd.read_csv(url)
print(df.head())
print(df.info())
print(df.describe())
  
missing = df.isnull().sum().sort_values(ascending=False)
print(missing)
print(df['ocean_proximity'].value_counts())

df.hist(bins = 30, figsize = (15,10))
plt.tight_layout()
plt.show()
df["income_cut"] = pd.cut(
    df["median_income"],
    bins=[0,1.5,3,4.5,6,np.inf],
    labels=[1,2,3,4,5]
)

df["income_cut"].hist()

plt.xlabel("Income Category")
plt.ylabel("Number of Districts")
plt.title("Income Category Distribution")

plt.show()

split = StratifiedShuffleSplit(
    n_splits=1,
    test_size=0.2,
    random_state=42
)

for train_index, test_index in split.split(df, df["income_cut"]):
    train_set = df.loc[train_index].copy()
    test_set = df.loc[test_index].copy()
  
print(train_set.shape)
print(test_set.shape)

for dataset in (train_set, test_set):
    dataset.drop("income_cut", axis=1, inplace=True)

housing = train_set.copy()

corr_matrix = housing.corr(numeric_only=True)

print(corr_matrix["median_house_value"].sort_values(ascending=False))

plt.figure(figsize=(10,8))

sns.heatmap(
    corr_matrix,
    annot=True,
    fmt=".2f",
    cmap="coolwarm"
)

plt.title("Correlation Heatmap")

plt.show()

housing.plot(
    kind="scatter",
    x="median_income",
    y="median_house_value",
    alpha=0.3,
    figsize=(8,6)
)

plt.title("Median Income vs Median House Value")

plt.show()