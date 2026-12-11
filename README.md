# Knowledge Base Quick Search (kb-quick-search)

A command-line script that searches a file of knowledge-base (KB) articles by keyword.

> **Note:** All data used in this project is synthetic. No real employee, customer, client or company data is used anywhere — in the article file, tests, examples or documentation.

## User story

> As an employee, I want to search KB articles by keyword so that I find answers quickly.

## Scope

- Load KB articles from a local JSON file (`data/kb_articles.json`).
- Prompt the user for a keyword and return every matching article (case-insensitive match on the title).
- Show each result's article ID, title and category.
- Show clear error messages when a search cannot run or returns nothing.
- Use synthetic data only.

**Out of scope:** web or GUI interface, databases, external APIs, real KB content.

## Project structure

```
kb-quick-search/
├── data/
│   └── kb_articles.json        # Synthetic KB articles
├── docs/
│   ├── tasks.md                # Task breakdown
│   ├── code_review.md          # Code review notes
│   └── ai_usage_review_log.md  # Log of AI-assisted work and its review
├── src/
│   ├── kb_search.py            # Main search script
│   └── review_fixed.py         # Version with code review fixes applied
├── tests/
│   └── manual_test_results.md  # Manual test cases and results
├── requirements.txt
└── README.md
```

## How to set up

1. **Install Python 3.8 or later.** Check your version:
   ```bash
   python --version
   ```
2. **Clone the repository** and move into the project folder:
   ```bash
   git clone <repository-url>
   cd kb-quick-search
   ```
3. **(Optional) Create and activate a virtual environment:**
   ```bash
   python -m venv .venv
   # Windows
   .venv\Scripts\activate
   # macOS / Linux
   source .venv/bin/activate
   ```
4. **Install dependencies.** The script uses only the Python standard library, so this step installs nothing unless packages are later added to `requirements.txt`:
   ```bash
   pip install -r requirements.txt
   ```
5. **Check the data file** exists at `data/kb_articles.json`. Each article has this shape (synthetic example):
   ```json
   [
     {
       "id": "KB-001",
       "title": "How to reset your VPN password",
       "category": "IT Support"
     }
   ]
   ```

## How to run this project

From the project root:

```bash
python src/kb_search.py
```

Type a keyword when prompted and press **Enter**.

### Sample output

```
Enter keyword: vpn
Found 2 article(s):
  [KB-001] How to reset your VPN password  (IT Support)
  [KB-007] VPN access for new joiners  (IT Support)
```

## Error handling

The script exits cleanly with a clear message instead of a stack trace when a search cannot run:

| Situation | Example message |
|---|---|
| Empty or blank keyword | `Error: Please enter a keyword to search.` |
| No matching articles | `No articles found for 'printer'.` |
| Data file missing | `Error: KB file not found at data/kb_articles.json.` |
| Data file is not valid JSON | `Error: KB file is not valid JSON.` |
| Article missing a required field | `Error: Article entry is missing 'id', 'title' or 'category'.` |

## Testing

Manual test cases and their results are recorded in [tests/manual_test_results.md](tests/manual_test_results.md). They cover a matching keyword, mixed-case input, no matches, a blank keyword, and a missing or malformed data file.

## Data policy

- All data used in this project is synthetic.
- Do not add real KB articles, employee names, client details, credentials or any other real or sensitive data.
- New test data must be invented for this project.
