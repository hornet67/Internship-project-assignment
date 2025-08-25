import pandas as pd
import matplotlib
matplotlib.use("Agg") 
import matplotlib.pyplot as plt


import seaborn as sns


data = pd.read_csv(r"F:\\data analysis\\Mental Health Dataset.csv")

data = data.drop_duplicates()
# the csv file has 290051 rows and 17 columns after removing duplicates

data["self_employed"] = data["self_employed"].fillna("No")
# the se;f_family column has 284858 non-null values out of 290051

data["Timestamp"] = pd.to_datetime(data["Timestamp"])
# converting the Timestamp column to datetime format

# print(data.head())
# print(data.shape)
# print(data.info())
# print(data.isnull().sum())
# print(data.duplicated().sum())
# print(data.nunique())
# print(data.dtypes)


# gender distribution plot accoring to the dataset
plt.figure(figsize=(6,4))
sns.countplot(data=data, x="Gender", color="skyblue") 
plt.title("Gender Distribution")
plt.savefig("gender_distribution.png")
plt.close()

# Treatment vs Family History plot accoring to the dataset
plt.figure(figsize=(8, 5))
sns.countplot(data=data, x="treatment", hue="family_history", palette="Set1")
plt.title("Treatment vs Family History")
plt.savefig("Treatment vs Family History.png")
plt.close()


# Mental_Health_History

# print(data["Mental_Health_History"].value_counts())

plt.figure(figsize=(6, 4))
sns.countplot(data=data, x="Mental_Health_History", color="lightgreen")
plt.title("Mental Health History Distribution")
plt.xlabel("Mental Health History")
plt.ylabel("Number of Respondents")
plt.savefig("Mental Health History Distribution.png")

plt.close()
