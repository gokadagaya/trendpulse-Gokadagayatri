import pandas as pd
import json
import os 

#step1: load the csv file
file_path="data/trends_clean.csv"

df=pd.read_csv(file_path)
print(f"Loaded {len(df)} records from {file_path}")
#First 5 rows
print("First 5 rows:",df.head(5))
#Shapa of data frame
print("Shape :",df.shape)

#average of score and num_columns

avg_score=df["score"].mean()
avg_comments=df["num_comments"].mean()

print(f"Average score: {avg_score:.2f}")
print(f"Average number of comments: {avg_comments:.2f}")  

#Step:2-->Basic Analysis with numpy

print("--- -Numpy Starts ------")
print("Mean Score    :",df["score"].mean())
print("Median Score  :",df["score"].median())
print("Std Deviation :",df["score"].std())
print("Max Score     :",df["score"].max())
print("Min Score     :",df["score"].min())

#categories with most stories

count=df["category"].value_counts()
top_category=count.idxmax()
top_count=count.max()

print(f"Most stories in categorys: {top_category} ({top_count} stories)")

top_commented = df.loc[df["num_comments"].idxmax()]
title = top_commented["title"]
comments = top_commented["num_comments"]
print(f'Most commented story: "{title}" — {comments:,} comments')

#step 3: Add new columns

df["engagement"]=df["num_comments"]/(df["score"]+1)

avg_score = df["score"].mean()

df["is_popular"] = df["score"] > avg_score

#Saving data frame to new csv file

path="data/trends_analysis.csv"
df.to_csv(path,index=False)
print(f"Saved analysis data with {len(df)} rows to  {path}")