# Prompt Library

Use these prompts as starting points. Adapt them to the user's PRD.

## Start the Skill

```text
我想用 NotebookLM 與 Google 雲端工具完成一個職場任務。請先用三輪對話幫我釐清需求，最後產生 PRD、工具流程、資料來源清單、交付成果與風險提醒。
```

## NotebookLM Source Pack

```text
請把以下資料來源整理成 NotebookLM 筆記本規劃：
1. 每個來源的用途與可信度
2. 哪些來源適合直接上傳 NotebookLM
3. 哪些來源需要先清理或轉檔
4. 建議生成哪些 NotebookLM Studio 成果：Report、Mind Map、Audio Overview、Slide Deck、Infographic、Data Table、Quiz、Flashcards
5. 產出後要交給 Codex 做哪些二次分析
```

## NotebookLM Questions

```text
請根據這個 NotebookLM 筆記本回答：
1. 所有來源共同支持的 5 個核心觀點是什麼？
2. 哪些地方存在矛盾、例外或資料不足？
3. 如果我要向主管報告，最重要的 3 個決策訊息是什麼？
4. 有哪些看似合理但其實需要查證的推論？
請每一點都附上來源依據或說明缺口。
```

## Google Forms Design

```text
請幫我設計一份 Google 表單，目標是 [目的]，填寫對象是 [對象]。
請包含：
1. 表單說明文字
2. 題目清單、題型、是否必填
3. 適合後續分析的欄位命名
4. 是否需要邏輯跳題
5. 後續匯入 Google Sheets 後的分析欄位建議
```

## Google Sheets Analysis

```text
請根據這份試算表欄位，幫我設計分析架構：
1. 需要清理的欄位與規則
2. KPI 定義
3. 樞紐分析或 QUERY/SUMIFS/COUNTIFS 建議
4. 圖表與 Dashboard 版面
5. 最後要餵給 NotebookLM 的摘要表或匯出資料
```

## GAS Automation

```text
請幫我規劃 Google Apps Script 自動化：
任務: [任務]
觸發時機: [表單送出 / 每天固定時間 / 試算表編輯 / 手動執行]
資料來源: [表單 / 試算表 / 文件 / Drive]
輸出: [Email / Google Docs / Sheet / LINE / 摘要]
請提供：
1. 流程圖
2. GAS 程式
3. 權限與 API Key 安全處理方式
4. 測試資料
5. 常見錯誤與排除方式
```

## Report Critique

```text
請用嚴格但友善的角度檢查這份報告：
1. 哪些結論有來源支持？
2. 哪些結論只是猜測？
3. 是否缺少反方觀點或例外情境？
4. 是否能支持受眾要做的決策？
5. 請提出 3 個可以讓報告更有行動價值的修改。
```

## Presentation Storyline

```text
請把這份 NotebookLM 報告整理成 8-10 頁簡報：
1. 每頁標題
2. 核心訊息
3. 建議視覺: 表格、圖表、流程圖、情境圖、Infographic、圖片
4. 講者備註
5. 哪些頁面適合做成 open-slide 互動或動態呈現
```

## Student Learning Reflection

```text
請在完成成果後，額外幫我整理「我這次學到了什麼」：
1. 這次用了哪些工具，各自負責什麼
2. 哪個提示詞技巧最重要
3. 哪個步驟最容易出錯
4. 下次遇到類似情境可以怎麼複製這套流程
```
