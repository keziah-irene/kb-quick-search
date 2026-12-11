# kb_search.py
# Knowledge Base Quick Search: search KB articles by keyword from the command line.
# All data used by this script is synthetic.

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

def main():
    """Entry point: load the articles. Search is added in T-05 to T-10."""
    args = parse_args()
    articles = load_articles(args.data)
    print(f"Loaded {len(articles)} article(s).")

if __name__ == "__main__":
    main()
