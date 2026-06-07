# NotebookLM 工作流教練：使用者指南

NotebookLM Workflow Coach 是一套陪伴式 Codex Skill。它不是要你先懂程式，也不是只丟一堆工具名稱給你，而是陪你把「我想完成一件事」一步步變成可執行、可驗證、可複製的 AI 工作流。

它適合任何想把 NotebookLM、Google 表單、試算表、文件、雲端硬碟、Apps Script、簡報、報告、Podcast、Infographic 或資料分析串起來的人。

## 一句話啟動

把這句貼給 Codex：

```text
使用 notebooklm-workflow-coach。我想用 NotebookLM 與 Google 雲端工具完成一個職場、研究、學習或生活任務，請先用三輪對話幫我釐清需求並產生 PRD。
```

## 你會經過的流程

```mermaid
flowchart LR
  A["想法或痛點"] --> B["三輪釐清"]
  B --> C["PRD"]
  C --> D["資料來源清單"]
  D --> E["NotebookLM 筆記本"]
  E --> F["官方成果: 報告 / 心智圖 / 簡報 / Podcast / 表格"]
  F --> G["Codex 二次整理"]
  G --> H["可交付成果與學習筆記"]
```

## 三輪對話會問什麼

第一輪：你的情境  
例如工作或生活場景、目前痛點、誰會看成果、最後想要報告、簡報、表單、儀表板還是自動通知。

第二輪：你的資料  
例如表單回覆、試算表、PDF、Google 文件、YouTube、圖片、雲端硬碟資料夾，以及哪些資料可以或不可以上傳到 AI。

第三輪：成功標準  
例如這份成果要幫你做什麼決策、要用什麼格式交付、要不要定期自動化、怎樣才算真的有用。

## 你可以做的任務範例

| 使用情境 | 可能工具 | 可能成果 |
|---|---|---|
| 活動或課程回饋分析 | Forms, Sheets, NotebookLM, Codex | 摘要報告、圖表、改善建議 |
| 客訴或維修紀錄 | Forms, Sheets, GAS, NotebookLM | 問卷、分類表、知識庫、Email 通知 |
| 主管或團隊簡報 | NotebookLM, Codex, open-slide | 簡報大綱、互動簡報、講者稿 |
| 新人訓練或自我學習 | Docs, Drive, NotebookLM | Study Guide、Quiz、Flashcards、Podcast |
| 每週工作摘要 | Sheets, GAS, Docs | 自動週報、異常提醒、行動清單 |
| 研究與企劃資料整理 | URLs, PDFs, NotebookLM, Docs | 研究報告、比較表、決策摘要 |

## NotebookLM 額度提醒

NotebookLM 的功能與額度會變動，請以你登入後看到的 NotebookLM 介面與官方說明為準。練習時建議：

- 一個專案先控制在 10-20 個高品質來源。
- 大型 PDF 或表格先整理摘要，再丟進 NotebookLM。
- 先產生 Report 或 Mind Map，再決定要不要產生簡報、Podcast 或 Infographic。
- 所有結論都要回到來源，不要只因為文字流暢就相信。

官方參考：

- NotebookLM Help: https://support.google.com/notebooklm/
- NotebookLM limits and upgrades: https://support.google.com/notebooklm/answer/16213268

## 最推薦的練習方式

1. 先選一個你真的會用到的場景。
2. 把資料整理成「來源清單」。
3. 讓 Codex 幫你產生 PRD。
4. 用 NotebookLM 產出一份官方成果，例如 Report、Mind Map 或 Audio Overview。
5. 再讓 Codex 幫你改成主管看得懂的報告、同事看得懂的 SOP，或自己能展示的簡報。
6. 最後請 Codex 整理「我這次學到什麼」，把方法留給下一次使用。

## 好用提問範本

```text
我是一位 [角色]，想處理 [情境]。
目前資料有 [資料來源]。
我希望最後產出 [報告/簡報/表單/儀表板/Podcast/自動通知]。
請使用 notebooklm-workflow-coach，先問我三輪問題，再產生 PRD 和工具流程。
```

```text
請把這個 PRD 轉成 NotebookLM 筆記本規劃：
1. 哪些來源要放入 NotebookLM
2. 要產生哪些 Studio 成果
3. 哪些成果交給 Codex 二次整理
4. 哪些步驟需要 Google 表單、試算表、文件、雲端硬碟或 Apps Script
```

```text
完成成果後，請額外幫我整理：
1. 這次用了哪些工具
2. 每個工具負責什麼
3. 我下次可以怎麼複製這套流程
4. 哪些風險或盲點要注意
```

## 安全提醒

- 不要把密碼、API Key、身分證字號、個資、客戶名單或公司機密貼進聊天。
- 練習優先使用假資料、公開資料或已匿名資料。
- Apps Script 的 API Key 要放在 Script Properties，不要明寫在程式碼。
- 看到 AI 給的漂亮報告，也要檢查來源、樣本數、反方觀點與限制。

## 你最後應該拿到什麼

```mermaid
mindmap
  root((成果包))
    PRD
    資料來源清單
    NotebookLM成果
      Report
      Mind Map
      Audio Overview
      Slide Deck
      Data Table
    Codex衍生成果
      報告
      簡報
      Apps Script
      操作文件
    風險提醒
    下次練習提示詞
```
