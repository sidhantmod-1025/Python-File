""" Create Student Record 
import pandas as pd

data = {
    'Name': ['Aman', 'Priya', 'Rahul', 'Neha'],
    'Age': [20, 21, 19, 20],
    'Marks': [85, 90, 75, 88],
    'City': ['Shimla', 'Delhi', 'Chandigarh', 'Manali'],
    'hindi': [85, 90, 75, 88]
}

df = pd.DataFrame(data)
 
print(df)
print("\n")
print("Show the Shape of table : ",df.shape)
print("\n")
print( "Show Only Column : ",df.columns)
print("\n")
print( "Show only Column : ",df.index)
print("\n")
print("Show all DataTypes in the table : ")
print(df.dtypes)
"""

#  If yes, head() is commonly used with Pandas DataFrame to display the first few rows of data.
"""
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit", "Karan"],
    "Age": [20, 21, 22, 19, 23],
    "Marks": [85, 90, 78, 88, 95]
}

df = pd.DataFrame(data)

print(df.tail(3))
"""

# Calculate the average marks of students.
"""
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Marks": [80, 90, 70, 100]
}

df = pd.DataFrame(data)

average = df["Marks"].mean()

print("Average Marks:", average)


#  Find the highest marks
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Marks": [80, 90, 70, 100]
}

df = pd.DataFrame(data)

print("Highest Marks:", df["Marks"].max())


# Find Lowest Marks
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Marks": [80, 90, 70, 100]
}

df = pd.DataFrame(data)

print("Lowest Marks:", df["Marks"].min())


# Filter Students Scoring Above 75
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Marks": [80, 60, 70, 95]
}

df = pd.DataFrame(data)

result = df[df["Marks"] > 75]

print(result)



# -------Add a Result column based on student marks.--------
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Marks": [80, 30, 70, 95]
}

df = pd.DataFrame(data)

df["Result"] = df["Marks"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)

print(df)



# -------: Sort students according to marks in descending order.------

import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Marks": [80, 60, 90, 75]
}

df = pd.DataFrame(data)

result = df.sort_values(
    by="Marks",
    ascending=False
)

print(result)




# ------Count Total Students----------
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Marks": [80, 60, 90, 75]
}

df = pd.DataFrame(data)





#---------Find Maximum and Minimum Using describe()------

import pandas as pd

data = {
    "Marks": [80, 60, 90, 75, 85]
}

df = pd.DataFrame(data)

print(df.describe())



# -----Find missing values in a DataFrame.--------
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", None, "Rohit"],
    "Marks": [80, None, 90, 75]
}

df = pd.DataFrame(data)

print(df.isnull())
print(df.isnull().sum())




#--------Remove Missing Values-----------
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", None, "Rohit"],
    "Marks": [80, None, 90, 75]
}

df = pd.DataFrame(data)

result = df.dropna()

print(result)




# -------Fill Missing Values----------
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", None, "Rohit"],
    "Marks": [80, None, 90, 75]
}

df = pd.DataFrame(data)

df["Name"] = df["Name"].fillna("Unknown")

df["Marks"] = df["Marks"].fillna(
    df["Marks"].mean()
)

print(df)




#------Calculate the average marks of each department.------
import pandas as pd

data = {
    "Name": ["Rahul", "Aman", "Sidhant", "Rohit"],
    "Department": ["CS", "IT", "CS", "IT"],
    "Marks": [80, 90, 70, 100]
}

df = pd.DataFrame(data)

result = df.groupby("Department")["Marks"].mean()

print(result)
"""

# -----------import matplotlib.pyplot as plt

import matplotlib.pyplot as plt

students = ["Rahul", "Aman", "Sidhant", "Rohit", "Karan"]
marks = [85, 90, 78, 95, 70]

plt.bar(students, marks)

plt.xlabel("Students")
plt.ylabel("Marks")
plt.title("Student Performance Analysis")

plt.show()