# kb_search.py
# Knowledge Base Quick Search: search KB articles by keyword from the command line.
# All data used by this script is synthetic.
#
# Usage:
#   python src/kb_search.py                    # search data/kb_articles.json
#   python src/kb_search.py --data other.json  # search a different file

import argparse
import json
import sys
from pathlib import Path

# Default data file, resolved relative to this script so it runs from any folder.
DEFAULT_DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "kb_articles.json"

def load_articles(path):
    """Load and return the list of KB articles from a JSON file.
    Exits with a friendly message (no traceback) if the file is missing,
    unreadable or not valid JSON.
    """
    try:
        with open(path, encoding="utf-8") as f:
            articles = json.load(f)
    except FileNotFoundError:
        # T-03: data file is missing.
        sys.exit(f"Error: KB file not found at {path}.")
    except json.JSONDecodeError:
        # T-04: data file exists but is not valid JSON.
        sys.exit(f"Error: KB file at {path} is not valid JSON.")
    except OSError:
        # Any other read problem (e.g. no permission, path is a folder).
        sys.exit(f"Error: KB file at {path} could not be read.")

    # The file must hold a list of articles, not a single object or value.
    if not isinstance(articles, list):
        sys.exit(f"Error: KB file at {path} must contain a list of articles.")

    return articles

def parse_args():
    """Read command-line options (currently only the data file path)."""
    parser = argparse.ArgumentParser(description="Search KB articles by keyword.")
    parser.add_argument(
        "--data",
        default=DEFAULT_DATA_FILE,
        help="path to the KB articles JSON file (default: data/kb_articles.json)",
    )
    return parser.parse_args()

def get_keyword():
    """Prompt until the user enters a non-blank keyword, then return it (T-05)."""
    while True:
        keyword = input("Enter keyword: ").strip()
        if keyword:
            return keyword
        # Empty or spaces-only input is not searched; ask again.
        print("Please enter a keyword to search.")

def search_articles(articles, keyword):
    """Return articles whose title or content contains the keyword (T-06).

    Matching is case-insensitive: 'vpn', 'VPN' and 'Vpn' give the same result.
    """
    keyword = keyword.lower()
    matches = []
    for article in articles:
        # .get() avoids a crash if an article is missing a field.
        title = article.get("title", "").lower()
        content = article.get("content", "").lower()
        if keyword in title or keyword in content:
            matches.append(article)
    return matches

def print_results(matches, keyword):
    """Print the match count and each result, or a no-match message (T-07 to T-09)."""
    if not matches:
        # T-09: nothing matched the keyword.
        print(f"No articles found for '{keyword}'.")
        return
    # T-08: total number of matches.
    print(f"Found {len(matches)} article(s):")
    # T-07: one line per article as "[ID] Title  (Category)".
    for article in matches:
        print(f"  [{article.get('id')}] {article.get('title')}  ({article.get('category')})")

def main():
    """Entry point: load articles, ask for a keyword and search."""
    args = parse_args()
    articles = load_articles(args.data)
    keyword = get_keyword()
    matches = search_articles(articles, keyword)
    print_results(matches, keyword)

if __name__ == "__main__":
    # T-10: never show a Python traceback to the user.
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        # User pressed Ctrl+C or ended input (Ctrl+Z / Ctrl+D).
        print("\nSearch cancelled.")
        sys.exit(1)
    except Exception as error:
        # Safety net for anything unexpected (e.g. malformed article data).
        sys.exit(f"Error: something went wrong ({error}).")
