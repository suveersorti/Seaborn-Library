#Importing necessary Libraries
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Loading the data set
df = pd.read_csv("USA_Housing.csv")
#Displaying the first 10 rows
print(df.head(10))
print(df.info())
print(df.describe())
print(df.columns)
sns.pairplot(df.select_dtypes(include=[np.number]))
sns.heatmap(df.select_dtypes(include=[np.number]).corr(), annot=True)
plt.show()

