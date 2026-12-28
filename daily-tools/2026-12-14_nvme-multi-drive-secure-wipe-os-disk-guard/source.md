# NVMe Multi-Drive Secure Wipe Tool：多顆 NVMe 並存時，自動鎖死 OS 碟、只清其他碟的互動式安全清除腳本

`nvme_wipe.sh`（v1.1.0）是一支單檔 Bash 工具，用來在驗證機台上清除「非系統碟」的 NVMe SSD。它要解的痛點很具體：機台插了好幾顆 NVMe，`nvme0`、`nvme1`、`nvme2` 的編號會在重開機後漂移，昨天的 `nvme1` 今天可能就是 OS 碟。憑記憶或代號下 `nvme format`，一次手滑就是整台系統重裝。

## 為什麼值得關注

做 FIO、Cycle、壓力測試前，SIT 工程師常需要把資料碟還原成乾淨狀態。手動流程通常是 `lsblk` 看一眼、`nvme list` 對序號、再逐顆下指令。這個流程的風險全在「人」身上：認錯碟、漏掉 swap 所在碟、忘記某顆還掛著。這支腳本把這些檢查寫進程式，而不是靠操作者記得。

## 技術重點

**1. OS 碟保護：用實際掛載狀態反查，而不是用代號猜。**
啟動時先掃 `findmnt -rn -o SOURCE`（涵蓋 `/`、`/boot`、`/boot/efi`、btrfs 子卷）與 `swapon --show=NAME`，再用 `lsblk -no pkname` 把分割區反查回父層實體磁碟（例如 `nvme1n1p2` → `nvme1n1`），全部放進 `PROTECTED` 關聯陣列。若一顆 OS 碟都辨識不出來，腳本直接中止，不會「找不到就當作都能清」。v1.1.0 另外過濾掉 Ubuntu snap 產生的 `/dev/loop*`，避免它們汙染保護清單。

**2. 候選清單以序號為準。**
排除保護碟後，只列出 `nvme*` 且類型為 disk 的裝置，同時顯示容量、型號、Serial Number；`lsblk` 取不到序號時改用 `nvme id-ctrl` 補。因為代號會漂移，序號才是人工核對的依據。

**3. 動手前的多層確認。**
選目標（編號、逗號分隔或 `all`）→ 選方式 → 列出最終清單 → 必須逐字輸入 `ERASE` → 可調秒數倒數（`--countdown N`，預設 10 秒，Ctrl+C 可中止）。每顆碟在真正執行前，`_safety_recheck` 會再確認一次它不在保護清單、且沒有任何掛載中的分割區。`--dry-run` 只印計畫、不寫任何東西。

**4. 六種清除方式，涵蓋從「秒清分割表」到「合規等級」。**
- 1：`nvme format --ses=1`（Secure Erase）
- 2：`nvme format --ses=2`（Crypto Erase，銷毀加密金鑰）
- 3：`nvme sanitize --sanact=2`（Block Erase，背景執行）
- 4：`nvme sanitize --sanact=4`（Crypto Sanitize，需韌體支援）
- 5：`blkdiscard --force`（只做 TRIM，最不徹底）
- 6：`wipefs -a`（v1.1.0 新增，只清分割表與檔案系統簽章，為 FIO 前置準備而設）

Sanitize 是背景作業，腳本會輪詢 `nvme sanitize-log` 的 SSTAT／SPROG，等到進度完成才處理下一顆，不會在尚未完成時就回報成功。

**5. 清除後收尾與驗證。**
成功後補跑 `wipefs -a`、`sgdisk --zap-all`（若已安裝）、`partprobe`（或 `blockdev --rereadpt`）與 `udevadm settle`，讓核心看到的分割表與磁碟實際狀態一致；最後 `verify` 檢查目標碟是否還有殘留分割區，有就警告人工複查。

**6. 三份同步記錄。**
每則訊息同時輸出彩色 CLI、純文字 log、深色主題 HTML 報告（五級 ERROR／CRIT／PASS／INFO／WARN），用 `\033` 具名色碼，在 Serial Console 與舊版 SSH 上也能正常顯示。log 與 HTML 各保留最新 20 筆，透過 `trap cleanup EXIT` 在離開時自動輪替。路徑全部以腳本自身位置為基準，不依賴絕對路徑。

## 值得誠實指出的細節

- Sanitize（方式 3、4）是對「控制器」（如 `/dev/nvme0`）下指令，作用範圍是整個控制器，而保護檢查是以 namespace 為單位。若一顆控制器底下有多個 namespace，操作者要自己確認範圍。這是看原始碼才會注意到的地方，適合在影片中當作「為什麼還是要先 dry-run 與核對序號」的實例。
- README 的版本表仍寫 v1.0.0，而腳本內已是 1.1.0，文件與腳本有輕微不同步。

## 可延伸的影片角度

1. **「怎麼防止手滑清掉 OS 碟」**：以 findmnt + swapon + pkname 反查父碟為主軸，示範防呆設計，不用先講 NVMe 規格。
2. **「六種清除方式怎麼選」**：Format、Sanitize、TRIM、wipefs 的速度與徹底度對照，搭配「FIO 前只需要 wipefs」的實務判斷。
3. **搭配既有系列**：可接在 FIO、Cycles 類測試工具的「測前環境準備」單元，作為前置步驟。
