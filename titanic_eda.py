import pandas as pd 
import matplotlib.pyplot as plt 
import seaborn as sns 
import numpy as np 
df=pd.read_csv("train.csv")
print(df.head())

print(df.isnull().sum())

df["Age"].fillna(df["Age"].mean(), inplace=True)
df["Embarked"].fillna(df["Embarked"].mode()[0],inplace=True)
df.drop(columns=["Cabin"],inplace=True)

sns.countplot(x="Survived",data=df)
plt.title("survival count")
plt.show()

sns.countplot(x="Survived",hue="Sex", data=df)
plt.title("sex vs Survived")
plt.show()

sns.histplot(x="Age",hue="Survived",data=df,bins=30,kde=True)
plt.title("Age vs Survived")
plt.show()

sns.countplot(x="Survived",hue="Pclass",data=df)
plt.title("Survived vs Pclass")
plt.show()

sns.boxplot(x="Survived",y="Fare",data=df)
plt.title("Survived vs Fare")
plt.show()

sns.countplot(x="Survived",hue="SibSp",data=df)
plt.title("Survived vs SibSp")
plt.show()

plt.hist(df["Age"],bins=30)
plt.title("Age Distribution")
plt.show()

sns.countplot(x="Sex",data=df)
plt.title("Sex Distribution ")
plt.show()
