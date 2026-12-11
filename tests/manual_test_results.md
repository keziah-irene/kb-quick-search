# Manual Test Results: kb-quick-search

All test data is synthetic (`data/kb_articles.json`).

**How to run:** from the project root, run `python src/kb_search.py`, then enter the input below.
For TC-06 and TC-07, restore `data/kb_articles.json` once the test is done.

| Test | Input / action | Expected result | Actual result | Pass / Fail |
|---|---|---|---|---|
| TC-01 | `vpn` | Matching articles with ID, title, category and count | Found 2 articles; achieved as expected | Pass |
| TC-02 | `VPN` (uppercase) | Same result as TC-01 | Found 2 articles; achieved as expected | Pass |
| TC-03 | A word that appears only in an article's content (e.g. `receipts`, expected KB-008) | That article is listed | achieved as expected | Pass |
| TC-04 | `xyz123` | `No articles found for 'xyz123'.` | achieved as expected | Pass |
| TC-05 | Press Enter with no keyword / only spaces | Asked to enter a keyword; no search runs | achieved as expected | Pass |
| TC-06 | Rename the data file, then run | Friendly message, clean exit, no error trace | achieved as expected | Pass |
| TC-07 | Invalid json format file | Friendly message, clean exit, no error trace | achieved as expected | Pass |
