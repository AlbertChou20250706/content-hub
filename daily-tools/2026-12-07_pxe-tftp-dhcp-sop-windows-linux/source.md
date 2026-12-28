# PXE / TFTP / DHCP 全指南（Windows & Linux）— Albert Style v1.1：把網路開機從「碰運氣」變成一張檢核表

這是一份跨 Windows 與 Linux（RHEL）環境的 PXE 網路開機建置與排錯 SOP，把 TFTP 伺服器、DHCP Option 66/67 設定、UEFI 與 Legacy BIOS 的開機檔差異，整理成一份可以照著填、照著勾的操作文件（MIT License）。

## 為什麼值得關注

PXE 開機在 SIT／驗機場景裡是個出了問題最難查的環節之一：DHCP 給了 IP、但 Option 66/67 沒對、或者 UEFI 機器拿到的是 Legacy BIOS 的開機檔，現象都是「卡住不動」，沒有明確錯誤訊息可以查。這份指南的價值不在於介紹某個新工具，而是把 Windows（Tftpd64、Windows Server DHCP、TiB-Server）跟 Linux（`tftp-server`、`dnsmasq`）兩條完全不同的實作路徑，壓進同一套驗證邏輯跟同一張檢核清單，讓不熟悉網路開機的人也能照步驟排除「同網段兩個 DHCP 在搶」「防火牆擋掉高位 UDP 埠」「Option 67 填成完整路徑」這幾個最常見的卡點。

## 技術重點

- **Option 66/67 的最小必要定義講得很乾淨**：Option 66（Boot Server / Next Server）填 TFTP 主機 IP，Option 67（Bootfile Name）只填檔名、不能帶路徑；UEFI 用 `bootx64.efi`，Legacy BIOS 用 `pxelinux.0`（還需搭配 `ldlinux.c32` 與 `pxelinux.cfg/default`）——這組對應關係是所有排錯的起點，文件把它放在最前面而不是埋在後面的設定步驟裡。
- **Windows 側給了 Tftpd64 的具體勾選項**：Current Directory 指向 TFTP 根目錄、Server interfaces 鎖定固定 IP、Settings 裡要勾 PXE compatibility 與 Option negotiation / Bind to address，並附上 `netsh advfirewall` 指令把 `tftpd64.exe` 跟 UDP/69 都加進防火牆例外——這是 Troubleshooting 一節裡「ERR / 0 bytes」最常見成因的直接對應解法。
- **Linux 側提供兩條路徑**：一是 `tftp-server`（`dnf install` + `systemctl enable --now tftp.socket` + `firewall-cmd --add-service=tftp`），二是 `dnsmasq` 一次把 `dhcp-range`、`dhcp-option=66/67`、`enable-tftp`、`tftp-root` 寫進同一份設定檔——後者等於把 DHCP 跟 TFTP 用一支服務收斂掉，適合小型測試網段。
- **驗證手法是雙邊對照**：用 `tcpdump -vvv -n 'port 67 or port 68'` 在 DHCP Offer/ACK 封包裡直接看 `next-server` 跟 `file` 欄位有沒有帶對；再用 `tftp -i <IP> GET bootx64.efi`（Windows）或 `tftp`／`curl tftp://` （RHEL）實際把開機檔抓下來，最後 `sha256sum` 驗完整性——先驗 DHCP 帶的參數、再驗 TFTP 真的能傳檔案，兩步拆開查才不會把兩個獨立故障點混在一起看。
- **檢核清單把六個常見卡點收斂成可勾選的條目**：TFTP 根目錄是否真的有開機檔、Tftpd64 是否綁對 IP 與功能開關、網段內是否真的只有一個 DHCP 在發、防火牆是否放行、客戶端抓檔是否成功、BIOS 模式是否備好 `pxelinux.0` 全套檔案——對應 Troubleshooting 一節列出的「同網段兩個 DHCP」「UEFI 機器給錯開機檔」「Option 67 填成路徑」等實際踩過的坑。

## 可延伸應用角度

- 可以跟先前收錄的 `PXE_TFTP_GUI_Windows.py`（零依賴 Python TFTP 伺服器）搭成一組「工具 + SOP」的組合：先用這份指南講清楚 DHCP Option 66/67 跟 UEFI/BIOS 開機檔的概念，再用那支 GUI 工具示範 Windows 上不裝第三方軟體也能起 TFTP 服務的實作。
- 適合做成一支「網路開機排錯」教學影片，直接照著 Troubleshooting 清單走一次常見故障情境（防火牆擋住、雙 DHCP 衝突、開機檔類型選錯），用 `tcpdump` 實際截圖對照正確與錯誤的封包內容。
- 可與 `SUSE15SPX` 系列的部署文件串起來，補上「從 DHCP／TFTP 服務架設到目標機實際網路開機」這段目前系列裡還沒單獨講過的前置環節。
