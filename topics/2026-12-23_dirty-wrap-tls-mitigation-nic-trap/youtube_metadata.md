# YouTube Metadata｜照抄資安緩解指令，網卡可能就不見了

## 標題（實際發布用，≤ 100 字元）

照抄資安緩解指令，網卡可能就不見了！Linux Dirty Wrap 漏洞（CVE-2026-145930）實戰拆解

## 說明欄（Description）

```text
Linux 核心漏洞 Dirty Wrap（CVE-2026-145930）讓一般帳號就能取得 root，攻擊程式已公開。公告教你封鎖 tls 模組，但是在 Ubuntu 上，NVIDIA ConnectX 網卡的驅動也相依它，照抄指令，網卡可能就跟著不見了。

🔍 本集重點
✅ blacklist 擋不住：別的模組相依 tls 時，還是會把它帶進來
✅ install tls /bin/false 擋得住，但 mlx5_core（ConnectX）與 bonding 也會載不起來
✅ 動手前先跑三個唯讀指令，確認自己的網卡驅動有沒有相依 tls
✅ 有修補版就更新核心並重開機；用到 ConnectX 或 bonding 的主機不要封鎖，排最優先更新

⏱️ 章節
00:00 照抄指令，網卡可能就不見了
00:26 Dirty Wrap 是什麼
01:16 為什麼硬碟檢查看不出來
02:08 8 年沒人發現，AI 稽核找到了
02:54 第一個坑：blacklist 擋不住
03:14 第二個坑：網卡驅動一起倒
04:18 RHEL 系列要注意什麼
04:50 第一步：先盤點，三個唯讀指令
05:21 第二步：依情況處理
06:24 做伺服器驗證的人，還有三件事
06:51 別人給的指令，也是一種變更

🖥️ 盤點指令（只讀取，不改設定）
uname -r; grep -E '^CONFIG_TLS(_DEVICE)?=' /boot/config-$(uname -r)
lsmod | grep -w '^tls'
grep -E ':.*/tls\.ko' /lib/modules/$(uname -r)/modules.dep | cut -d: -f1

🔗 完整技術紀錄與對照表：https://github.com/AlbertChou20250706/content-hub/tree/main/topics/2026-12-23_dirty-wrap-tls-mitigation-nic-trap
🔗 作品集：https://albertchou20250706.github.io/Albert-Pyahaw/

📌 查證說明
修補進度截至 2026-12-23，請以原廠公告為準。驅動相依以 Ubuntu 22.04／24.04 官方核心套件檢查，並用 modprobe 模擬載入，沒有在實機上封鎖測試；RHEL 系列為依核心設定推論。
本片只談防護，不提供攻擊程式。旁白為 AI 合成語音。

#Linux #資安 #ConnectX #SIT
```

## 時間戳章節（Chapters）

00:00 照抄指令，網卡可能就不見了
00:26 Dirty Wrap 是什麼
01:16 為什麼硬碟檢查看不出來
02:08 8 年沒人發現，AI 稽核找到了
02:54 第一個坑：blacklist 擋不住
03:14 第二個坑：網卡驅動一起倒
04:18 RHEL 系列要注意什麼
04:50 第一步：先盤點，三個唯讀指令
05:21 第二步：依情況處理
06:24 做伺服器驗證的人，還有三件事
06:51 別人給的指令，也是一種變更

## 標籤（Tags，逗號分隔，≤ 500 字元）

Linux, Dirty Wrap, CVE-2026-145930, kTLS, 資安, 漏洞, 提權, ConnectX, mlx5_core, Mellanox, bonding, modprobe, Ubuntu, RHEL, 伺服器, SIT, 系統整合測試, 核心更新

## 分類（Category）

Science & Technology

## 縮圖文字（Thumbnail Text，≤ 6 字為佳）

網卡不見了？

## 播放清單

由 `yt-auto-publish` 發布時自動加入既有清單

## 卡片／結束畫面（Cards / End Screen）

- 卡片：
- 結束畫面推薦影片：

## SEO 關鍵字檢查

- [x] 標題含核心關鍵字
- [x] 說明欄前兩行含核心關鍵字
- [x] 標籤涵蓋同義詞／相關搜尋詞
