import difflib
import re
 
def clean_title(title):
    # Make lowercase and remove punctuation
    title = title.lower()
    title = re.sub(r'[^\w\s]', '', title)
    return title.strip()
 
def is_duplicate(title1, title2):
    t1 = clean_title(title1)
    t2 = clean_title(title2)
 
    # If titles are exactly same - duplicate
    if t1 == t2:
        return True
 
    # If titles are 80% similar - duplicate
    ratio = difflib.SequenceMatcher(None, t1, t2).ratio()
    return ratio > 0.8
 
def dedup_articles(articles):
    unique = []
 
    for article in articles:
        duplicate_found = False
 
        for seen in unique:
            if is_duplicate(article["title"], seen["title"]):
                duplicate_found = True
                # Keep article with longer summary
                if len(article["summary"]) > len(seen["summary"]):
                    unique.remove(seen)
                    unique.append(article)
                break
 
        if not duplicate_found:
            unique.append(article)
 
    removed = len(articles) - len(unique)
    print(f"Removed {removed} duplicates!")
    print(f"Unique articles: {len(unique)}")
    return unique