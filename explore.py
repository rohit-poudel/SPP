import pandas as pd

df = pd.read_csv(r"data\raw\student\student-mat.csv",sep=";")
print("number of rows and columns in the dataset:") 
print(df.shape)
print("values in the columns")
print(df.columns)
print("first few rows of the dataset:")
print(df.head())
print("data types of the columns:")
print(df.dtypes)
print("missing value:",df.isnull().sum().sum())
print("Summary of the final grade (G3):")
print(df["G3"].describe()) #describe() give a quick statistical summarry of a G3 column
print("number of students who zeroed:")
print((df["G3"]==0).sum()) #count the number of students who failed