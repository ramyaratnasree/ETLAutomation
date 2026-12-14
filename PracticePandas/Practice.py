import pandas as pd

'''
#series with custom index
cars = ['Tata', 'Maruti', 'Hyundai', 'Mahindra', 'Kia']
mycars = pd.Series(cars, index=['a', 'b', 'c', 'd', 'e'])
print(mycars['b'])


#series from dictionary
cars = {"car1": "Tata", "car2": "Maruti", "car3": "Hyundai", "car4": "Mahindra", "car5": "Kia"}
mycars = pd.Series(cars, index = ["car1", "car3"])
print(mycars)


#dataframe from dictionary
import pandas as pd
cars = {
    "brand": ["Tata", "Maruti", "Hyundai", "Mahindra", "Kia"],
    "model": ["Nexon", "Swift", "Creta", "Thar", "Seltos"],
    "color": ["Red", "Blue", "White", "Black", "Silver"]
}
mycars = pd.DataFrame(cars,index = ['car1', 'car2', 'car3', 'car4', 'car5'])
print(mycars.loc[['car1','car2']]) #loc is used to access a group of rows and columns by labels or a boolean array

import pandas as pd
pd.options.display.max_rows = 301
pd.options.display.max_columns = 20
df = pd.read_csv("AI_Usage_Impact.csv")
print(df) #to_string() is used to print the entire dataframe without truncation

import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv('OpenJSON.json')

df.plot(kind = 'scatter', x = 'Duration', y = 'Calories')

plt.show()
'''

import pandas as pd

data = {
    "employee_id": [101, 102, 103, 104, 105, 106],
    "employee_name": ["Arun", "Priya", "Ravi", "Sneha", "Kiran", "Divya"],
    "department": ["IT", "HR", "IT", "Finance", None, "IT"],
    "salary": [50000, 45000, 60000, None, 40000, 70000],
    "status": ["Active", "Active", "Inactive", "Active", "Active", "Active"]
}
df = pd.DataFrame(data)
print(df.isnull().sum()) #print
#Display the number of rows and columns.
print(f"Number of rows and columns:{df.shape}")
#Display all column data types.
print(df.dtypes)
#Count missing values in every column.
print(df.isnull().sum())
#Calculate the missing-value percentage for every column.
print(df.isnull().sum()/len(df)*100)
#Display unique department values.
print(df["department"].unique())
# Display the statistical summary of numeric columns.
print(df.describe())
#Display the number of unique departments, excluding missing values.
print(df["department"].nunique())