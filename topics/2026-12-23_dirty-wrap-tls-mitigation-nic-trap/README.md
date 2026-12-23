# 照抄資安緩解指令，網卡可能就不見了：Linux Dirty Wrap 漏洞的盤點與處置

> 踩坑紀錄／教學 SOP：封鎖 `tls` 模組能擋住 Dirty Wrap，但 ConnectX 網卡驅動也相依它。先盤點，再動手。

| 項目 | 內容 |
|---|---|
| 日期 | 2026-12-23 |
| 分類 | 踩坑紀錄 |
| 狀態 | 草稿（影片已製作，待上架） |
| YouTube | |
| NotebookLM | |

## 背景

Dirty Wrap（CVE-2026-145930）是 Linux 核心 kTLS 模組的本機提權漏洞，一般帳號就可能取得 root。攻擊程式在 2026-12-16 公開，當時多數發行版還沒有更新可裝，所以各家公告都先給了「封鎖 `tls` 模組」的緩解做法。

問題是，公告只提到 `bonding`（網卡綁定）會受影響。伺服器驗證環境常見的 ConnectX 網卡會不會也中？這篇就是去查這件事。

## 做了什麼

1. **查證漏洞與修補狀態**：讀 Ubuntu、AlmaLinux、Red Hat 原廠公告，並記下哪些只有第三方來源。
2. **拆開 Ubuntu 官方核心套件**：檢查 22.04（`5.15.0-208`）與 24.04（`6.8.0-155`）每個模組的相依欄位，列出所有相依 `tls` 的驅動。
3. **用 `modprobe --show-depends` 模擬載入**（22.04 套件，不真的載入），比較三種設定的結果。
4. **對照 CentOS Stream 9／10 的核心設定**，推論 RHEL 系列的情況。

## 關鍵發現／重點

- **`mlx5_core`（ConnectX）也相依 `tls`**，另外還有 `cxgb4`（Chelsio）與 `nfp`（Netronome）。Intel `ice`／`i40e` 與 Broadcom `bnxt_en` 沒有這個相依。
- **`blacklist tls` 擋不住**：別的模組相依它時還是會帶進來。
- **`install tls /bin/false` 擋得住，但網卡驅動也跟著載不起來**。如果那張網卡就是遠端連線用的，只能走 BMC 或進機房。
- **Red Hat 用的 `/bin/true` 會讓指令看起來成功**，要用 `lsmod | grep -w tls` 確認，不要看有沒有報錯。
- 可以複用的原則：**別人給的緩解指令，也要當成一次變更，先驗證再動手。**

### 還沒驗證的部分

- 沒有在實機上封鎖過 `tls`；結果來自套件相依檢查與模擬載入。
- RHEL 系列是從核心設定推論；RHEL 8 與 MLNX_OFED 版驅動沒有查。

## 盤點指令（只讀取，不改設定）

```bash
# kTLS 是模組 (m) 還是內建 (y)；內建就無法用封鎖模組的方式緩解
uname -r; grep -E '^CONFIG_TLS(_DEVICE)?=' /boot/config-$(uname -r)

# tls 是否已載入、被誰使用
lsmod | grep -w '^tls'

# 這台有哪些驅動相依 tls；看到自己的網卡驅動就先停手
grep -E ':.*/tls\.ko' /lib/modules/$(uname -r)/modules.dep | cut -d: -f1
```

## 依情況處置

| 情況 | 建議 |
|---|---|
| 已有修補版 | 更新核心 → **重開機** → `uname -r` 確認 |
| 沒有修補版，也沒用到 bonding／ConnectX／kTLS | 封鎖 `tls`，更新後記得移除設定 |
| 沒有修補版，但有用到 | **不要封鎖**；限制登入、不跑來路不明的容器，排最優先更新 |
| 懷疑已被入侵 | 先保全記憶體與 Log，再重開機 |

各發行版的修補狀態與完整查證說明，見 [`notebooklm_sources/DIRTY_WRAP_SOURCE.md`](notebooklm_sources/DIRTY_WRAP_SOURCE.md)。

## 行動項（若有後續待辦）

- [ ] 影片上架後回填 YouTube 連結、根目錄索引狀態與 `_log/publish_log.md`
- [ ] 在 RHEL 9 實機跑一次盤點指令，確認 `mlx5_core` 的相依
- [ ] 查到 RHEL 9 主線的 RHSA 後補上版號

## 延伸資源

- 新聞候選原稿：[`trending-tech/2026-12-23_dirty-wrap-linux-ktls-root/source.md`](../../trending-tech/2026-12-23_dirty-wrap-linux-ktls-root/source.md)
- 相關前作：[E800／E835 RDMA 驅動安裝工具](../../daily-tools/2026-09-22_e800-e835-rdma-driver-setup-toolkit/source.md)、[PXE／TFTP／DHCP SOP](../../daily-tools/2026-12-07_pxe-tftp-dhcp-sop-windows-linux/source.md)
- 原廠公告：[Ubuntu](https://ubuntu.com/security/CVE-2026-145930)、[AlmaLinux](https://almalinux.org/blog/2026-12-17-dirtywrap-cve-2026-145930/)、[Red Hat RHSB-2026-024](https://access.redhat.com/security/vulnerabilities/RHSB-2026-024)

---
*此篇為 [content-hub](../../README.md) 系列紀錄之一。*
