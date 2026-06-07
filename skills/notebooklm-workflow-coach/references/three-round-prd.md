# Three-Round Clarification and PRD

Use this file when the user starts with a vague idea. The goal is to finish clarification in about three conversational rounds, not to interrogate endlessly.

## Round 1: Situation

Ask for:

- Workplace or life context.
- Current pain or repeated task.
- Intended audience.
- Desired final output.

Good prompt:

```text
我先幫你把情境釐清成可以實作的任務。請用生活化方式回答四件事：
1. 這件事發生在哪個工作或生活場景？
2. 目前最麻煩、最花時間、最容易出錯的是什麼？
3. 做完後誰會看或使用成果？
4. 你希望最後得到什麼？例如報告、簡報、表單、儀表板、Podcast、通知信、SOP。
```

## Round 2: Sources and Constraints

Ask for:

- Available sources: URLs, PDFs, Docs, Sheets, Forms, Drive folders, meeting notes, videos, images.
- Data sensitivity.
- Tool access: Google account, NotebookLM, Sheets, GAS, Canva, Codex, open-slide.
- Time and quota constraints.

Good prompt:

```text
接著確認資料與限制。請告訴我：
1. 你手上有哪些資料來源？可以是網址、PDF、Google 文件、試算表、表單回覆、影片、圖片或雲端硬碟資料夾。
2. 這些資料有沒有個資、商業機密、受訓者或客戶資料，或任何不能上傳到 AI 的內容？
3. 你目前能使用哪些工具？NotebookLM、Google 表單、試算表、文件、GAS、Canva、Codex、open-slide 哪些可以用？
4. 你希望今天就完成，還是可以分階段完成？
```

## Round 3: Success and Workflow

Ask for:

- Decision or action the output should support.
- Required format and language.
- Review criteria.
- Automation frequency, if any.

Good prompt:

```text
最後把成果標準定清楚：
1. 這份成果要幫你或主管做什麼決定？
2. 成果要用什麼格式交付？例如 Google 文件、試算表、簡報、PDF、NotebookLM Podcast、互動簡報、Email。
3. 什麼樣的結果你會覺得「真的有用」？
4. 這是一次性任務，還是每週、每月、每次表單送出都要自動跑？
```

## PRD Template

After three rounds, produce:

```markdown
# PRD: [任務名稱]

## 1. 情境與目標
- 使用者:
- 場景:
- 目前痛點:
- 目標:

## 2. 受眾與使用方式
- 主要受眾:
- 他們要做的決策或行動:
- 成果使用時機:

## 3. 資料來源
| 來源 | 類型 | 用途 | 權限/敏感性 | 處理方式 |
|---|---|---|---|---|

## 4. 工具鏈
- Codex:
- NotebookLM:
- Google Forms:
- Google Sheets:
- Google Docs:
- Google Drive:
- GAS:
- Slides/open-slide/Image:

## 5. 預計交付成果
| 成果 | 官方 NotebookLM / Codex 衍生 | 格式 | 成功標準 |
|---|---|---|---|

## 6. 工作流程
1.
2.
3.

## 7. 風險與防呆
- 資料品質:
- 隱私與授權:
- AI 幻覺:
- 額度與手動步驟:
- 維護成本:

## 8. 下一步
- 立即可做:
- 需要使用者提供:
- 延伸自動化:
```

## Quality Bar

A usable PRD should answer:

- What are we trying to improve?
- What sources will ground the answer?
- What will be delivered?
- Who will use it?
- What should not be uploaded or automated?
- What will count as success?
