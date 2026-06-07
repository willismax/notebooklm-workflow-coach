# Output Contracts

Use this file to keep deliverables consistent and traceable.

## Minimum Deliverable

Every substantial task should produce:

- Requirement summary or PRD.
- Source list.
- Tool chain.
- Output list.
- Risk and blind spot note.
- Learning note.

## Artifact Labels

Use clear labels:

- Official NotebookLM artifact: created inside NotebookLM Studio, such as Audio Overview, Video Overview, Report, Mind Map, Slide Deck, Infographic, Quiz, Flashcards, or Data Table.
- Codex-derived artifact: created by Codex from NotebookLM outputs, source notes, or local files, such as rewritten report, GAS script, open-slide deck, teaching handout, or custom chart.
- Manual fallback: instructions for the user to perform in NotebookLM or Google tools when automation is unavailable.

## Source Matrix

```markdown
| Source | Type | Added to NotebookLM? | Role | Sensitivity | Notes |
|---|---|---:|---|---|---|
```

## Final Response Shape

```markdown
## 完成內容
- ...

## PRD 摘要
- ...

## 工具鏈
- Codex:
- NotebookLM:
- Google 工具:

## 產出成果
| 成果 | 類型 | 路徑/連結 | 備註 |
|---|---|---|---|

## 風險提醒
- ...

## 你學到什麼
- ...

## 下次可以這樣問
...
```

## File Naming

Prefer descriptive Traditional Chinese file names for user-facing outputs:

- `PRD_任務名稱.md`
- `資料來源清單_任務名稱.md`
- `NotebookLM交接摘要_任務名稱.md`
- `報告_任務名稱.md`
- `簡報大綱_任務名稱.md`
- `GAS腳本_任務名稱.gs`
- `使用者操作指引_任務名稱.md`

## Handoff Note

When handing NotebookLM results back to Codex, ask for or create:

```markdown
# NotebookLM Handoff

## Notebook
- Title:
- Link or ID:

## Sources
- ...

## Generated Artifacts
- ...

## Key Findings
- ...

## Quotes or Source Anchors
- ...

## Questions for Codex
- ...
```
