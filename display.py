from rich import print
from rich.panel import Panel
from rich.rule import Rule

def show_start():
    print(Panel("News Digest Agent", subtitle="Fetching RSS feeds..."))

def show_finish(filepath):
    print(Rule(f"Digest saved: {filepath}"))