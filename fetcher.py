import feedparser
import yaml
from datetime import datetime, timezone, timedelta
 
def load_feeds(yaml_path="feeds.yaml"):
    with open(yaml_path) as f:
        return yaml.safe_load(f)["feeds"]
 
def fetch_feeds(yaml_path="feeds.yaml"):
    feeds = load_feeds(yaml_path)
    articles = []
 
    for category, urls in feeds.items():
        for url in urls:
            try:
                print(f"Fetching: {url}")
                parsed = feedparser.parse(url)
 
                if parsed.bozo:
                    print(f"Warning: Skipping {url}")
                    continue
 
                for entry in parsed.entries:
                    articles.append({
                        "title": entry.get("title", "No Title"),
                        "link": entry.get("link", ""),
                        "summary": entry.get("summary", "")[:300],
                        "category": category,
                        "source": parsed.feed.get("title", url)
                    })
 
            except Exception as e:
                print(f"Error: {url} - {e}")
                continue
 
    print(f"Total {len(articles)} articles fetched!")
    return articles
 