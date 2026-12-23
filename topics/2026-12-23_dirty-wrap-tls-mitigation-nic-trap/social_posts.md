# Social Posts｜照抄資安緩解指令，網卡可能就不見了

> 影片發布後 24 小時內用，導流回 YouTube／content-hub。`<影片連結>` 等影片公開後再填。

## YouTube 社群貼文

照抄資安公告的指令，結果網卡不見了？

Linux 漏洞 Dirty Wrap 的攻擊程式已經公開，公告教大家先封鎖 tls 模組。

但是把 Ubuntu 的核心套件拆開來看，NVIDIA ConnectX 的驅動 mlx5_core 也相依 tls。封鎖之後，網卡驅動會跟著載不起來。如果那張網卡就是你遠端連線用的，只能走 BMC 或進機房。

動手前先做三件事：
▸ 用 lsmod 看 tls 有沒有載入、被誰使用
▸ 查 modules.dep，看自己的網卡驅動在不在名單裡
▸ 在名單裡就不要封鎖，把這台排最優先更新核心

▶️ 完整拆解：<影片連結>

💬 你的機房裡有幾台 ConnectX？遇過「照公告做，結果更糟」的狀況嗎？

#Linux #資安 #ConnectX #SIT

## Threads / X（短，≤ 280 字，含 1 個 hook）

照抄資安公告的指令，下一次開機網卡可能就不見了。

Linux 漏洞 Dirty Wrap 的緩解做法是封鎖 tls 模組，但 ConnectX 的驅動 mlx5_core 也相依它。

先查 modules.dep，再決定要不要貼那一行。

🔗 <影片連結>

## LinkedIn（技術向，可長一點，強調專業紀錄）

Dirty Wrap（CVE-2026-145930）的修補在 12 月 14 日釋出，兩天後攻擊程式就公開，當時多數發行版還沒有更新可裝。

各家公告給的緩解做法是封鎖 tls 核心模組，並提醒 bonding 會受影響。把 Ubuntu 22.04 與 24.04 的官方核心套件拆開檢查，可以看到 ConnectX 的 mlx5_core、Chelsio 的 cxgb4、Netronome 的 nfp 也都相依 tls；Intel ice、i40e 與 Broadcom bnxt_en 則沒有。

對伺服器驗證團隊來說，結論很簡單：緩解指令也是一次變更，先盤點、再驗證、才動手。

這次檢查以套件相依與模擬載入為準，還沒有在實機上封鎖測試。

🔗 <影片連結>

## Facebook（較口語，適合帶個人心得）

這次的 Linux 漏洞，最讓人捏把冷汗的不是漏洞本身，是解法。

公告說：把 tls 模組封鎖起來就好。聽起來很安全對吧？結果一查，ConnectX 網卡的驅動也靠它。指令貼下去，下次開機網卡可能就不見了，然後你就準備去機房報到。

別人給的指令，不管是公告寫的還是 AI 給的，都先查過再貼。

🔗 <影片連結>

## Hashtags

#Linux #資安 #ConnectX #SIT #伺服器 #自動化

## 發布檢查

- [ ] 連結已確認可正常開啟
- [ ] 已同步更新 `_log/publish_log.md`
- [ ] 已回填 content-hub 首頁 README 索引表格該筆狀態
