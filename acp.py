import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

df = pd.read_csv("IMDB Dataset.csv")

print(df.head(3))

print(df.tail(3))

print(df.info())

print(df.isnull().sum())

subset = df.iloc[40:75]

print(subset)

print(df.loc[df['No_of_Votes'].idxmax()])

sns.boxplot(x=df['IMDB_Rating'])
plt.show()

sns.boxplot(x=df['Runtime'])
plt.show()

plt.scatter(df['IMDB_Rating'], df['Runtime'])
plt.xlabel('IMDB_Rating')
plt.ylabel('Runtime')
plt.show()

sns.histplot(df['IMDB_Rating'], kde=True)
plt.show()

sns.histplot(df['Runtime'], kde=True)
plt.show()

sns.countplot(x="Certificate", data=df)
plt.show()