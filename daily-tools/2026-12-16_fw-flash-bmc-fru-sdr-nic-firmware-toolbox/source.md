# FW-flash：伺服器 BMC／FRU／SDR／AI-NIC 韌體維運工具箱

FW-flash 是一個把伺服器產線與測試現場最常碰到的「刷韌體、寫 FRU、壓 SDR、設定 AI 網卡」五件事收進同一個資料夾的工具箱：BMC 韌體以 AMI YAFUFlash 更新、FRU 資料用文字檔編輯後寫回 BMC、SDR 感測器用 ipmitool 連續讀取做壓力測試、AMD Pensando AI-NIC 則有一支完整的 SIT 自動化腳本。它解決的是「這些動作平常散落在各種舊工具、舊文件、個人腳本裡，換人接手就找不到、刷錯映像也沒人攔」的問題。

## 為什麼值得關注

- **刷 BMC 韌體是不可逆風險最高的動作之一。** 中途斷電或映像與機型不符，BMC 可能無法開機。這個工具箱的 README 把風險放在最前面，並特別提醒：同一資料夾裡同時放了多個 `.ima`／`.hpm` 映像，靠 `imgname.txt` 指定檔名，很容易刷錯，必須逐次確認檔名與機型對應。
- **工具有新舊兩代並存，說明文件主動指出該用哪一代。** 上層是簡易批次檔（本機 in-band 與 OOB 兩種），較新的是 2026-05-19 的 `Scrip\` 整合工具 v1.00，Windows 與 Linux 各一支，並明確建議優先使用新版。
- **每個子目錄都有自己的 README，並誠實標出限制。** 例如 SDR 壓測腳本不判斷 ipmitool 是否成功、沒有時間戳記，log 會無限增長——這些「用之前該知道的坑」都寫在文件裡。

## 技術重點

### 1. BMC 韌體更新（`BMC\`）
- 核心是 **AMI YAFUFlash**，資料夾內備有 Win64、Win32、Linux x86_64、Linux x86_32 四種平台版本，另有一份 7.01.0120 版本可對照。
- 簡易版 `Updat_BMC_win.bat` 讀 `imgname.txt` 決定映像、依系統位元數挑對應的 `Yafuflash.exe`；`-s` 旗標代表保留既有設定（依名稱判斷涵蓋 IPMI、認證、網路、SSH、KVM、NTP 等設定）。OOB 版 `Updat_BMC_OOB_win.bat <BMC_IP> <帳號> <密碼>` 經網路更新，README 明講**密碼會出現在命令列**，執行期間可能在行程清單中可見。
- 新版 `Scrip\Flash_BMC_Windows.bat` / `Flash_BMC_Linux.sh`：完全相對路徑、不需安裝；提供互動式、帶參數、保留設定（`-s`）、全自動（`-auto`）四種呼叫方式；每次刷機自動產生純文字與 **HTML 視覺化日誌**，並把被刷的映像備份到 `History\` 目錄，事後可追溯刷過什麼。

### 2. FRU 寫入（`FRU\`）
- 流程是三步：用 `uh8l`（Linux）或 `uh8.exe`（DOS／Windows）從 BMC 傾印出文字格式的 FRU 檔 → 用 `frueditl` 以參數修改欄位 → 再用 `uh8l` 寫回 BMC。
- `frueditl` 可修改 Chassis（型別、料號、序號）、Board（製造商、產品名、序號、料號）、Product（製造商、名稱、料號、版本、序號、資產標籤）共十多個欄位，一行指令搭配條碼掃描器，就能在產線上把序號批次寫入；README 也說明小量機器可手動操作。
- `Rule\` 內收有 FRU 寫入規則文件與 ECN 資料，`BIN\` 放有 ipmitool 讀寫 FRU 的指令範例。

### 3. SDR 感測器壓力測試（`SDR_Stress\`）
- **Local**：`sdr_loop.sh`，Linux 本機以 `ipmitool sdr elist` 反覆讀取，每輪間隔約 5 秒，上限 5,000,000 輪，實務上等同持續執行到手動停止；背景執行可用 `nohup`，以 `pkill -f sdr_loop.sh` 停止。
- **Remote**：`SDR_cycle_FIXED_v2.1.bat`，Windows 透過 lanplus 對遠端 BMC 讀取，互動式詢問 BMC IP、帳號、密碼、間隔，並可設定**限時執行**（分鐘／小時／天）；輸出 CLI 與 HTML 日誌，狀態以 `[INFO] [PASS] [FAIL] [WAIT]` 上色。
- 版本沿革很有參考價值：v2.0.0 修正閃退與錯誤處理，v2.1.0 修正「在 CP950（Big5）主控台上 ANSI 色碼導致閃退」，改用 ASCII 分隔線並加入無色備援模式——這是繁體中文 Windows 環境才會踩到的典型坑。
- 疑難排解經驗：若 SDR 偵測結果與實體不符，先換版 ipmitool 再試；2026-05-20 的紀錄是換版後恢復正常。

### 4. AMD AI-NIC POLLARA-1Q400P 自動化（`Flash_for_Lan_card\1Q400P\`）
- `SIT_AINIC_Master_Toolkit.sh` 針對 Ubuntu 24.04.3 LTS 上的 AMD Pensando AI-NIC，把主機設定、環境驗證、系統調校與硬體效能測試整合成單一執行引擎。
- 可由旗標驅動（如 `--mode SUT --type uni-sweep`、`--mode Server --type bi-duration`），適合回歸測試；可調參數包含網卡介面名稱、InfiniBand 裝置、伺服器 IP 與 MTU（預設 9000）。
- 雙通道輸出：終端機 ANSI 即時串流，加上可交付的 HTML 測試報告；路徑全部相對，並有自動 fallback 的記錄目錄。

### 5. BIOS 更新套件（`BIOS\`）
- 目前只有 BIOS_Flash_Package 內的 YAFUFlash 工具與驅動，沒有獨立說明文件，屬於待補文件的區塊。

## 可延伸應用角度

- **影片切角：「刷韌體前的五道防線」**——映像與機型核對、保留設定旗標、備份歷史映像、日誌可追溯、避免密碼出現在命令列。可與既有的 BMC 密碼變更、BMC／BIOS 資訊對齊、FRU 自動寫入等工具介紹串成「BMC 維運」系列。
- **影片切角：「CP950 主控台閃退事件簿」**——用 SDR_cycle 的 v2.0 → v2.1 版本沿革，講一個跨語系 Windows 環境才會遇到的 ANSI 色碼問題與無色備援設計。
- **給接手者的提醒**：此工具箱含大型韌體映像與 Cygwin 版 ipmitool，OOB 操作需要 BMC 帳密，使用時請避免把日誌與命令列紀錄對外散布。
