# 升級既有道場（Upgrade an Existing Dojo）

使用者在既有的 Dojo 專案裡輸入 `/upgrade`，或說「把這座道場更新到最新的 dojo-forge」「升級道場」時，照這份流程做。目標：讓已經在玩的道場拿到新版引擎與玩家指令，同時完全不動玩家的進度、作答和已經建好的課程。

## 檔案分類

依 `course.yaml` → `course.forge_version` 判斷這座道場是哪一版生成的；沒有這個欄位代表比 1.1.0 更舊。本 skill 的目前版本在根目錄的 `VERSION`。

| 類別 | 檔案 | 升級時 |
| --- | --- | --- |
| 換新 | `engine/rules.md`、`engine/validation.md`、`engine/engagement.md`、`engine/check_ascii_diagram.py` | 用本 skill 的模板重新產生 |
| 換新 | `engine/style-rule.md` | 重新複製 `references/styles/<course.style_mode>.md` |
| 換新 | `.claude/skills/*/SKILL.md` 與 `.agents/skills/*/SKILL.md` | 用 `resources/templates/player-skills/` 重新產生，兩邊一致；模板新增的指令（例如 `upgrade`）一併加入，模板已經沒有的指令（例如舊版的 `engage-check`）刪掉 |
| 換新 | `.player/progress.yaml.template`、`.player/journal.md.template` | 用 `resources/templates/state/` 重新產生，章節清單取自 `course.yaml` |
| 重新套用並保留課程值 | `AGENTS.md` 與其他入口檔、`.gitignore` | 用 `entrypoints.md` 重新產生；`.gitignore` 只補缺少的行 |
| 只補欄位 | `engine/world.md`、`course.yaml` | 模板有、舊檔沒有的欄位（例如 `Player Role`、`course.language`）：依現有課程內容擬好內容，給使用者看過、確認後才寫入；已有的內容不改寫，只有和 `course.yaml` 矛盾的值（例如 `world.md` 寫的風格名稱不是 `course.style_mode`）提出修正、確認後才改。最後把 `course.forge_version` 設為目前版本 |
| 不動 | `curriculum/`、`BLUEPRINT.md`、`_research/`、專案 `README.md`、`.player/playbook.md.template`、`engine/env-check.sh`、`engine/cleanup.sh` | 這些是為這座道場生成的內容；新的章節規則從下一次 `/build-chapter` 開始套用；想讓已建章節也換成新格式，回報時告訴使用者可以用 `/build-chapter <N>` 重建 |
| 不動 | 表上沒有列到的其他檔案與目錄（例如使用者自己放的參考資料） | 不是 dojo-forge 產生的，升級不處理 |
| 絕不碰 | `.player/progress.yaml`、`.player/playbook.md`、`.player/journal.md`、`workspace/` | 玩家的進度與作答；新版引擎會自己處理舊存檔缺少的欄位 |

重新產生時，`{{...}}` 的值依序取自：同一個舊檔裡對應位置的寫法（例如 `AGENTS.md` 的術語清單、`progress.yaml.template` 的範例概念）、`course.yaml`、`engine/world.md`。

## 流程

1. **確認是道場**：專案根目錄有 `course.yaml` 與 `engine/rules.md`，否則停下來說明。
2. **找出道場自己的修改**：把每個要換新的檔案和它的新版逐一比對，區分兩種差異：
   - 舊版模板的寫法：直接換成新版。
   - 這座道場自己加的內容（為這門課寫的段落、玩家要求的例外規則等）：逐條列出，連同新版有沒有規則和它衝突。
3. **列出變更計畫**：舊版 → 新版的版本號；會換新、會補欄位、不會動的檔案；第 2 步找到的每一條道場自己的內容，各附建議（保留，或因為和新版規則衝突而移除）。等使用者確認，使用者決定保留的內容在換新後加回新檔。
4. **備份**：把所有會被換新或補欄位的檔案，連同相對路徑複製到 `.forge-backup/<YYYYMMDD-HHMM>/`，並確認 `.gitignore` 忽略 `.forge-backup/`。專案是 git repo 時，也建議使用者先 commit 目前狀態。
5. **換新與補欄位**：照上表與第 3 步確認的計畫執行。產生檔案的規則和 Phase 4 相同：替換所有 `{{...}}`、刪掉模板撰寫註解、保留 `<角括號>` 執行時欄位。
6. **自我檢查**：
   - 換新的檔案裡沒有殘留 `{{`。
   - `.claude/skills/` 與 `.agents/skills/` 的指令清單和內容一致。
   - 「不動」與「絕不碰」兩類檔案的內容都沒有變。
7. **回報**：用幾行說明換了哪些檔、補了哪些欄位、保留或移除了哪些道場自己的內容、備份在哪裡，以及哪些新功能要從下一章才會出現（例如新的課文規則只影響之後 `/build-chapter` 生成的章節）。
