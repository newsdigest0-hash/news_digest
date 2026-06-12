from datetime import datetime
import os
 
def format_digest(articles):
    today = datetime.now().strftime("%d %B %Y")
    time_now = datetime.now().strftime("%H:%M")
    total = len(articles)
 
    # Start writing digest
    lines = []
    lines.append(f"# Daily News Digest - {today}")
    lines.append(f"_Generated at {time_now} | {total} articles_")
    lines.append("")
    lines.append("---")
 
    # Group articles by category
    categories = {}
    for article in articles:
        cat = article["category"]
        if cat not in categories:
            categories[cat] = []
        categories[cat].append(article)
 
    # Write each category
    for category, items in categories.items():
        lines.append(f"## {category} ({len(items)} articles)")
        lines.append("")
 
        for item in items:
            lines.append(f"**[{item['title']}]({item['link']})**")
            lines.append(f"*{item['source']}*")
            lines.append(f"{item['summary']}")
            lines.append("")
 
        lines.append("---")
 
    # Save to digests folder
    os.makedirs("digests", exist_ok=True)
    filename = datetime.now().strftime("digest_%Y-%m-%d.md")
    filepath = os.path.join("digests", filename)
 
    with open(filepath, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))
 
    print(f"Digest saved: {filepath}")
    return filepath
 