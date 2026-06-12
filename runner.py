from fetcher import fetch_feeds
from dedup import dedup_articles
from formatter import format_digest
 
def run_digest():
    print("=== News Digest Agent Started ===")
    print("")
 
    # Step 1 - Fetch articles
    print("Step 1: Fetching articles...")
    articles = fetch_feeds()
    print("")
 
    # Step 2 - Remove duplicates
    print("Step 2: Removing duplicates...")
    articles = dedup_articles(articles)
    print("")
 
    # Step 3 - Save digest
    print("Step 3: Saving digest...")
    filepath = format_digest(articles)
    print("")
 
    print("=== Digest Complete! ===")
    print(f"Open this file to read news: {filepath}")
 
# Run now
run_digest()