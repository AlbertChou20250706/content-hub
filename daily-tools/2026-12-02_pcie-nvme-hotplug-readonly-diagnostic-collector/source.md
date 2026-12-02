Debug_session 資料夾裡的 `collect_pcie_hotplug.sh` 是一支 554 行的唯讀 bash 腳本，專門蒐集 Linux 伺服器 PCIe 熱插拔（`pciehp`）與 NVMe SSD 熱插拔異常時的完整診斷資料——從系統/BIOS/BMC、`dmesg`、`lspci` 到目標 port/slot 的原始暫存器（`LnkCap`/`LnkCtl`/`LnkSta`/`SltCap`/`SltCtl`/`SltSta`）全部收集並自動解碼，打包成 `.tar.gz`。資料夾裡還留了 2026-11-10 實際除錯時跑出來的兩份快照當成用法範例，README 明確把這個候選分類為「工具／腳本（附除錯診斷快照）」。

## 為什麼值得關注

伺服器碰到熱插拔異常時，工程師常要跟 EE／廠商對暫存器數值、重現插拔當下的時間線，一般只能靠人工一支指令一支指令慢慢兜，而且除錯過程中稍有不慎就可能動到 slot 的 power/attention 狀態、讓現場失真。這支腳本把「蒐證」這件事封裝成一鍵快照或一次性監看，而且在 README 跟程式碼開頭都明確承諾**純唯讀**——不 rescan、不寫 slot power/attention（唯一例外是 `-d` 開關 pciehp 的 dynamic debug，監看結束會自動關閉），讓第一線工程師可以安心蒐證而不怕把問題現場弄壞。

## 技術重點

讀過 README 與 554 行的 `collect_pcie_hotplug.sh` 後，幾個具體設計：

- **快照模式與 Watch 模式分工明確**：預設跑 8 個階段的靜態快照（系統/BIOS/kernel 設定、dmesg/journal、`lspci`、目標 port/slot 暫存器、下游裝置、NVMe、全機 hotplug port 對照、BMC）；加 `-w` 進入 Watch 模式，會在快照後以可調間隔（預設 0.2 秒）高頻取樣 Presence/Link 狀態寫入 `watch_samples.csv`，狀態真的改變才額外記一筆到 `watch_transitions.log`，同時背景用 `dmesg --follow-new`（或 fallback 用 `-w`）追 kernel log，一命中 `pciehp`/`nvme`/`AER`/`DPC` 關鍵字，就在事件後 +0/+1/+3/+10 秒各補拍一次 `snap_light` 輕量快照，抓插拔當下連續變化的時間線。
- **暫存器自己解碼，不靠 `lspci` 的人類可讀輸出**：`dec_lnkcap`/`dec_lnksta`/`dec_sltcap`/`dec_sltctl`/`dec_sltsta` 等函式直接用 `setpci` 讀 16 進位原始值，自行位移位元解出 speed/width/ASPM/HotPlugCapable/`PDS`（Presence Detect State）等欄位，方便直接對照 PCIe spec 逐 bit 核對，而不是依賴 `lspci -vvv` 既有格式。
- **每個操作都留時間戳與 exit code**：`run()`/`runsh()` 這兩個 wrapper 把每次執行的時間戳、指令本身、完整輸出、exit code 統一寫進對應檔案，方便事後重建完整時間線；`hp_ports_table` 會列出整台機器所有 Hot-Plug Capable 的 port 當對照組（用 `*` 標出目標 port），避免除錯時只盯著一個 port、忽略系統其他槽位的狀態差異。
- **README 本身就是一次真實蒐證的歸檔範例**：附帶的兩個 `.tar.gz`（19 筆與 36 筆紀錄）是 2026-11-10 實際跑出來的快照，一份是基礎快照、一份含事件前後對照，加上整個資料夾的 `.zip` 備份——代表這份素材不只是工具說明，還留了「這支腳本真的被用來解決過一次 PCIe/NVMe 熱插拔問題」的完整軌跡。

## 可延伸應用角度

- 可以跟之前介紹過的唯讀蒐證／風險分層系列（`SIT_Pack_Tool`、`Refish_DMTF`）放在一起做系列對照：那兩支分別處理「測試結果打包時避免洩密」跟「分風險等級的驗證流程」，這支補上「硬體層（PCIe/NVMe link）的唯讀蒐證」這一塊，拼出從韌體/BMC 到作業系統、再到 PCIe link 層的完整蒐證案例地圖。
- 暫存器手動解碼（`setpci` 讀值 + 位移運算還原欄位）這個手法，很適合獨立剪一段「看懂 PCIe Link/Slot 暫存器」的科普短片，對想自學硬體除錯的工程師會很實用。
- Watch 模式「事件觸發後 +0/+1/+3/+10 秒自動補拍」的取樣設計，可以延伸出一段更通用的討論：哪類異常固定間隔取樣就夠，哪類需要事件觸發式取樣才抓得到關鍵瞬間。
