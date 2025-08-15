# Code to read provided csvs. Not necessary to use in your code.

rank_files = ['query1/rank.csv','query2/rank.csv','query3/rank.csv','query4/rank.csv','query5/rank.csv']
import pandas as pd

# Read all rank.csv
for i in range(5):
    file = pd.read_csv(rank_files[i],encoding_errors='ignore')

# Read df.csv
df = pd.read_csv('df.csv')
print(df)
