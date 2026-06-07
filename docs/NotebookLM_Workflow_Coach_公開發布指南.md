# NotebookLM 工作流教練：公開發布指南

這份文件用來協助把 `notebooklm-workflow-coach` 發布成公開 GitHub 專案。公開版本的重點是「使用者自我學習與成長」，而不是綁定特定課程、特定教材網站或特定授課情境。

## 公開定位

NotebookLM Workflow Coach 是一套 Codex Skill，協助使用者把模糊的工作、研究、學習或生活情境，轉成可執行的 NotebookLM + Google Workspace 工作流。

它的角色是陪伴式工作流教練：

- 先幫使用者釐清需求，而不是直接丟工具。
- 產生 PRD，讓任務有明確受眾、資料來源、限制與成功標準。
- 規劃 NotebookLM、Google Forms、Sheets、Docs、Drive、Apps Script、簡報與視覺化工具的分工。
- 協助產出成果，也協助使用者理解方法。
- 主動提醒資料品質、隱私、AI 幻覺、額度與維護成本。

## GitHub Repo 建議結構

```text
notebooklm-workflow-coach/
├── README.md
├── LICENSE
├── skills/
│   └── notebooklm-workflow-coach/
│       ├── SKILL.md
│       ├── agents/
│       │   └── openai.yaml
│       ├── references/
│       └── scripts/
└── docs/
    ├── NotebookLM_Workflow_Coach_使用者指南.md
    └── NotebookLM_Workflow_Coach_公開發布指南.md
```

## README 建議訊息

可以把這段作為 GitHub README 的開頭：

```markdown
# NotebookLM Workflow Coach

NotebookLM Workflow Coach is a Codex Skill for turning vague workplace, learning, research, or life scenarios into source-grounded NotebookLM and Google Workspace workflows.

It guides users through three rounds of clarification, generates a PRD, plans source ingestion, recommends NotebookLM Studio artifacts, coordinates Google Forms, Sheets, Docs, Drive, and Apps Script workflows, and closes with a learning note so users can repeat the method next time.
```

## 對外示範 Prompt

```text
使用 notebooklm-workflow-coach。
我每週都要整理客戶回饋與服務紀錄，想找出常見問題、產生改善建議，並做成主管簡報。
我有 Google 表單回覆、試算表、幾份服務 SOP 文件。
請先用三輪對話幫我釐清需求，產生 PRD，並規劃 NotebookLM、Google 試算表、Google 文件與 Apps Script 可以怎麼串。
```

## 自我學習導向 Rubric

| 面向 | 成熟 | 可用 | 需要加強 |
|---|---|---|---|
| 需求釐清 | PRD 明確、受眾與決策清楚 | 有基本目標但成功標準不完整 | 只有工具操作，沒有問題定義 |
| 資料來源 | 來源完整、權限與敏感性有標記 | 有列來源但未分類 | 來源不清或不可追溯 |
| NotebookLM 運用 | 能產生官方成果並二次分析 | 有使用 NotebookLM 但整合不足 | 只把 NotebookLM 當聊天工具 |
| Google 工具串接 | Forms/Sheets/Docs/GAS 分工合理 | 有部分串接 | 沒有流程概念 |
| 風險意識 | 有隱私、資料品質、幻覺、維護提醒 | 有少量提醒 | 無風險檢查 |
| 學習遷移 | 能說明下次如何複製流程 | 有成果但反思不足 | 只完成一次性輸出 |

## 發布前檢查

- Skill 內不得包含私人教材、未公開連結、課堂限定資料包或個人雲端硬碟路徑。
- 文件應使用「使用者、學習者、陪伴式教練」語氣，避免把公開使用者定位在單一授課情境。
- 範例應可被不同產業、職務與生活情境套用。
- NotebookLM 額度與功能要標註「可能變動，請以官方介面與說明為準」。
- 不要把 API Key、OAuth token、Google Drive 私有連結或真實個資放進 repo。

## 安裝說明草稿

```text
1. 下載或 clone 這個 repo。
2. 將 skills/notebooklm-workflow-coach 複製到你的 Codex skills 目錄。
3. 重新啟動 Codex 或開新對話。
4. 用「使用 notebooklm-workflow-coach」開始。
```
