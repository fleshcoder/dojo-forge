# Dojo Forge 品質驗收清單（QA Checklist）

每次完成 **Phase 4（建置骨架）** 或 **逐章鍛造（`/build-chapter`）** 後，交接給使用者之前，必須逐條自我檢查。只要有任何一項未過，立刻修正再交付。

---

## A. 骨架與跨工具相容性檢查（Phase 4 必檢）

- [ ] **無殘留佔位符**：全域搜尋 `{{` 與 `}}`，確認所有模板變數皆已替換為本道場真實內容（`.player/*.template` 裡的預期格式說明除外）。
- [ ] **多工具入口齊全**：根目錄具備 `AGENTS.md`、`CLAUDE.md`、`GEMINI.md`、`.cursorrules`、`.windsurfrules`、`.clinerules`、`.github/copilot-instructions.md`，且皆指向 `AGENTS.md` 並重申挑戰模式禁代答鐵律。
- [ ] **玩家技能同步**：`.agents/skills/` 與 `.claude/skills/` 都包含完整玩家指令（`play`、`pause`、`hint`、`verify`、`next`、`progress`、`skip-to`、`review`、`build-chapter`、`engage-check`），且 `engage-check` 標註 `user-invocable: false`。
- [ ] **風格 Sub-Rule 獨立鎖定**：目標道場具備 `engine/style-rule.md`（僅複製選定的 1 份 `references/styles/<style>.md`，無其他風格殘留），且通過該檔案底部的「風格純度禁忌（Style Purity Checks）」。
- [ ] **狀態保護**：`.gitignore` 已忽略 `.player/progress.yaml`、`.player/playbook.md`、`.player/journal.md`，但保留 `!.player/*.template`。
- [ ] **研究原料紮實**：`_research/` 內 3 份文件（`01-concept-map.md`、`02-common-pitfalls.md`、`03-real-world-scenarios.md`）皆具實質領域深度，非泛泛大綱。
- [ ] **藍圖與設定同步**：`course.yaml` 中的章節清單、slug、驗收類型與 `BLUEPRINT.md` 完全一致，已建章節標為 `built`，未建章節標為 `planned`。

---

## B. 單章內容與教學法檢查（每鍛造一章必檢）

- [ ] **不灌水深度與風格純度**：每篇 Lesson 嚴格遵守 `engine/style-rule.md` 的結構、語氣與禁忌（例如 `story-rpg` 角色必貫穿 3 節點、世界觀貼合學習者背景；`case-study` 無虛構角色；`socratic-mentor` 短回合互動；`zero-fluff` 零廢話）；若為考照課程，考點對應集中收於文末不打斷正文。
- [ ] **交錯實戰節奏**：`course.yaml` 已宣告本章的 `sequence`，確保玩家在 `lesson-01` 後能盡快遇到實戰 Challenge，而非連聽 3 堂純講義。
- [ ] **真實踩坑導向**：每章至少 1 題 Challenge 屬於「除錯 / 找碴 / 危機處理」類型，且直接源自 `_research/02-common-pitfalls.md`。
- [ ] **三階提示完整且防洩題**：每題 Challenge 都內建 Hint 1（方向）、Hint 2（縮小範圍）、Hint 3（檢核框架與線索，**不可把每題完整答案直接條列寫完**），且用 `<details>` 折疊。
- [ ] **八角元素落地**：
  - 本章有至少 1 個 CD3 開放解法或 Bring Your Own Case 空間。
  - 戰後復盤包含明確的 `.player/playbook.md` 沉澱引導（CD4）。
  - 章末有銜接下一章的懸念或思考鉤子（CD7），最終章則有畢業總結與真實應用清單。
  - **無假遊戲化**：全章沒有無意義的 XP、金幣、空洞徽章。
- [ ] **跳級與複習齊全**：`quiz.md` 含 5 題情境式選擇題（非死背定義）＋ 3–5 張間隔複習快問卡，且每題附詳解並對應回特定 Lesson。
- [ ] **名詞與風格一致**：角色名、道場名、英文專業術語全文一致，沒有中途換名或中英混亂。
- [ ] **終端機視覺與圖表檢核**：
  - 對本章 `README.md` 與 `lessons/*.md` 執行 `python3 engine/check_ascii_diagram.py --markdown <file>` 全數通過（`OK:`，≤ 88 欄、無 Unicode 框線、CJK 對齊正確）。
  - 純終端機教材未殘留無法渲染的 `mermaid` 區塊；正誤對照優先使用 `diff`。
  - 若本章產出 Tier 2/3 `visuals/*.html`（SVG 或動態流程），皆為零外部 CDN 依賴的單檔 HTML、於對應 Lesson 附上連結，且**嚴格遵守書卷編輯風**（暖紙淺色底 `#FAF8F5`、單欄充足留白、明體標題配清晰無襯線內文、克制低飽和雙色、精細 SVG 內距——**禁止暗底霓虹／Cyberpunk 儀表板風格**）。

---

## C. 驗收機制檢查（最關鍵，絕不可漏）

### 若為 `script` 類 Challenge
- [ ] **單題獨立不互撞**：每一題有獨立驗證入口（如 `verify-01.sh`），同時做多題時不會搶同一個 port、容器名或檔名。
- [ ] **失敗訊息不洩漏答案**：檢查腳本所有 `FAIL` / `echo` 輸出，確保不會把正確指令或完整解答印出來。
- [ ] **安全前綴**：所有建立的檔案／資源限制在 `workspace/` 或帶專屬前綴，並可被清理。
- [ ] **實際煙霧測試（Smoke Test）**：在環境允許下實際執行該驗證腳本，確認語法無誤、在「未作答狀態」確實回傳非 0（FAIL），不會誤判通過。

### 若為 `rubric` 或 `socratic` 類 Challenge
- [ ] **隱藏規準檔存在**：`challenges/rubrics/XX-rubric.md` 存在且路徑與 Challenge frontmatter 的 `rubric_path` 一致。
- [ ] **二元可觀測**：每一條檢核點都是明確可判 `[PASS]/[FAIL]` 的具體條件，不含「邏輯清晰」「理解深入」等主觀形容詞。
- [ ] **具備紅旗清單**：列出 2–4 條「背名詞但沒真懂」的偽通過話術。
- [ ] **反例追問（`socratic` 必檢）**：預寫至少 2 個具體的 Edge-Case Probes 與對應過關訊號。
