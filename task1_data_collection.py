import requests
import json
import time
from datetime import datetime
import os

# API URLs and headers

TOP_STORIES_URL = "https://hacker-news.firebaseio.com/v0/topstories.json"
ITEM_URL = "https://hacker-news.firebaseio.com/v0/item/{}.json"
headers = {"User-Agent": "TrendPulse/1.0"}


# Categories and their keywords
categories = {
    "technology": ["ai", "software", "tech", "code", "computer", "data", "cloud", "api", "gpu", "llm"],
    "worldnews": ["war", "government", "country", "president", "election", "climate", "attack", "global"],
    "sports": ["nfl", "nba", "fifa", "sport", "game", "team", "player", "league", "championship"],
    "science": ["research", "study", "space", "physics", "biology", "discovery", "nasa", "genome"],
    "entertainment": ["movie", "film", "music", "netflix", "game", "book", "show", "award", "streaming"]
}

# Function to assign category
def get_category(title):
    title = title.lower()
    for category, keywords in categories.items():
        for keyword in keywords:
            if keyword in title:
                return category
    return None

#fetching top ID's of top stories
try:
    response = requests.get(TOP_STORIES_URL, headers=headers)
    story_ids = response.json()[:500]
except Exception as e:
    print("Failed to fetch top stories:", e)
    story_ids = []

#for storageof collected stories
collected_stories = []
category_count = {key: 0 for key in categories}

#Fetch details for each story

for story_id in story_ids:
    try:
        url = ITEM_URL.format(story_id)
        res = requests.get(url, headers=headers, timeout=5)
        story = res.json()

    except Exception as e:
        print(f"Failed to fetch story {story_id}: {e}")
        continue

    # Skip invalid stories
    if not story or "title" not in story:
        continue

    # Assign category
    category = get_category(story["title"])
    if category is None:
        continue

    # Limit to 25 per category
    if category_count[category] >= 25:
        continue

    # Extract required fields
    data = {
        "post_id": story.get("id"),
        "title": story.get("title"),
        "category": category,
        "score": story.get("score", 0),
        "num_comments": story.get("descendants", 0),
        "author": story.get("by"),
        "collected_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    collected_stories.append(data)
    category_count[category] += 1

    # Stop when all categories reach 25
    if all(count >= 25 for count in category_count.values()):
        break

    # Sleep after every 25 collected stories (category batch)
    if sum(category_count.values()) % 25 == 0:
        time.sleep(2)

#create data directory if it doesn't exist

if not os.path.exists("data"):
    os.makedirs("data")

filename = f"data/trends_{datetime.now().strftime('%Y%m%d')}.json"
# Save collected stories to JSON file   

with open(filename, "w") as file:
    json.dump(collected_stories, file, indent=4)

print(f"Collected {len(collected_stories)} stories. Saved to {filename}")