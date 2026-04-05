import pandas as pd
import json
import os

#Step:1 Load the json file
file_path="C:\\Users\\user\\Desktop\\AI-ML Course\\MINI Project\\Project one\\data\\trends_20260405.json"

if not os.path.exists(file_path):
    print(f"File {file_path} does not exist.")

df=pd.read_json(file_path)
print(f"Loaded {len(df)} records from {file_path}")

#Step 2 : cleaning the data

# Remove duplicates
df=df.drop_duplicates(subset=["post_id"])

print(f"After removing duplicates: {len(df)}")

#Remove rows which have missing vales in post_id, title or score
df=df.dropna(subset=["post_id","title","score"])
print(f"After removing Null: {len(df)}")

#Score and num_comments are integeres
df["score"]=pd.to_numeric(df["score"], errors="coerce")
df["num_comments"]=pd.to_numeric(df["num_comments"], errors="coerce")

df=df.dropna(subset=["score","num_comments"])

df["score"]=df["score"].astype(int)
df["num_comments"]=df["num_comments"].astype(int) 

#remove stories where score is less than 5
df=df[df["score"]>=5]
print(f"After removing low score: {len(df)}")

#strip extra spaces from title
df["title"]=df["title"].str.strip()

#Number of rows remaining after cleaning
print(f"Number of records after cleaning: {len(df)}")

#step3: save cleaned data to csv file 
path="data/trends_clean.csv"
df.to_csv(path, index=False)
print(f"Saved {len(df)} records to {path}")
#Summary of stories per category
print("Stories per category:")
print(df["category"].value_counts())

