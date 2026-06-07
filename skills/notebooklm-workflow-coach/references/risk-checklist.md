# Risk Checklist

Use this file before uploading sources, writing automation, or presenting conclusions.

## Privacy and Permission

- Do not upload personal data, training records, customer data, medical data, salary data, or confidential business files unless the user confirms permission and understands the platform.
- Prefer anonymized or fake data for practice.
- Use Drive permissions deliberately. Avoid "anyone with link" for sensitive files.
- For GAS API keys, use Script Properties and remove plaintext keys from code.

## NotebookLM Limits

NotebookLM limits and features change. When limits matter, verify the current official help page or the user's NotebookLM UI.

As of the official NotebookLM help page checked on 2026-06-07, NotebookLM Standard lists 100 notebooks per user, 50 sources per notebook, 50 chats per day, 3 Audio Overviews per day, 3 Video Overviews per day, 10 reports per day, 10 flashcards per day, 10 quizzes per day, 10 mind maps per day, and limited Data Tables, Infographics, and Slide Decks. Treat this as subject to change.

## Source Quality

- Check whether sources are outdated, promotional, incomplete, duplicated, or inconsistent.
- Ask NotebookLM to identify disagreements and missing evidence.
- Avoid pretending a spreadsheet is statistically meaningful when sample size is too small.
- Separate observed facts from interpretation.

## Automation Risk

- Always test GAS on fake data first.
- Add error logging and notify the owner when automation fails.
- Avoid sending automated emails to real recipients during testing.
- Be careful with triggers that run repeatedly and consume quotas.

## Presentation Risk

- Do not overclaim because the slides look polished.
- Make the decision and evidence visible.
- Include "limits of this analysis" when presenting to managers or clients.
- Use generated images as explanatory support, not as proof.

## Strategy Blind Spots

Ask these before finalizing:

- Who will maintain this workflow after the first demo?
- What happens when source data changes?
- What decision does this output enable?
- Is the workflow solving the real pain or only making a prettier report?
- What part must remain human judgment?
