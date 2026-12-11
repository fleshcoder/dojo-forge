# Dojo Forge

把任何想學的主題或現有資料（關鍵字、書籍、PDF、筆記、程式碼庫），鍛造成一個獨立、可玩、跨 AI 編輯器通用的互動式學習專案（Dojo）。

沒有網頁、沒有影片。打開你的 AI 編輯器，輸入 `/play`，在真實環境裡邊拆解問題邊學。

> 靈感源自 [`ericboy0224/learn-docker-and-k8s`](https://github.com/ericboy0224/learn-docker-and-k8s) 的「Prompt 即遊戲引擎」架構，並將其抽象為跨領域的通用 Skill，融入周郁凱八角框架（Octalysis）白帽動機設計與非程式知識驗收機制。

---

## 它跟直接問 AI「教我 XX」差在哪？

| 直接問 AI | 用 Dojo Forge 鍛造的學習專案 |
|---|---|
| 被動閱讀長篇講義，隔天忘光 | **交錯實戰＋輕量閉環**：每課結尾 30 秒角色微檢測、學完即打 Challenge、Playbook 由你先用白話歸納、章末動態出口複查 |
| AI 容易太客氣，隨便說你答對了 | 統一驗收引擎：程式題跑自動化測試，知識題跑「二元規準＋引文舉證＋紅旗清單」 |
| 一次生完容易灌水、跟不上你的進度 | 先建骨架與藍圖，再逐章鍛造；生下一章時會讀取你的弱點與筆記動態調整 |
| 學完只剩一段聊天紀錄 | 留下三份個人紀錄：結構化進度與弱點（`progress.yaml`）、個人作戰手冊（`playbook.md`）、時間軸學習日誌（`journal.md`） |

---

## 安裝方式

### 方式一：透過 `skills` CLI 安裝（推薦）

需要 Node.js 22.20 以上。

```bash
npx skills add fleshcoder/dojo-forge -g
```

- `-g` 裝到使用者目錄，任何資料夾都能用。dojo-forge 是用來開新道場的，建議裝成全域；不加 `-g` 只會裝進當下的專案。
- CLI 會問要裝給哪些 AI 工具（Claude Code、Codex、Cursor 等）。只裝給 Claude Code 可加 `-a claude-code`。
- 想固定版本，用 `fleshcoder/dojo-forge@<tag>`。

更新與移除：

```bash
npx skills update -g
npx skills remove -g dojo-forge
```

### 方式二：用 git clone 手動安裝

依你使用的 AI 工具選擇對應目錄：

```bash
# Codex、Antigravity 等讀 ~/.agents/skills 的工具
git clone https://github.com/fleshcoder/dojo-forge.git ~/.agents/skills/dojo-forge

# Claude Code
git clone https://github.com/fleshcoder/dojo-forge.git ~/.claude/skills/dojo-forge
```

更新時在該目錄執行 `git pull`。兩個工具都要用的話，clone 一份，另一個目錄用 `ln -s` 指過去，就不用更新兩次。

裝好後要開新的 session，AI 工具才會讀到 dojo-forge。

---

## 怎麼使用

安裝完成後，在任何工作區打開 AI 編輯器，直接說：

- 「我想學 SQL 效能調校，幫我用 dojo-forge 建一個學習專案」
- 「我這裡有一份財報分析筆記（或 PDF／repo），幫我用 dojo-forge 做成互動練習道場」

`dojo-forge` 會採「AI 主導提案＋兩個輕量確認節點」的節奏運行（如果想省事，直接說「一條龍幫我建好」也會依推薦預設自動跑完）：

```text
Phase 1: 起點對焦 [確認 1]    只問只有你知道的事：學習目標、目前起點、偏好風格（不考你領域知識）
    ↓
Phase 2: 主動研究萃取         查資料或讀你給的檔案 → 產出概念依賴圖、常見誤區、真實情境庫（_research/）
    ↓
Phase 3: 藍圖與檢核 [確認 2]  提出完整路線圖與八角動機配置（BLUEPRINT.md），拍板後才動工
    ↓
Phase 4: 鍛造骨架 + Ch01      套用通用引擎、多工具入口與 10 個玩家指令，先建好第 1 章可馬上開玩
    ↓
Phase 5: 品質驗收與交接       跑 QA 檢查清單（防答案洩漏、防資源衝突、煙霧測試）後交付
```

### 鍛造出來的專案怎麼玩？

打開生成的專案資料夾（支援 Antigravity、Claude Code、Cursor、Windsurf、Cline、Gemini CLI、GitHub Copilot），直接輸入指令或用自然語言對話：

- `/play` — 開始或從上次精準斷點接續（不重頭講已學段落；回鍋附 1 分鐘可選暖身複習）
- `/pause` — 暫停並寫入精準斷點存檔（記錄停在哪一段、已過的檢查項／追問與編輯中檔案），方便換新 session 無痛接軌
- `/hint` — 3 階漸進提示（方向 → 縮小範圍 → 檢核框架與關鍵線索），連卡 3 次提供 Guided Mode 陪跑
- `/verify` — 依題目設定自動跑 `script`、`rubric` 或 `socratic` 驗收
- `/next` — 推進下一課、下一題或下一章
- `/progress` — 查看能力樹解鎖進度、個人 Playbook 累積量與待複習概念
- `/skip-to <N>` — 老手跳章（需通過被跳過章節的情境測驗 ≥ 80%）
- `/review` — 間隔複習抽考，補回快生鏽的概念
- `/build-chapter <N>` — 依藍圖、你的卡關紀錄（`weak_spots`）與 Playbook 動態鍛造下一章；對已建好的章節使用則用新版重建（玩過的章節會先問你要不要重置該章進度）
- `/upgrade` — 把道場的引擎與指令升級到本機安裝的最新 dojo-forge（不動進度、作答與已建章節）

### 已經在玩的道場怎麼更新？

先把 dojo-forge 更新到新版（`npx skills update -g` 或 `git pull`），再到道場資料夾裡輸入 `/upgrade`（或說「把這座道場更新到最新的 dojo-forge」）。1.1.0 以前生成的道場還沒有 `/upgrade`，第一次請用說的，升級完就有了。

- **會換新**：引擎規則、教學風格規則、玩家指令與入口檔。道場自己加過的內容會先列出來，讓你決定保留或移除。
- **只補欄位**：`world.md`、`course.yaml` 缺少的新欄位，先給你看過、確認後才寫入。
- **不會動**：已建好的章節、你的進度與作答（`.player/`、`workspace/`）。新的課文規則從下一次 `/build-chapter` 開始套用。

被換掉的檔案會先備份到道場的 `.forge-backup/`。每座道場的 `course.yaml` 會記錄 `forge_version`，看得出它是哪一版生成的。

---

## 核心設計亮點

### 1. 程式與非程式知識，共用同一套實戰驗收（`/verify`）

非程式領域不靠無聊的選擇題充數，而是依題目本質選擇三種驗收模式（可在同一門課混搭）：

- **`script`（自動化執行）**：適合程式、SQL、Git、Linux、DevOps。每題獨立驗證腳本，避免多題互撞資源或 port，失敗輸出禁止洩漏答案。
- **`rubric`（產出物與案例找碴）**：適合財報、系統設計、PRD、合約、寫作、Code Review。AI 讀取隱藏規準檔，強制執行**二元可觀測條件**、**引文舉證（判 PASS 必須引述玩家原句）**與**紅旗清單**，防止 AI 討好放水。
- **`socratic`（費曼壓力追問與情境取捨）**：適合面試、談判、管理、歷史、抽象理論。AI 依預設邊界反例追問 2–3 輪，確認玩家不是只會背名詞。

選擇題只放在兩個對的位置：`/skip-to` 跳級門檻，以及 `/review` 間隔複習快問卡。

### 2. 周郁凱八角框架（Octalysis）白帽優先設計

這套系統拒絕「無意義 XP、虛擬金幣、斷簽扣分」這類淺層遊戲化，而是把重心放在能讓人長期自發學習的白帽與右腦動機：

- **CD1 重大使命**：開局綁定真實想解決的問題，不背脫節定義。
- **CD2 發展與成就**：每題有真實克服感與清楚的能力樹解鎖。
- **CD3 創造力與回饋**：每章保留開放解題空間，或讓玩家帶入自身真實案例（Bring Your Own Case）。
- **CD4 所有權與擁有感**：每過一關把心得沉澱到 `.player/playbook.md`，學完帶走一份能上戰場的個人手冊。
- **CD5 社會影響力**：透過導師陪跑與費曼教學（教會虛構新手）建立互動感。
- **CD6 / CD7 / CD8**：僅輕量點火（主線破完解鎖 Bonus 隱藏關、章末銜接下一章（依風格：懸念或下一個限制）與突發反轉追問、虛擬情境張力與溫和的概念生鏽提醒）。

### 3. 四種獨立教學風格 Sub-Rules（杜絕風格污染）

4 種風格各自隔離在 `references/styles/`，建置道場時**只複製選中的那 1 份到 `engine/style-rule.md`**，避免不同風格的語氣互相干擾（日後想中途換風格，也只需替換該檔案）：

| 風格 | 最適合的學習主題 | 最適合的學習者 | 較不建議使用時機 |
|---|---|---|---|
| **`story-rpg`**<br>沉浸式劇情 RPG | 從 0 到 1 入門、多步驟實作（Docker/K8s）、考照（iPAS/AWS/PMP）、語言情境、學生與幼童學科 | 怕枯燥、需要情境代入感；世界觀依背景提案（職場、偵探社、校園、魔法學院、開店模擬）或自訂 | 已經很熟、只想花 20 分鐘速查重點的人 |
| **`case-study`**<br>真實案例剖析 | 財報投資、系統架構與當機復盤、商業策略、PM、法律合約、歷史、醫學診斷 | 偏務實、喜歡從真實數據與歷史成敗練判斷力、不愛虛構同事演戲 | 純語法或幾乎沒有歷史案例的基礎工具操作 |
| **`socratic-mentor`**<br>導師蘇格拉底對談 | 統計直覺、演算法思想、系統設計、談判管理、心理／哲學、精讀硬核書籍或論文 | 喜歡一對一深度思辨、想練邏輯與面試答辯、願意每輪動腦回應反例 | 想快速掃完大量事實知識點、或當下只想看重點整理 |
| **`zero-fluff`**<br>零廢話純實戰 | SQL 調校、Git 救火、Linux CLI、新語言／框架速成、LeetCode、考前衝刺總複習 | 有相關底子、趕時間要立刻拿去工作用、反感寒暄與劇情鋪陳 | 零基礎且對該領域有畏懼感的新手 |

### 4. 三層視覺表達（終端機優先 ＋ HTML/SVG 升階）

- **Tier 1（終端機原生，預設）**：優先用 `diff` 正誤對比、`call tree`、`pseudocode` 與純 ASCII 圖（寬度 ≤ 88 欄），並內建支援中文雙倍寬度的 `scripts/check_ascii_diagram.py` 機械驗收對齊，避免純終端機輸出未渲染的 Mermaid。
- **Tier 2（複雜靜態圖）**：節點過多或需要幾何／拓撲結構時，產出零外部相依的單檔 **HTML + 內嵌 SVG**（採暖紙底、克制雙色、單欄大留白的**書卷編輯風**，像翻圖解書一樣清爽好讀，拒絕暗底霓虹儀表板），於終端機回傳可點擊的 `file://` 連結。
- **Tier 3（多方動態流程）**：涉及時間軸交接、狀態演變或演算法步驟時，產出帶步驟時間軸與播放控制的單檔互動 HTML（若本機裝有 `animated-flow-map` 或 `show-me` 亦會自動連動）。

---

## 專案結構

```text
dojo-forge/
├── SKILL.md                             # 主控制流程（5 階段 + 逐章鍛造模式 + 升級既有道場）
├── VERSION                              # 目前版本，生成道場時寫入 course.yaml 的 forge_version
├── scripts/
│   └── check_ascii_diagram.py           # 支援 CJK 雙倍寬度的 ASCII 圖機械檢核器（預設 88 欄）
├── references/
│   ├── pedagogy-and-octalysis.md        # 共通教學法心法與八角框架平衡檢核
│   ├── styles/                          # 4 份獨立風格 Sub-Rules（story-rpg / case-study / socratic-mentor / zero-fluff）
│   ├── verification-and-archetypes.md   # 三種驗收模式、知識型題型與防放水護欄
│   ├── visual-teaching-guide.md         # 三層視覺教學指南（Terminal ASCII / SVG HTML / 動態流程）
│   ├── upgrade-existing-dojo.md         # 把既有道場升級到新版的流程
│   └── qa-checklist.md                  # 交付前品質驗收清單（含風格純度檢核）
└── resources/templates/
    ├── entrypoints.md                   # 多 AI 編輯器入口模板與 .gitignore
    ├── engine/                          # 通用引擎（rules / validation / engagement / world）
    ├── player-skills/                   # 生成專案內建的 10 個玩家指令模板
    ├── chapter/                         # 章節、課程、挑戰、隱藏 rubric、quiz、答案檔（answer-key）模板
    └── state/                           # course.yaml、progress.yaml、playbook.md、journal.md 模板
```

---

## License

MIT
