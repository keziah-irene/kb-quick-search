# Code Review: kb-quick-search

Fixed version: `src/review_fixed.py`
All data used in this project is synthetic.

## Defects

| S.No | Line(s) | Defect found | Why it is a problem (story/AC or policy) | How I found it (Read / Run / Test) | Fix applied |
|---|---|---|---|---|---|
| 1 | Removed by the user | An API key was hard-coded in the source. | Policy: CLAUDE.md strict rule #1 (no secrets); US-3 AC3 (no secrets or keys in the repository). | Read (found and removed by the user) | The key was removed and the fixed version has no secrets. If the key was ever real, revoke or rotate it. |

| 2 | 3 | File is opened without `with` and never closed; no encoding is given. | Resource leak; the default encoding varies by platform and can fail on non-ASCII text. | Read | `with open(path, encoding="utf-8")` |
| 3 | 3, 13 | A missing data file raises `FileNotFoundError` with a traceback. | US-3 AC2 (friendly message, clean exit); US-2 AC3 (no traceback). Fails TC-06. | Run (from another folder: `FileNotFoundError` traceback) | Caught; prints `Error: KB file not found at ...` and exits with code 1. |

| 4 | 4 | Invalid JSON raises `JSONDecodeError` with a traceback. | US-2 AC3. Fails TC-07. | Read | Caught; prints `Error: KB file ... is not valid JSON.` |

| 5 | 4–5 | The data isn't validated: a non-list file, or an article missing a field, causes a `KeyError` or `TypeError` later. | US-2 AC3 (no traceback). | Read | Checks the file is a list and that every article has `id`, `title`, `category` and `content`; friendly message otherwise. |

| 6 | 9 | Search is case-sensitive: `vpn` doesn't match "VPN". | US-1 AC1. Fails TC-01 (lower-case `vpn` finds nothing). | Run (`vpn` gives no match, then the IndexError in #9) | Keyword, title and content are all lower-cased before comparing. |

| 7 | 9 | Only the title is searched, not the content. | US-1 AC2. Fails TC-03. | Run (`receipts` gives no match, then an IndexError) | Matches the title or the content. |

| 8 | 10 | Only the title is stored, so ID and category are lost. | US-1 AC3 (show ID, title, category). | Read | The whole article is appended. |

| 9 | 11 | `return results[0]` returns only the first match, and crashes with `IndexError` when nothing matches. | US-1 AC4 (all matches counted); US-2 AC1 (no-match message); US-2 AC3. Fails TC-04. | Run (`xyz123`: `IndexError: list index out of range`) | Returns the full `results` list. |

| 10 | 11, 15–18 | `found` is a string (one title), so `len(found)` counts characters and the loop prints one character per line. | US-1 AC3 and AC4: wrong count and wrong output. | Read | Fixed by #9: `found` is now a list of articles. |

| 11 | 13 | The relative path `"data/kb_articles.json"` only works when run from the project root. | US-3 AC2: run from any other folder, it fails with a traceback. | Run (from another folder: `FileNotFoundError`) | The path is built from the script location (`Path(__file__)`). |

| 12 | 14 | Input isn't trimmed or checked: blank input is searched, and `""` matches every article. | US-2 AC2 (blank input not searched). Fails TC-05. | Run (empty input gives a match and then the TypeError in #13) | `get_keyword()` trims the input and asks again until it isn't blank. |

| 13 | 16 | `"Found " + len(found)` adds a str to an int, causing a `TypeError` crash. | US-1 AC4; US-2 AC3. Fails TC-02 (`VPN`). | Run (`VPN`: `TypeError: can only concatenate str (not "int") to str`) | `f"Found {len(found)} article(s):"` |

| 14 | 16 | The header has no trailing colon and doesn't match the agreed format. | US-1 AC4; README sample output. | Read | `Found N article(s):` |

| 15 | 17–18 | Results are printed as `- title`, not `[ID] Title  (Category)`. | US-1 AC3. | Read | `  [ID] Title  (Category)` per article. |

| 16 | 15–18 | There is no no-match message. | US-2 AC1 (`No articles found for '<keyword>'.`). Fails TC-04. | Read | `print_results()` prints the exact no-match message. |

| 17 | 14, 19 | No handling for Ctrl+C or end of input: a traceback is shown. | US-2 AC3. | Read | Top-level `except (KeyboardInterrupt, EOFError)` prints `Search cancelled.` |

| 18 | 19 | `main()` runs at module level without an `if __name__ == "__main__":` guard, so it runs on import. | Maintainability; prevents reuse and testing. | Read | Added the `__main__` guard. |

| 19 | 1–19 | No header comment, docstrings or inline comments. | Policy: CLAUDE.md "always add comment lines". | Read | Header, a docstring per function, and inline comments. |

| 20 | 1–19 | No safety net for unexpected errors. | US-2 AC3 (never show a Python error trace). | Read | Top-level `except Exception` prints a generic friendly message, with no Python internals. |

## Test results for `src/review_fixed.py`

Run on 2026-12-11 with piped input against the synthetic data file.

| Test | Input / action | Result | Pass / Fail |
|---|---|---|---|
| TC-01 | `vpn` | `Found 2 article(s):` KB-001, KB-007 with ID, title, category | Pass |
| TC-02 | `VPN` | Same as TC-01 | Pass |
| TC-03 | `receipts` (content only) | `Found 1 article(s):` KB-008 | Pass |
| TC-04 | `xyz123` | `No articles found for 'xyz123'.` | Pass |
| TC-05 | Blank, then spaces, then `vpn` | Asked twice to enter a keyword, then the search ran | Pass |
| TC-06 | Data file renamed | `Error: KB file not found at ...`, exit code 1, no traceback | Pass |
| TC-07 | Invalid JSON data file | `Error: KB file ... is not valid JSON.`, exit code 1, no traceback | Pass |
| Extra | Article missing a field | `Error: An article is missing 'id', 'title', 'category' or 'content'.` | Pass |
| Extra | End of input at prompt | `Search cancelled.`, no traceback | Pass |

The data file was restored after TC-06 and TC-07 (git shows no change; 10 articles).
