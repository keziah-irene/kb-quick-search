# Knowledge Base Quick Search (kb-quick-search)

A command-line script that searches a file of knowledge-base (KB) articles by keyword.

> **Note:** All data used in this project is synthetic. No real employee, customer, client or company data is used anywhere — in the article file, tests, examples or documentation.

## User story

> As an employee, I want to search KB articles by keyword so that I find answers quickly.

## Scope

- Load KB articles from a local JSON file (`data/kb_articles.json`).
- Prompt the user for a keyword and return every matching article (case-insensitive match on the title or content).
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
       "category": "IT Support",
       "content": "Open the self-service portal, choose Reset VPN, verify with OTP..."
     }
   ]
   ```

## How to run this project

From the project root:

```bash
python src/kb_search.py
```

Type a keyword when prompted and press **Enter**.

To search a different data file:

```bash
python src/kb_search.py --data path/to/other.json
```

The corrected version from the code review can be run the same way: `python src/review_fixed.py`.

### Sample output

```
Enter keyword: vpn
Found 2 article(s):
  [KB-001] How to reset your VPN password  (IT Support)
  [KB-007] VPN access for new joiners  (IT Support)
```

## Error handling

The script never shows a Python error trace. When a search cannot run, it prints one of these messages (`<path>` is the data file path):

| Situation | Message | What happens next |
|---|---|---|
| Empty or blank keyword | `Please enter a keyword to search.` | Asks for a keyword again |
| No matching articles | `No articles found for 'printer'.` | Exits |
| Data file missing | `Error: KB file not found at <path>.` | Exits (code 1) |
| Data file is not valid JSON | `Error: KB file at <path> is not valid JSON.` | Exits (code 1) |
| Data file is not a list of articles | `Error: KB file at <path> must contain a list of articles.` | Exits (code 1) |
| Data file can't be read | `Error: KB file at <path> could not be read.` | Exits (code 1) |
| Ctrl+C or end of input at the prompt | `Search cancelled.` | Exits (code 1) |
| Any other unexpected error | `Error: something went wrong (<details>).` | Exits (code 1) |

`src/review_fixed.py` also checks that every article has `id`, `title`, `category` and `content`, and shows a generic message without Python details for unexpected errors.

## Testing

Manual test cases and their results are recorded in [tests/manual_test_results.md](tests/manual_test_results.md). TC-01 to TC-07 cover a matching keyword, uppercase input, a content-only match, no matches, a blank keyword, a missing data file and an invalid JSON file. The code review and the test results for the corrected version are in [docs/code_review.md](docs/code_review.md).

## Data policy

- All data used in this project is synthetic.
- Do not add real KB articles, employee names, client details, credentials or any other real or sensitive data.
- New test data must be invented for this project.
