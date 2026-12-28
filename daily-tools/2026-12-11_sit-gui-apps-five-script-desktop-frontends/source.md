# SIT GUI Apps：把五支 Linux 測試 script 包成桌面介面，但一行測試邏輯都不改

SIT GUI Apps 是一組純 Python 3 標準函式庫＋tkinter 寫成的 Linux 桌面程式，替既有的五支硬體測試 script（Cycles_FIO_Combo 電源循環＋FIO 整合、FIO 儲存壓力測試、Cycles 電源循環、Redfish 驗證、LAN 網路吞吐量）各做一個外殼：幫你填參數、事先顯示完整指令、照原樣執行 script、事後整理 log。GUI 只是外殼，測試邏輯完全沒動，script 原本的確認提示也不會被 GUI 代答。版本 v1.0.1（2026-12-11）。

## 為什麼值得關注

這五支 script 加起來有數十個旗標、互動提示與危險動作（寫盤、電源循環、韌體更新、BMC 還原出廠值）。新人要記參數很容易打錯，老手也會忘記某個旗標在哪個版本。SCRIPT_INVENTORY.md 盤點出的痛點很具體：
- Combo 有 `-p`、`--rounds`、`--hours`、`--order`、`--bg`、`--resume` 等十幾個旗標和模式。
- FIO SUSE v8.3 以前沒有寫盤確認；Redfish 的 BMC IP 在 script 裡預設成另一台機器的位址；`multi_sut.sh start` 內部帶 `-y`，完全沒有確認提示。
- Redfish 連續登入失敗 5 次會鎖 BMC 帳號。

GUI 的價值不是「更好看」，而是把這些風險放到執行前的那一刻：參數在表單裡、指令完整列出、危險動作要打字確認。

## 技術重點

**1. 真的 PTY，而不是重寫提示。** `runner.py` 的 PtyRunner 用 `pty.fork()` 執行 script，script 看到的是真正的終端機，所以 `read -p`、顏色、Ctrl+C、sudo 密碼提示都照舊。GUI 內建一個終端機畫面（termscreen／termview），支援一般顏色與游標控制，右側有 [送出][Enter][y][n][貼上] 按鈕。取捨是不支援全螢幕程式（vim、top 會亂）。

**2. 三級安全分級。** 唯讀（前置檢查、版本資訊）直接執行；會變更（裝套件、改設定、中止測試）跳確認視窗；高風險（寫盤、電源循環、韌體更新、BMC 操作）要在確認視窗裡**打字**：`RUN`、`ERASE`（寫盤）、`FLASH`（網卡韌體）、或 BMC IP（Redfish）。確認視窗列出完整指令與工作目錄。GUI 永遠不帶 `-y`／`--yes`／`--skip-ac-check`／`--force-ac`。

**3. 密碼與設定檔處理。** 密碼只在終端機畫面輸入、不存檔；設定檔編輯器把 `*PASS*`、`SECRET`、`TOKEN` 的值遮成 `<unchanged>`，存檔前另存 `.bak`。

**4. Log 儀表板。** 左側依 log 關鍵字給判定（ALL CLEAR／REVIEW WARNINGS／ISSUES DETECTED）與 PASS／WARN／INFO／FAIL 四格計數，可匯出 CSV；右側可篩選、搜尋。表格最多 20000 行，超過時先移出較舊的 INFO／PASS，但統計仍保留。v1.0.1 修正了長 log 忘記早先 FAIL、監看畫面重繪重複統計、`FAIL : 0` 這類總結行誤判，並把 `[CRIT] IMPORTANT:` 提醒列為 WARN。注意判定只是關鍵字統計，正式結果仍以 script 自己的報告為準。

**5. 離線友善的選型。** 只用標準函式庫、語法限制在 Python 3.6（RHEL 8 系統 Python），唯一要裝的是 tkinter 與中文字型。`setup_deps.sh` 的來源順序是安裝 ISO → `offline_pkgs/<os>-<版號>/` → 線上套件庫（會先問）；缺件時可在同版本的連網機器跑 `collect_offline_pkgs.sh` 打包。沒有桌面的伺服器用 `ssh -X` 把畫面開到自己電腦。刻意不選網頁介面（多開埠與登入、增加攻擊面）、Qt／Electron（離線體積大）、TUI。

**6. 自我測試。** `_tools/selftest.py` 只讀 script、組指令、不執行任何測試，檢查每個指令指到的檔案存在、旗標在 script 裡找得到、中英翻譯沒有漏。改了 script 參數或版號資料夾後跑一次即可。

**7. 雙語與主題。** 中文／English、淺色／深色可切換，設定記在 `~/.config/sit_gui/<程式>.json`。

## 誠實的狀態說明

README 明講：目前只在 Windows 上做過語法、指令組合測試與 `--demo` 示範模式畫面檢查，**尚未在任何 Linux 機器上跑過，也沒對任何硬體或 BMC 執行過**。影片中不要講成「已實機驗證」。建議上機流程：`setup_deps.sh --check` → `run.sh --demo` → 只跑唯讀功能 → 確認提示、密碼、Ctrl+C、sudo → 最後才跑會寫盤或動電源的功能。

另一個要提醒的坑：跟著視窗跑的 script，視窗關掉或 ssh -X 斷線就會中斷；過夜測試要用 Combo 的「背景執行」或 Cycles 的背景選項，其他三支請改用 tmux／nohup。

## 可延伸的影片角度

- 「怎麼替老舊 shell script 加安全外殼而不改它」：PTY ＋ 打字確認 ＋ 永不帶 `-y`，適合做成工具設計類單集。
- 「測試工程師的危險動作清單」：以 SCRIPT_INVENTORY 的危險動作表為骨架，對應 GUI 的三級確認。
- 可搭配既有的 Cycles／FIO Combo、Redfish DMTF 驗證相關單集，作為「操作層」的續集。
