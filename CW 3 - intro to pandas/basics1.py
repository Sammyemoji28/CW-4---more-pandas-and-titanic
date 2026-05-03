
# --- accessing and creating data in a table

import pandas as pd

# - creating a table / data frame

studentDetail = {
    "Name" : ["Bob","Sarah","Jimmy","Amy","Billy", "Timmy", "Belle"],
    "Age" : [10,13,9,15,16,13,14],
    "Grade" : [4,7,3,9,10,7,8]
}

df = pd.DataFrame(studentDetail) # - df is an object from the DataFrame class
print(df)

# - printing only the top 5 rows of a dataframe
print(df.head(5))

# - finding rows and columns
print(df.shape)

# - printing specific columns
print(df["Name"])
print(df[["Name","Age"]])

# - checking the data type
print(type(df["Age"]))

# - operations on columns
print(df["Age"].max())
print(df["Age"].shape)

# - dataframe details and summary
print(df.info())
print(df.describe())

# - printing datatype for every column
print(df.dtypes)

# ---- creating dataframe by reading csv file
# - loading csv file
titanicDF = pd.read_csv("titanic.csv")
print(titanicDF)

print(titanicDF.head())
print(titanicDF.info())
print(titanicDF.describe())

# - creating new DF from existing columns in an old one
newDF = titanicDF[["Survived","Name","Age"]]
print(newDF.head())

# - applying filters
ageAbove35 = newDF[newDF["Age"]>35]
print(ageAbove35.head())
print(ageAbove35.shape)

# - combining multiple conditions
classes2n3 = titanicDF[titanicDF["Pclass"].isin([2,3])]
print(classes2n3.head())
print(classes2n3.shape)

