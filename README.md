# NotebookLM Workflow Coach

NotebookLM Workflow Coach is a Codex Skill for turning vague workplace, learning, research, or life scenarios into source-grounded NotebookLM and Google Workspace workflows.

It guides users through three rounds of clarification, generates a PRD, plans source ingestion, recommends NotebookLM Studio artifacts, coordinates Google Forms, Sheets, Docs, Drive, and Apps Script workflows, and closes with a learning note so users can repeat the method next time.

## What It Helps You Do

- Turn a fuzzy idea into a clear PRD.
- Build a NotebookLM-ready source inventory.
- Choose between reports, mind maps, audio overviews, slide decks, infographics, data tables, quizzes, and flashcards.
- Connect NotebookLM with Google Forms, Sheets, Docs, Drive, and Apps Script.
- Create presentations, reports, dashboards, SOPs, and automation plans.
- Learn the transferable method behind the workflow, not just get a one-time output.

## Install

1. Download or clone this repository.
2. Copy `skills/notebooklm-workflow-coach` into your Codex skills directory.
3. Restart Codex or start a new conversation.
4. Start with:

```text
使用 notebooklm-workflow-coach。我想用 NotebookLM 與 Google 雲端工具完成一個工作、研究、學習或生活任務，請先用三輪對話幫我釐清需求並產生 PRD。
```

## Repository Structure

```text
skills/notebooklm-workflow-coach/   # The installable Codex Skill
docs/NotebookLM_Workflow_Coach_使用者指南.md
docs/NotebookLM_Workflow_Coach_公開發布指南.md
docs/NotebookLM_Workflow_Coach_source_inventory_sample.*
```

## Source Inventory Helper

The Skill includes a small helper script for creating a NotebookLM-ready source inventory:

```bash
python skills/notebooklm-workflow-coach/scripts/build_source_inventory.py \
  "https://example.com/report" \
  "feedback.csv" \
  "team SOP document" \
  --sensitivity "public-or-sample" \
  --role "practice" \
  --markdown source_inventory.md \
  --json source_inventory.json
```

## Safety

- Do not paste passwords, API keys, private tokens, or confidential raw data into chat.
- Use anonymized or sample data for practice.
- Store Apps Script API keys in Script Properties, not directly in code.
- NotebookLM features and quotas may change; verify current limits in the app or official help when quota matters.

## License

No license has been declared yet.
