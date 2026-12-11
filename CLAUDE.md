# CLAUDE.md

## Project goal
kb-quick-search is a command-line Python script that lets an employee search a file of knowledge-base (KB) articles by keyword. It shows matching articles as `[ID] Title  (Category)` and gives clear error messages when a search cannot run (blank keyword, no matches, missing or invalid data file).

## Folder layout
- `data/kb_articles.json`: synthetic KB articles (`id`, `title`, `category`, `content`). Search matches the title or content, case-insensitive.
- `src/kb_search.py`: the main search script.
- `src/review_fixed.py`: the version of the script with code review fixes applied.
- `tests/manual_test_results.md`: manual test cases and their results.
- `docs/tasks.md`: task breakdown.
- `docs/code_review.md`: code review findings.
- `docs/ai_usage_review_log.md`: log of every AI interaction and how it was reviewed.
- `README.md`: set-up, run instructions and sample output.
- `requirements.txt`: dependencies (standard library only for now).

## Coding conventions
- Always add comment lines. Each file starts with a header comment saying what it is for. Each function gets a docstring, and any logic that isn't obvious gets an inline comment.
- Keep to the Python standard library unless an added dependency is agreed first.
- Handle errors with clear user-facing messages, not stack traces.

## Strict rules
1. **No secrets or real data.** Never add credentials, tokens, API keys, real KB articles, employee names, client details or any other real data. All data, tests and examples must be synthetic.
2. **Explain every change before applying it.** Before creating, editing or deleting any file, state what will change, in which file, and why. Then apply it.
