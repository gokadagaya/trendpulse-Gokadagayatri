import pandas as pd 
import matplotlib.pyplot as plt
import os

#load trends_analysis.csv

df=pd.read_csv("data/trends_analysis.csv")

os.makedirs("output",exist_ok=True)

#function to shorten long titles

def shorten_title(title, max_len=50):
    if len(title) > max_len:
        return title[:max_len] + "..."
    return title

#chart 1: Top 10 stories  by score

top_stories=df.sort_values(by="score",ascending=False).head(10)
top_stories["short_title"] = top_stories["title"].apply(shorten_title)
plt.figure(figsize=(10,6))
plt.barh(top_stories["title"],top_stories["score"])
plt.xlabel("Score")
plt.ylabel("Story Title",)
plt.title("Top 10 Stories by Score")   
plt.gca().invert_yaxis()
plt.tight_layout()
plt.savefig("output/chart1_top_stories.png")
plt.show()

#chart2: stories per category
category_counts=df["category"].value_counts()
plt.figure(figsize=(8,5))
plt.bar(category_counts.index,category_counts.values)
plt.xlabel("Category")
plt.ylabel("Number of Stories")
plt.title("Number of Stories per Category")
plt.tight_layout()
plt.savefig("output/chart2_category.png")
plt.show()

#chart3:Score vs Comments
plt.figure(figsize=(8,5))
poular=df[df["is_popular"]==True]
unpopular=df[df["is_popular"]==False]
plt.scatter(poular["score"],poular["num_comments"],label="popular",color="blue",alpha=0.6)
plt.scatter(unpopular["score"],unpopular["num_comments"],label="unpopular",color="red",alpha=0.6)
plt.xlabel("Score")
plt.ylabel("Number of Comments")
plt.title("Score vs Comments")
plt.legend()
plt.tight_layout()
plt.savefig("output/chart3_scatter.png")
plt.show()

#dashboard

fig, axes = plt.subplots(1, 3, figsize=(18, 5))

# Chart 1 inside dashboard
axes[0].barh(top_stories["short_title"], top_stories["score"])
axes[0].set_title("Top Stories")
axes[0].invert_yaxis()

# Chart 2 inside dashboard
axes[1].bar(category_counts.index, category_counts.values)
axes[1].set_title("Categories")
axes[1].tick_params(axis='x', rotation=45)

# Chart 3 inside dashboard
axes[2].scatter(poular["score"], poular["num_comments"], label="Popular")
axes[2].scatter(unpopular["score"], unpopular["num_comments"], label="Not Popular")
axes[2].set_title("Score vs Comments")
axes[2].legend()

# Overall title
fig.suptitle("TrendPulse Dashboard")

plt.tight_layout()
plt.savefig("output/dashboard.png")
plt.show()


