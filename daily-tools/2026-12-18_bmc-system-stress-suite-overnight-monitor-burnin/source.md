BMC_System_Stress_Suite 是一支約 1,865 行的單檔 Bash 腳本，把「用 ipmitool 整夜監看 BMC」與「用 stress-ng 對 CPU／記憶體／I/O／網路加壓」合併成同一個互動式精靈：加壓的同時，背景持續記錄 BMC 的 SDR、感測器、Ping、SEL，跑完自動產出比較報告與 HTML 報告。它解決的是伺服器燒機（burn-in）測試裡最常見的分裂——壓力在一個終端機跑、BMC 觀察在另一個終端機看，事後兩邊的時間軸對不起來。

## 為什麼值得關注

伺服器整夜燒機真正想回答的問題是：「系統滿載時，BMC 有沒有異常？」只跑 stress-ng 只能知道 OS 沒當機，看不到溫度、風扇、電壓有沒有在高負載下越界、BMC 有沒有失聯、SEL 有沒有冒出新事件。反過來只看 BMC，又沒有負載，什麼都測不出來。這支腳本把兩者綁在同一個時間軸與同一份日誌裡，隔天早上只要打開一份報告就能對照「哪個時間點負載開始、哪個時間點感測器開始異常」。

這個資料夾同時保留了合併前的兩支來源腳本（`BMC_Combination_Stress_Test.sh` v1.0.0 約 1,386 行、`stress_workload_ENGLISH.sh` v5.2 約 872 行），可以直接看出「兩支獨立工具如何合併成一支」的演進。

## 技術重點

以下內容讀過 README、`MD/README.md` 與主程式 `BMC_System_Stress_Suite.sh` 後整理：

- **三種模式共用一套精靈**：BMC Monitor Only、System Stress Only、Combined（建議）。精靈十個步驟依序是選模式、設定 BMC 連線、設定各監控間隔、選擇／停用 BMC 模組、設定壓力類型與 worker 數、設定時間、檢視摘要、確認啟動、進度條監看、自動產生報告。沒有啟用的模式，對應的設定步驟會被略過。
- **以背景 worker 並行**：主程式裡有四個監控 worker（`worker_sdr_reading`、`worker_sensor_monitor`、`worker_ping_monitor`、`worker_sel_check`）加一個 `worker_system_stress`，都吃同一個結束時間戳記 `end_time`，用 `while [ "$(date +%s)" -lt "$end_time" ]` 控制生命週期。預設間隔：SDR 60 秒、感測器 120 秒、Ping 1 秒、SEL 300 秒。
- **SEL 監控用「筆數差」偵測新事件**：先用 `sel info` 記下初始筆數，之後每個週期比對，筆數增加就用 `sel list last N` 只撈出新增的那幾筆並記為 WARN；另外讀取 SEL 使用率，超過 80% 會標 CRIT，提醒該清理。這比每次整份 SEL 倒出來肉眼比對實用得多。
- **壓力類型可單選或全開**：CPU（`--cpu N --cpu-method all`）、記憶體（`--vm N --vm-bytes P%`，10–90%）、I/O、網路（UDP），各 1–16 個 worker。
- **優雅中止與收尾**：`trap trap_handler INT TERM HUP`，`Ctrl+C` 會先清理所有背景 worker，再補產比較報告，中途停掉也不會留下沒有結論的一堆散檔。
- **比較報告的判定邏輯**：SDR 取第一個週期與最後一個週期的快照並排；SEL 統計測試期間新增事件的週期數（0 為 PASS，否則 WARN）；整體判定則是掃主日誌，只要出現 `[FAIL]`、`[ERROR]` 或 `[CRIT]` 任一標籤，整體結果就是 FAIL。
- **旗標與參數集中在檔案開頭**：`FLAG_ENABLE_SDR`、`FLAG_ENABLE_SENSOR`、`FLAG_ENABLE_PING`、`FLAG_ENABLE_SEL`、`FLAG_ENABLE_HTML_LOG`、`FLAG_ENABLE_COMPARISON` 等可以直接開關模組；預設 8 小時，ipmitool 介面預設 `lanplus`。
- **日誌分眾**：CLI 用 PASS／FAIL／INFO／WARN／CRIT／ERROR／SKIP 彩色標籤，同一份訊息同步寫成 HTML 報告，另有 SDR、SEL 等分項日誌檔。

### 讀程式碼時看到的細節（適合當作誠實的觀察，不是缺點批判）

- SDR worker 判斷「異常感測器」的方式是對整份 `sdr list` 輸出做 `grep -ci "cr\|nr\|ns\|na"`，這是不分欄位的子字串比對，感測器名稱或狀態欄裡只要含有 `na` 等片段就會被算進去，所以它更像「提醒你去看一下」的粗篩，而不是精準的閾值判定。
- 系統加壓的 PASS 判定是在加壓日誌裡找 `completed` 字樣，找不到時只標 INFO、不判 FAIL，也就是說「加壓有沒有真的跑滿」要靠看日誌確認，整體 PASS／FAIL 主要反映的是 BMC 這一側的異常。
- `MD/README.md` 的預設參數範例直接寫了預設帳密，實際使用時應改成執行時輸入，日誌也不宜對外散布（主資料夾 README 本身也有這個提醒）。
- 腳本註解混用英文與日文，來源標示為 *Internal Use Only*，作者標註 Albert.Chou 與 Claude AI Assistant 共同設計，版本 v1.0.0（2026-05-15）。

## 可延伸應用角度

- **影片主軸**：「為什麼燒機測試要把 BMC 監控跟加壓綁在一起」——用一夜的時間軸說明單看 OS 壓力測試會漏掉哪些硬體層訊號，再示範精靈的十個步驟。適合接在已發布的 SIT 測試框架、Cycle／FIO 整夜編排器那幾篇之後，形成「從開機循環、儲存壓力、到 BMC 健康度」的燒機系列。
- **短篇切角**：用 SEL 筆數差偵測新事件、與 SDR 首尾快照對照這兩個小設計，講「如何讓長時間監控的結果在隔天早上一眼看得懂」。
- **合併重構的故事**：兩支獨立腳本（1,386 行＋872 行）合併成一支（1,865 行）的取捨，可以做成「個人工具如何長成整合版」的案例。
- **風險提醒段落**：加壓會讓 CPU、記憶體、磁碟滿載，不要在正式服務主機上跑；這點值得在影片裡明確講。
