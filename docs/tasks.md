# Tasks: kb-quick-search

Task breakdown of the Requirement Pack (US-1, US-2, US-3). All data is synthetic.

| Task ID | Task description | Linked story / AC | How I will check it is done | Status |
|---|---|---|---|---|
| T-01 | Create a synthetic data file `data/kb_articles.json` with at least 8 articles (fields `id`, `title`, `category`, `content`) across at least 3 categories. | US-3 AC1, AC3 | Run `python -m json.tool data/kb_articles.json` with no error, then count at least 8 articles and at least 3 distinct categories. All text is made up. | Not started |
| T-02 | Write a function in `src/kb_search.py` that loads the articles from the JSON file. | US-3 AC1 | Call it from a quick run and confirm it returns every article in the file. | Not started |
| T-03 | Show a friendly message and exit cleanly when the data file is missing. | US-3 AC2; US-2 AC3 | Temporarily rename the data file, run the script, and see the message with no traceback. | Not started |
| T-04 | Show a friendly message and exit cleanly when the data file is not valid JSON. | US-2 AC3 | Use a copy with broken JSON, run the script, and see the message with no traceback. | Not started |
| T-05 | Prompt for a keyword and, if the input is empty or blank, ask the user to enter a keyword instead of searching. | US-2 AC2 | Press Enter on an empty prompt and on spaces only, and see the "enter a keyword" message with no search run. | Not started |
| T-06 | Implement a case-insensitive search that matches the keyword in the title or content. | US-1 AC1, AC2 | Searching `vpn`, `VPN` and `Vpn` gives identical results. A word that appears only in an article's content still finds that article. | Not started |
| T-07 | Display each result as `[ID] Title  (Category)`. | US-1 AC3 | The output for `vpn` matches the README sample format. | Not started |
| T-08 | Show the total number of matches as `Found N article(s):` above the results. | US-1 AC4 | N equals the number of result lines for several keywords. | Not started |
| T-09 | Show `No articles found for '<keyword>'.` when nothing matches. | US-2 AC1 | Search a keyword that isn't in the data and see the exact message. | Not started |
| T-10 | Wrap the main flow in top-level error handling so no Python traceback ever reaches the user (including Ctrl+C and end of input). | US-2 AC3 | Press Ctrl+C at the prompt and see a clean exit message with no traceback. | Not started |
| T-11 | Add a header comment, function docstrings and inline comments to the script. | CLAUDE.md convention | Read the code. Every file and function has a comment. | Not started |
| T-12 | Write and run manual test cases for every AC, and record the results in `tests/manual_test_results.md`. | US-1, US-2, US-3 (all ACs) | Every AC has at least 1 test case with expected result, actual result and pass/fail. | Not started |
| T-13 | Scan the repository for secrets, keys and real names. | US-3 AC3 | Search the repo for terms such as `password=`, `key`, `token`, `secret` and email patterns. The search finds only synthetic or explanatory text. | Not started |
| T-14 | Review the code, record findings in `docs/code_review.md`, and save the fixed version as `src/review_fixed.py`. | US-1, US-2, US-3 | Every finding has a fix or a recorded reason for not fixing it, and the T-12 tests still pass on the fixed version. | Not started |
| T-15 | Update `README.md` and `CLAUDE.md` to match the final behaviour (`content` field, title-or-content matching). | US-1 AC2 | The README sample output and the error table match what the script actually prints. | Not started |
