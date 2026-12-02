import numpy as np
import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns
cols = [
    'fLength',
    'fWidth',
    'fSize',
    'fConc',
    'fConc1',
    'fAsym',
    'fM3Long',
    'fM3Trans',
    'fAlpha',
    'fDist',
    'class'
]
df  = pd.read_csv(r'c:\Users\Shoxrux\AppData\Local\Temp\Rar$DRa18176.18118\magic04.data', names = cols)
df['class']=(df['class'] == 'g').astype(int)

for label in cols[:-1]:
    plt.hist(
        df[df['class'] == 1][label],
            color ='blue',
            label ='gamma',
            alpha = 0.7,
            density = True
            )
    plt.hist(
        df[df['class'] == 0][label],
            color ='red',
            label ='hadron',
            alpha = 0.7,
            density = True
            )
    plt.title(label)
    plt.ylabel('Probability')
    plt.xlabel(label)
    plt.legend()
    # plt.show()
    
from sklearn.model_selection import StratifiedShuffleSplit

split = StratifiedShuffleSplit(
    n_splits=1,
    test_size=0.2,
    random_state=42
)
for train_index, test_index in split.split(df,df['class']):
    train_set = df.loc[train_index]
    test_set = df.loc[test_index]
print(train_set["class"].value_counts(normalize=True))
print(test_set["class"].value_counts(normalize=True))