# week 9 assignment - python

#### TITANIC AGE DATA AND GRAPH ####

import pandas as pd
import matplotlib.pyplot as plt 

#1. load csv and print age mean and column number
df = pd.read_csv("titanic.csv")
print(df["Age"].mean())
print(len(df))

#2. Age histogram
df["Age"].plot.hist()
plt.title ("Age of passengers")
plt.xlabel("Age")
plt.savefig("age_hist", dpi = 300)