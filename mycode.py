import pandas as pd
import os

#create a sample dataframe with coloumn names

data = {'Name' : ['John', 'Alice', 'Bob', 'charlie'],
        'age' : [20,30,25,35],
        'city' : ['New York', 'Los Angeles', 'Chicago', 'Houston']
        }

df = pd.DataFrame(data)

# Adding new row to df for v2
# new_row_loc = {'Name' : 'David', 'age' : 28, 'city' : 'San Francisco'}
#df.loc[len(df.index)] = new_row_loc

# Adding new row to df for v3
# new_row_loc = {'Name' : 'Eve', 'age' : 22, 'city' : 'Seattle'}
#df.loc[len(df.index)] = new_row_loc


# ensure the data directory exists at the root level
data_dir = 'data'
os.makedirs(data_dir, exist_ok=True)

#define the file path for the csv file
file_path = os.path.join(data_dir, 'sample_data.csv')

#Save the dataframe to a csv file including the column names.
df.to_csv(file_path, index=False)

print(f"csv file saved to {file_path}")
