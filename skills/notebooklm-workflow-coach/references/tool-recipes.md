# Tool Recipes

Use this file to choose a workflow after the PRD is drafted.

## Recipe A: Survey to Insight Pack

Best for: training feedback, customer satisfaction, employee needs, event registration, inspection forms, community surveys.

Workflow:

1. Google Forms collects structured responses.
2. Google Sheets receives and cleans responses.
3. Codex helps design columns, categories, formulas, charts, and pivot summaries.
4. NotebookLM ingests the survey export, rubric, background notes, and related documents.
5. NotebookLM generates a briefing report, data table, slide deck, and Audio Overview.
6. Codex creates the final action memo and teaching note.

Recommended outputs:

- Google Form question plan.
- Sheets analysis table and charts.
- NotebookLM report or briefing.
- Executive summary.
- Slide deck or open-slide presentation.
- Optional GAS trigger for follow-up email.

## Recipe B: Knowledge Base to Assistant

Best for: SOP, maintenance QA, onboarding, policy lookup, personal knowledge assistant, LINE helper.

Workflow:

1. Gather source docs in Drive.
2. Normalize file names and prepare a source manifest.
3. NotebookLM becomes the source-grounded reading room.
4. Codex drafts FAQ, decision tree, answer policy, and unsupported-question handling.
5. GAS or LINE integration can be planned only after knowledge scope is stable.

Recommended outputs:

- Source inventory.
- FAQ and answer policy.
- Knowledge gaps list.
- GAS or LINE assistant PRD.
- Test questions and expected answer style.

## Recipe C: Report Factory

Best for: research report, market scan, internal analysis, project proposal, meeting pre-read.

Workflow:

1. Build a source pack from URLs, PDFs, Docs, Slides, Sheets, and videos.
2. NotebookLM generates source-grounded report, mind map, data table, and Audio Overview.
3. Codex critiques the report for missing viewpoints, weak evidence, and decision relevance.
4. Codex rewrites into the target format: memo, proposal, briefing, blog post, or teaching handout.

Recommended outputs:

- PRD.
- Source matrix.
- NotebookLM report.
- Codex critique.
- Final report with citations or source notes.
- One-page summary.

## Recipe D: Sheet Dashboard and Decision Room

Best for: weekly KPI, purchasing, customer service, admin workload, inventory, repair cases.

Workflow:

1. Inspect spreadsheet fields and data grain.
2. Clean categories, dates, IDs, missing values, and duplicate rows.
3. Build summary tables and charts.
4. Use NotebookLM only after context documents or narrative interpretation are needed.
5. Codex prepares a dashboard explanation and decision checklist.

Recommended outputs:

- Data dictionary.
- Cleaning checklist.
- KPI definitions.
- Dashboard layout.
- Action-oriented insight memo.

## Recipe E: Automation and Notification

Best for: form submit email, scheduled digest, Drive file summary, weekly report, task reminder.

Workflow:

1. Start with a manual workflow map.
2. Identify event trigger: form submit, time-based, file change, sheet edit.
3. Draft GAS script and store API keys in Script Properties.
4. Test with fake or non-sensitive data.
5. Add logs, error handling, and rollback instructions.

Recommended outputs:

- Automation PRD.
- GAS script.
- Test plan.
- Failure handling note.
- User-facing email or message template.

## Recipe F: Presentation and Showcase

Best for: capstone presentation, class demo, management briefing, project outcome.

Workflow:

1. Use NotebookLM to produce slide deck, infographic, report, or mind map when available.
2. Use Codex to reorganize the narrative: problem, data, insight, action, next step.
3. Use open-slide style dynamic slides for interactive storytelling when the audience benefits from motion or live exploration.
4. Use generated images only for diagrams, icons, scenario illustrations, or visual metaphors that improve comprehension.

Recommended outputs:

- Slide outline.
- Speaker notes.
- Visual asset plan.
- NotebookLM slide deck or infographic.
- open-slide implementation plan or files.

## Tool Choice Heuristic

- Need grounded synthesis across sources: NotebookLM.
- Need forms, collection, branching: Google Forms.
- Need tables, calculations, charts: Google Sheets.
- Need polished written output: Google Docs or Markdown.
- Need storage and permissions: Drive.
- Need automation: GAS.
- Need orchestration, critique, PRD, code, templates: Codex.
- Need visual narrative: NotebookLM slides, Canva, or open-slide.
