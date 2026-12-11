# review_fixed.py
# Corrected version of the reviewed KB search code (see docs/code_review.md).
# Searches synthetic KB articles by keyword. All data used is synthetic.
#
# Usage:
#   python src/review_fixed.py

import json
import sys
from pathlib import Path

# Data file path built from this script's location, so it works from any folder.
DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "kb_articles.json"

# Every article must have these fields.
REQUIRED_FIELDS = ("id", "title", "category", "content")


def load_articles(path):
    """Load the list of articles from a JSON file.

    Exits with a friendly message (no traceback) if the file is missing,
    unreadable, not valid JSON, or has articles with missing fields.
    """
    try:
        # 'with' closes the file automatically; utf-8 avoids platform encoding issues.
        with open(path, encoding="utf-8") as f:
            articles = json.load(f)
    except FileNotFoundError:
        sys.exit(f"Error: KB file not found at {path}.")
    except json.JSONDecodeError:
        sys.exit(f"Error: KB file at {path} is not valid JSON.")
    except OSError:
        sys.exit(f"Error: KB file at {path} could not be read.")

    # The file must be a list of article objects, each with all required fields.
    if not isinstance(articles, list):
        sys.exit(f"Error: KB file at {path} must contain a list of articles.")
    for article in articles:
        if not isinstance(article, dict) or not all(field in article for field in REQUIRED_FIELDS):
            sys.exit("Error: An article is missing 'id', 'title', 'category' or 'content'.")
    return articles


def get_keyword():
    """Ask until the user enters a non-blank keyword, then return it."""
    while True:
        keyword = input("Enter keyword: ").strip()
        if keyword:
            return keyword
        # Blank input is never searched.
        print("Please enter a keyword to search.")


def search(articles, keyword):
    """Return ALL articles whose title or content contains the keyword (case-insensitive)."""
    keyword = keyword.lower()
    results = []
    for article in articles:
        if keyword in article["title"].lower() or keyword in article["content"].lower():
            # Keep the whole article so ID, title and category can be shown.
            results.append(article)
    return results


def print_results(found, keyword):
    """Print the match count and one line per article, or a no-match message."""
    if not found:
        print(f"No articles found for '{keyword}'.")
        return
    print(f"Found {len(found)} article(s):")
    for article in found:
        print(f"  [{article['id']}] {article['title']}  ({article['category']})")


def main():
    """Load articles, ask for a keyword, search and print the results."""
    articles = load_articles(DATA_FILE)
    keyword = get_keyword()
    found = search(articles, keyword)
    print_results(found, keyword)


# Run only when executed directly, not when imported.
if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # Ctrl+C or end of input: exit cleanly, no traceback.
        print("\nSearch cancelled.")
        sys.exit(1)
    except Exception:
        # Safety net: never show Python internals to the user.
        sys.exit("Error: Something went wrong. Please check the KB data file and try again.")
