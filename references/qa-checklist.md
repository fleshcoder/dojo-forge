# Dojo Forge 品質驗收清單（QA Checklist）

每次完成 **Phase 4（建置骨架）** 或 **逐章鍛造（`/build-chapter`）** 後，交接給使用者之前，必須逐條自我檢查。只要有任何一項未過，立刻修正再交付。

---

## A. 骨架與跨工具相容性檢查（Phase 4 必檢）

- [ ] **無殘留佔位符**：全域搜尋 `{{` 與 `}}`，確認所有模板變數皆已替換為本道場真實內容，**包含 `.player/*.template` 裡的 `{{COURSE_TITLE}}`、`{{CH01_SLUG}}` 等**。執行時才填的欄位一律是 `<角括號>`（如 `<chapter title>`），不在此檢查範圍。模板的撰寫註解（`<!-- ... -->`、`*(Repeat for …)*`、`*(remove if …)*`）也已刪除。
- [ ] **多工具入口齊全**：根目錄具備 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`.cursorrules`、`.windsurfrules`、`.clinerules`、`.github/copilot-instructions.md`；`AGENTS.md` 以外的入口檔皆指向 `AGENTS.md`，所有入口檔都重申挑戰模式禁代答鐵律。
- [ ] **玩家技能同步**：`.agents/skills/` 與 `.claude/skills/` 都包含完整玩家指令（`play`、`pause`、`hint`、`verify`、`next`、`progress`、`skip-to`、`review`、`build-chapter`、`upgrade`），兩邊內容一致。
- [ ] **風格 Sub-Rule 獨立鎖定**：目標道場具備 `engine/style-rule.md`（僅複製選定的 1 份 `references/styles/<style>.md`，無其他風格殘留），且通過該檔案底部的「風格純度禁忌（Style Purity Checks）」。
- [ ] **課程語言一致**：`course.yaml` 有 `course.language`，所有教材的正文與段落標題都用這個語言（專業術語依 SKILL.md「語言分工」的術語規則）。
- [ ] **狀態保護**：`.gitignore` 已忽略 `.player/progress.yaml`、`.player/playbook.md`、`.player/journal.md`，但保留 `!.player/*.template`。
- [ ] **研究原料紮實**：`_research/` 內 3 份文件（`01-concept-map.md`、`02-common-pitfalls.md`、`03-real-world-scenarios.md`）皆具實質領域深度，非泛泛大綱，且第一行都有 `ENGINE ONLY — spoilers` 標示。
- [ ] **版本紀錄**：`course.yaml` 的 `course.forge_version` 等於本 skill 根目錄 `VERSION` 的內容。
- [ ] **藍圖與設定同步**：`course.yaml` 中的章節清單、slug、驗收類型與 `BLUEPRINT.md` 完全一致，已建章節標為 `built`，未建章節標為 `planned`。

---

## B. 單章內容與教學法檢查（每鍛造一章必檢）

- [ ] **不灌水深度與風格純度**：每篇 Lesson 嚴格遵守 `engine/style-rule.md` 的結構、語氣與禁忌（例如 `story-rpg` 角色必貫穿 3 節點、世界觀貼合學習者背景；`case-study` 無虛構角色；`socratic-mentor` 短回合互動；`zero-fluff` 零廢話）；若為考照課程，考點對應集中收於文末不打斷正文。
- [ ] **玩家看得到的檔案不含答案**：逐份讀過（不要只靠關鍵字搜尋，教材語言不一定是英文），確認每種檔案只包含下列內容：
  - 章節 `README.md`：開場、學習目標、課程與挑戰列表、下一章銜接。
  - `lessons/*.md`：教學內容、玩家回合與微檢測的題目，沒有微檢測答案（HTML 註解也算，題目引用的輸出裡也不能已經寫著答案）；玩家回合的題目和它之前的文字不寫出答案（回合之後的教學可以講解）；教學內容不提前點破本章挑戰要考的特定陷阱。
  - `challenges/*.md`：情境、任務要求、繳交位置與三階提示，沒有參考解、預期結論或復盤筆記。
  - `quiz.md`：題目、選項與複習卡題目，沒有答案、詳解或洩漏答案的概念標籤；5 題的正解分散在 A–D（同一個字母最多 2 題），正解不會總是最長的選項。
  - `engine/world.md`：語氣範例不引用本課程挑戰的內容。
  - 玩家看得到的正文與標題裡沒有 CD1–CD8 代號或「（不給答案）」之類的設計標記（challenge frontmatter 的 `octalysis_drives` 是給引擎的欄位，保留）。
  - `BLUEPRINT.md`：只有路線、題型、驗收方式與要練的能力，沒有植入缺陷、預期結論或紅旗答案清單。
  - `_research/` 第一行有 `ENGINE ONLY — spoilers` 標示，且列入 AGENTS.md 的劇透檔規則。
  - starter 檔、setup 腳本、課程叫玩家打開或執行的輔助程式：不含邊界值、預期輸出或植入缺陷清單（這些放在驗證腳本或 `answer-key.md`）。
  - 上述答案全部在 `answer-key.md`（微檢測、挑戰復盤、quiz、複習卡、章末 Exit Check 五區齊全）或 `challenges/rubrics/`。
