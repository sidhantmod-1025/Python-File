import pandas as pd

data = {
    "Name": ["Sidhant", "Rahul", "Aman", "Rohit"],
    "Age": [21, 20, 22, 19],
    "Marks": [89, 75, 92, 65]
}

df = pd.DataFrame(data)

print(df)