- [ ] **跨檔不互相劇透**：每題 Challenge 的實例（資料表、案例、文件、數字）和 lessons 的示範、`quiz.md` 的題目、其他 Challenge 都不同；把三階提示連著讀完，玩家仍然要自己做出關鍵判斷（提示只說往哪看、該問什麼，不點名答案、不把候選刪到只剩一個）。
- [ ] **玩家回合**：每篇 Lesson 用 `grep -c '^> ▶'` 數得到至少 2 個玩家回合，都在微檢測之前，形式符合 `engine/style-rule.md` 的「玩家回合」；`answer-key.md` 每堂課有必教重點，每個回合有期望判斷、1–2 個常見錯答與後果、匯回哪個必教重點。後果是虛擬或真實事實，不羞辱玩家。
- [ ] **玩家回合不可猜**：回合的答案沒有在本課或前面課程先講過；正解不總是同一種（例如不總是「不同意搭檔」），有些回合是預測或選擇題。
- [ ] **挑戰只用教過的詞**：Challenge 與 quiz 用到的術語都在本章或前面章節教過，沒教過的就在題目裡定義。
- [ ] **學習目標固定**：本章的課題與學習目標和 `BLUEPRINT.md` 一致；依玩家紀錄調整的只有例子、難度、節奏與劇情回收。
- [ ] **交錯實戰節奏**：`course.yaml` 已宣告本章的 `sequence`，確保玩家在 `lesson-01` 後能盡快遇到實戰 Challenge，而非連聽 3 堂純講義。
- [ ] **真實踩坑導向**：每章至少 1 題 Challenge 屬於「除錯 / 找碴 / 危機處理」類型，且直接源自 `_research/02-common-pitfalls.md`。
- [ ] **三階提示完整且防洩題**：每題 Challenge 都內建 Hint 1（方向）、Hint 2（縮小範圍）、Hint 3（檢核框架與線索，**不可把每題完整答案直接條列寫完**），且用 `<details>` 折疊。
- [ ] **八角元素落地**：
  - 本章有至少 1 個 CD3 開放解法或 Bring Your Own Case 空間。
  - 戰後復盤包含明確的 `.player/playbook.md` 沉澱引導（CD4）。
  - 章末有銜接下一章的段落（CD7），寫法符合 `engine/style-rule.md` 的「章末銜接」；最終章則有畢業總結與真實應用清單。
  - **無假遊戲化**：全章沒有無意義的 XP、金幣、空洞徽章。
- [ ] **跳級與複習齊全**：`quiz.md` 含 5 題情境式選擇題（非死背定義）＋ 3–5 張間隔複習快問卡；每題的答案、詳解與對應 Lesson、每張卡的答案都寫在 `answer-key.md`。
- [ ] **名詞與風格一致**：角色名、道場名、英文專業術語全文一致，沒有中途換名或中英混亂。
- [ ] **終端機視覺與圖表檢核**：
  - 對本章 `README.md` 與 `lessons/*.md` 執行 `python3 engine/check_ascii_diagram.py --markdown <file>` 全數通過（`OK:`，≤ 88 欄、無 Unicode 框線、CJK 對齊正確）。每篇 lesson 的輸出至少有一行 `[Diagram #`（「no ASCII diagrams found」代表圖沒被檢查到），除非該風格允許的替代形式（如 `zero-fluff` 的規則表）取代了圖。
  - `text` 區塊只放 ASCII 圖；命令輸出、查詢結果、log 一律放 `console` 區塊（否則檢核腳本會把表格輸出誤判成壞掉的圖）。
  - 純終端機教材未殘留無法渲染的 `mermaid` 區塊；正誤對照優先使用 `diff`。
  - 若本章產出 Tier 2/3 `visuals/*.html`（SVG 或動態流程），皆為零外部 CDN 依賴的單檔 HTML、於對應 Lesson 附上連結，且**嚴格遵守書卷編輯風**（暖紙淺色底 `#FAF8F5`、單欄充足留白、明體標題配清晰無襯線內文、克制低飽和雙色、精細 SVG 內距——**禁止暗底霓虹／Cyberpunk 儀表板風格**；也不套用使用者環境裡的公司品牌設計系統）。

---

## C. 驗收機制檢查（最關鍵，絕不可漏）

### 若為 `script` 類 Challenge
- [ ] **單題獨立不互撞**：每一題有獨立驗證入口（如 `verify-01.sh`），同時做多題時不會搶同一個 port、容器名或檔名。
- [ ] **失敗訊息不洩漏答案**：檢查腳本所有 `FAIL` / `echo` 輸出，確保不會把正確指令或完整解答印出來。
- [ ] **安全前綴**：所有建立的檔案／資源限制在 `workspace/` 或帶專屬前綴，並可被清理。
- [ ] **雙向煙霧測試（Smoke Test）**：在環境允許下，於專案的臨時副本裡執行驗證腳本：「未作答狀態」回傳非 0（FAIL），套上 `answer-key.md` 的參考解後回傳 0（PASS）。測完刪除副本，專案本身的 `workspace/` 與 `.player/` 維持未作答。

### 若為 `rubric` 或 `socratic` 類 Challenge
- [ ] **隱藏規準檔存在**：`challenges/rubrics/XX-rubric.md` 存在且路徑與 Challenge frontmatter 的 `rubric_path` 一致。
- [ ] **二元可觀測**：每一條檢核點都是明確可判 `[PASS]/[FAIL]` 的具體條件，不含「邏輯清晰」「理解深入」等主觀形容詞；涉及多個部分時寫明門檻（「四段都要」或「A/B/C 至少 2 項」），不讓評分者自行解讀。
- [ ] **具備紅旗清單**：列出 2–4 條「背名詞但沒真懂」的偽通過話術。
- [ ] **反例追問（`socratic` 必檢）**：預寫至少 2 個具體的 Edge-Case Probes 與對應過關訊號。
