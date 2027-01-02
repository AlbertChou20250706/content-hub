# Publish Log

> 每次發布（YouTube 上架、social post 發出）都在此追加一筆，作為 content-hub 的發布歷史紀錄。

| 日期 | 主題 | 動作 | 連結 | 備註 |
|---|---|---|---|---|
| 2026-08-11 | 三步驟搞定伺服器電壓量測：DSOX4024G 示波器接線與存檔實戰教學 | content-hub 主題頁建立並回填 | https://youtu.be/nFGo77bOH-w | YouTube 影片實際發布於 2026-08-04；本篇為 content-hub 首輪內容，反向回填 |
| 2026-08-12 | ChouAP.Cloud 上雲 SOP：把專案從本機搬成 GitHub + Claude Code Cloud 工作流 | content-hub 主題頁建立 | topics/2026-08-12_chouap-cloud-migration-sop/README.md | GitHub 文字紀錄先行發布；YouTube 影片與 social post 待錄製、待發 |
| 2026-08-13 | ChouAP.Cloud 上雲 SOP：把專案從本機搬成 GitHub + Claude Code Cloud 工作流 | YouTube 上架，主題索引與系列集數表回填 | https://www.youtube.com/watch?v=L16n_oDjXwQ | 狀態由草稿改為已發布；同步更新根目錄 README 與 series/claude-code-cloud-dev/README.md |
| 2026-08-27 | AI 股市週報自動化：GitHub Actions 觸發 + Claude 生成 + LINE 群組推播規劃 | content-hub 主題頁建立 | topics/2026-08-27_ai-stock-weekly-report-line-bot/README.md | GitHub 文字紀錄先行建立；目前為技術規劃階段，尚未開始實作，YouTube 影片與 social post 待發布 |
| 2026-09-16 | YouTube 影片排程自動發布系統：GitHub Actions 批次清空佇列 + LINE 通知規劃 | content-hub 主題頁建立 | topics/2026-09-16_youtube-auto-publish-scheduler/README.md | 使用者提供技術規格書（v1.2）全文存入 notebooklm_sources；GitHub 文字紀錄先行建立，實作程式碼待另開獨立 repo，尚未開始工程實作，YouTube 影片與 social post 待發布 |
| 2026-09-16 | YouTube 影片排程自動發布系統：GitHub Actions 批次清空佇列 + LINE 通知規劃 | 獨立自動化 repo 實作完成並端對端驗證成功 | `yt-auto-publish`（私有 repo） | 新開 `yt-auto-publish`（Private）完成 v1.0 骨架實作；Google Cloud OAuth（含新版 Google Auth Platform 品牌/授權網域設定）、LINE Messaging API（沿用既有 ChouAP.Cloud Bot）、6 組 GitHub Secrets 全部設定完成；用 2 支真實影片（長影音＋短影音）跑 `workflow_dispatch` 實測成功，並補強 git push 穩健性（rebase 再 push，避免排程重疊/重跑衝突）；主題頁回填踩坑紀錄；YouTube 教學影片與 social post 仍待發布，狀態維持草稿 |
| 2026-09-17 | YouTube 影片排程自動發布系統：GitHub Actions 批次清空佇列 + LINE 通知規劃 | 排程頻率調整（`yt-auto-publish` v1.1） | `yt-auto-publish`（私有 repo） | 真實排程觸發（4 個時段）跑了一輪後，發現佇列為空的時段一樣會發 LINE 通知，一天最多耗掉 4 則免費額度，且與另外 3 個自動化共用同一組 Token／每月 200 則額度；因批次清空設計本身已保證不漏發，改為每日僅 02:00 觸發一次，降低通知消耗；主題頁排程總覽表與踩坑紀錄同步更新，舊 4 時段對照表收合保留供歷史查閱 |
| 2026-09-19 | YouTube 影片排程自動發布系統：GitHub Actions 批次清空佇列 + LINE 通知規劃 | 發布節奏調整（`yt-auto-publish` v1.2） | `yt-auto-publish`（私有 repo） | 「批次清空佇列」改回「每次觸發最多成功發布 1 支」（`config.MAX_PUBLISHES_PER_RUN`），佇列累積再多也是一天發 1 支、依序留到之後幾天；失敗項目不計入上限、繼續嘗試下一支；LINE 通知新增「還剩幾支排隊中」附註；已用模擬 10 支佇列的隔離測試驗證（1 支成功、9 支留待下次）；主題頁「做了什麼」「關鍵發現」「踩坑紀錄」「行動項」同步更新 |
| 2026-09-21 | YouTube 影片排程自動發布系統：GitHub Actions 批次清空佇列 + LINE 通知規劃 | 發布目的地調整（`yt-auto-publish` GitHub Secret） | `yt-auto-publish`（私有 repo） | `YT_PUBLISHED_PLAYLIST_ID` 從內部專用的「YT-AutoPublish 已發布紀錄」改指向頻道既有的真實內容分類播放清單「硬體除錯實戰｜工程師的職場溝通指南」，發布後影片直接進真實內容清單，省去手動再搬一次；純 Secret 值調整，未動程式碼、未動版本號；主題頁「關鍵發現」「行動項」同步更新 |
| 2026-09-21 | 技術轉唱歌／音樂：獨立子品牌線規劃（暫定名稱，全新獨立 repo） | content-hub 主題頁建立 | topics/2026-09-21_tech-to-music-subbrand/README.md | 討論確認「技術轉音樂」內容線要跟現有技術系列完全分開，開全新獨立 repo（品牌區隔考量，非保密需求，跟 `yt-auto-publish` 拉出獨立 repo 的原因不同）；子品牌名稱、新 repo 屬性、AI 作曲工具選型、pilot 內容皆待使用者拍板，目前僅為規劃階段，尚未建立新 repo |
| 2026-09-22 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 子品牌名稱與 repo 屬性拍板；發現 Udio 已停用下載匯出功能 | topics/2026-09-21_tech-to-music-subbrand/README.md | 子品牌正式定名 **ChouAP Tunes**，新 repo 決定 Private 起手、之後轉 Public；查證發現 Udio 於 2025-10-30 與 UMG 和解後停用所有下載匯出功能（現為串流限定封閉花園），無法用於本產線，AI 作曲工具選型改為只採用 Suno；嘗試用本 session 建立 `chouap-tunes` repo 失敗（GitHub App 僅授權 content-hub、無帳號層級建立新 repo 權限），已在主題頁「行動項」記錄手動建立步驟，待使用者建立後回填連結；主題頁標題、索引表格同步更新 |
| 2026-09-23 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第一支 pilot 產出中；Suno Pro Plan 訂閱完成 | topics/2026-09-21_tech-to-music-subbrand/README.md | 選定 DSOX4024G 三步驟電壓量測（已發布技術影片）當第一支 pilot，寫了兩版歌詞（洗腦上口版、放慢節奏品味人生酸甜苦辣版），持續調整 Style 抓感覺中；查證 Suno 下載政策於 2026-09-03 起改配額制（免費終身 7 次、Pro 每月 20 次、Premier 每月 60 次），回溯適用；使用者已直接訂閱 **Suno Pro Plan（月繳）**，跳過原訂「先免費驗證再升級」順序，帳號畫面第一手確認 2,500 credits／月、20 次下載／月，並發現 WAV 高音質下載為 Pro 專屬功能；`chouap-tunes` repo README 補上未來工作流交接位置（本機 Google 雲端硬碟路徑，供之後交給 Gemini CLI／Agy_Antigravity 執行） |
| 2026-09-23 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第一支 pilot「接地永遠在通電之前」達標，母帶下載完成 | `chouap-tunes`（私有 repo）：`pilots/dsox4024g.md` | 歌詞經三輪修訂（洗腦上口版 → 放慢節奏品味人生版 → 激昂副歌＋低沉明亮＋押韻版），主歌用 -ian 韻、副歌切 -ang 開口韻製造情緒張力，主副歌另用 weak-beat／strong-downbeat 標記做節奏對比，效果達標；已用 Pro 額度下載 WAV 母帶，存放於使用者 Google 雲端硬碟 `YouTube工作流\音樂題材\母帶\DSOX4024G_接地永遠在通電之前\`（本機路徑，Claude 無法存取）；完整歌詞與 Style 參數記錄於 `chouap-tunes/pilots/dsox4024g.md`，供後續同系列歌曲沿用；主題頁行動項與待決策事項同步更新 |
| 2026-09-24 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 建立 pilots 總索引；第二支 pilot「雲端浪人」達標 | `chouap-tunes`（私有 repo）：`pilots/README.md` | `chouap-tunes` 新增 `pilots/README.md` 總索引表，支援多曲風擴充與未來 Gemini CLI 讀取工作流狀態，第一支 pilot 改編號為 `001-dsox4024g.md`；第二支 pilot 曲風拍板為 Pop Rock／沙啞渾厚磁性煙嗓男聲，來源技術內容確定為「ChouAP.Cloud 上雲 SOP」，主題扣緊「自由、不依賴單一台電腦」敘事，歌詞主歌押 -ai 韻、副歌切 -ou 韻扣緊「自由」；歌名定案「**雲端浪人**」，母帶已產出且效果達標，存放於使用者 Google 雲端硬碟 `YouTube工作流\音樂題材\母帶\上雲 SOP 不依賴單一台電腦_雲端浪人\`（本機路徑，Claude 無法存取）；完整歌詞記錄於 `chouap-tunes/pilots/002-pop-rock-smoky-voice.md`；主題頁行動項同步更新 |
| 2026-09-24 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第三支 pilot「沉默答案」達標，人聲經多輪調整定案 | `chouap-tunes`（私有 repo）：`pilots/003-emo-smoky-female-voice.md` | 來源技術內容為「YouTube 影片排程自動發布系統」，把 `yt-auto-publish` 開發過程的系統「靜默背叛」細節（OAuth 7 天靜默失效、配額用盡靜默跳過、60 天未動被停用）包成感情破裂敘事，曲風 Emotional／Emo Pop Rock；人聲經 6 輪調整（磁性煙嗓女聲→男聲→調 BPM 修正節奏過急→拿掉煙嗓改渾厚→男聲加 mature/sensual→換回女聲再加強），最終定案**深度成熟、感性、煙嗓的磁性女聲（alto 音域）**才達標；心得：「Emo」關鍵字易被導向偏快節奏，需明確標 BPM 與 unhurried；人聲成熟度用 alto（音域詞）比 mature（形容詞）更精準；歌名定案「**沉默答案**」，母帶存放於使用者 Google 雲端硬碟 `YouTube工作流\音樂題材\母帶\OAuth七天靜默失效配額用盡靜默跳過60天沒動靜就被停用_沉默答案\`（本機路徑，Claude 無法存取）；完整調整歷程記錄於 `chouap-tunes/pilots/003-emo-smoky-female-voice.md`；主題頁行動項同步更新 |
| 2026-09-29 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 字幕產線確定：本機 Demucs+Whisper，發現實際演唱結構差異 | `chouap-tunes`（私有 repo）：`pilots/001-dsox4024g.md` | CapCut 自動歌詞每月僅 5 次額度、YouTube 自動字幕因唱歌＋中英混雜技術詞辨識信心不足未能生成，兩條路都碰壁後改採**本機 Demucs 人聲分離 + Whisper 辨識**，免費無限次；公司電腦（Intel 內顯、CPU 版）與家用電腦（RTX 30 系列、GPU 版）分工，腳本與輸出共用 Google 雲端硬碟 `音樂工作流\工作流` 資料夾；用這套管線校對 001「接地永遠在通電之前」時發現**實際演唱完全沒有 Bridge**，副歌唱了 4 次取代 Bridge，剪輯排列建議表依實際結構修正；同步發現 Whisper 對純前奏無人聲區段會產生幻覺文字（誤植「作詞作曲李宗盛」），需人工核對刪除；`pilots/README.md` 字幕工具排序更新為 Demucs+Whisper 正式採用 |
| 2026-10-01 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 1 首《不變的信仰》公開上架（原名《接地永遠在通電之前》，使用者已在 Studio 正式改名；DSOX4024G 三步驟電壓量測改編） | https://youtu.be/QEev8sRgyYM | 發布日期依使用者 2026-10-05 的 Studio 截圖；排程紀錄的公開時間是 2026-09-30 14:06，兩者有差異，以 Studio 顯示為準；使用者 2026-10-05 確認已改名；2026-11-04 更正連結：原記錄的影片已不存在，改為頻道上現行的這支 |
| 2026-10-02 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 2 首《雲端浪人》（ChouAP.Cloud 上雲 SOP 改編）公開上架 | https://youtu.be/ytEme2XeDOg | 發布日期依使用者 2026-10-05 的 Studio 截圖；使用者確認已公開 |
| 2026-10-03 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 3 首《沉默答案》（YouTube 影片排程自動發布系統改編）公開上架 | https://youtu.be/OzsA87qcJgM | 發布日期依使用者 2026-10-05 的 Studio 截圖；使用者確認已公開 |
| 2026-10-04 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 4 首《零時差》（NTP 校時搶救紀錄）公開上架 | https://youtu.be/Dx-nwftZu7s | 第一支走完「兩階段」發布流程的歌：10/3 先上傳到私人驗證播放清單，Albert 在 Studio 人工確認字幕與開場留言，標記 `approved` 後，10/4 的排程自動轉為公開並加進「ChouAP Tunes｜全部歌曲」。方針：確認階段可以一次送多首，公開則約每 3 天只發 1 首（含 60 小時的最小間隔保險）；自動化程式放在 Private repo `yt-auto-publish`，這裡只留紀錄 |
| 2026-10-05 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 5 到 8 首完成製作並核准，進入每 48 小時公開 1 首的佇列；新增互動分析日報（程式碼就位，待設定 Secret）；公開紀錄移除指向私有 repo 的連結 | topics/2026-09-21_tech-to-music-subbrand/README.md | 預計台灣時間 10/6、10/8、10/10、10/12 凌晨依序公開；各首公開後才回填歌名與連結（公開前不寫歌名）。第 1 到 4 首的發布日期與公開連結都已補上（上面三筆與 10/4 那筆） |
| 2026-10-05 | YouTube 影片排程自動發布系統：GitHub Actions 批次清空佇列 + LINE 通知規劃 | 上傳影片慣例調整：進佇列不再限定 Unlisted | `yt-auto-publish`（私有 repo） | 原本要求新影片進佇列前先設為 Unlisted，是為了方便上傳後先把連結分享給朋友預覽影片成品意見；此需求已確認不存在，改為 Unlisted 或 Private 皆可（唯一不能是 Public）——`videos.update` 整包讀出 `status` 再送回、`playlistItems.insert` 在轉 Public 之後才執行，兩種原始狀態皆不影響自動化；純文件澄清，未動程式碼、未動版本號；`yt-auto-publish/README.md`（commit 76b5ebc）與本 repo 主題頁「行動項」「踩坑紀錄」同步更新 |
| 2026-10-05 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 新增互動分析日報（`yt-auto-publish` 第三條獨立經路） | `yt-auto-publish`（私有 repo） | 新增每日 07:00（台灣時間）觸發的獨立 workflow：收集展示播放清單各首歌的觀看／讚／留言數與前一日差異，`anthropics/claude-code-action@v1`（走 `CLAUDE_CODE_OAUTH_TOKEN`，吃 Claude 訂閱用量、非按量計費 API）生成分析與建議，LINE 發精簡摘要、Gmail（SMTP 應用程式密碼）寄完整報告；資料蒐集全面失敗時誠實記錄 `.FAILED.json`，不拿前一天數字冒充；已在隔離 venv 用模擬資料驗證三種情境（首次執行、差異計算、全面失敗）。**後續更新**：Secret 已設定、workflow 已手動執行數次驗證（第一次由排程觸發預計 10/6 台灣時間 07:00），另一 session 修了 git 認證問題並加上提示注入防護，也把 Gmail 從純文字改成 HTML 排版（詳見 `yt-auto-publish` README v1.14～v1.17）|
| 2026-10-06 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 5 首《定格》（kdump 當機傾印設定改編）公開上架 | https://youtu.be/GLoklsqXHNk | 第一支照「每 48 小時公開 1 首」節奏、由排程自動公開的歌：原定台灣時間 02:30，因 GitHub 排程延遲，實際 08:13 才轉為公開並加進「ChouAP Tunes｜全部歌曲」；開場留言由程式自動貼上，使用者在 Studio 手動釘選（API 無法釘選）。下一首（第 6 首）預計 10/8 凌晨 |
| 2026-10-07 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 兩個頻道的新風格定案，YT日報與 ChouAP Tunes 的報告一併換上 | `CLAUDE.md`「品牌風格」；`yt-auto-publish`、`yt-daily-report`、`chouap-tunes`（私有 repo） | 依兩個頻道頁的橫幅與頭像實測色票：技術頻道 Albert Biahal（`@AlbertBiahal`）炭黑＋琥珀橘，音樂頻道 ChouAP Tunes（`@ChouAPTunes`）深青藍＋青藍；版面照頻道頁（圓角橫幅音波、圓形頭像、粗體名稱、灰色圓角標籤）。互動日報的 Gmail、YT日報的 Gmail、兩條流程的 Log 頁面、ChouAP Tunes 製作工具的三個 HTML 報告都已套用；資料與 LINE 文面不變。規則寫進四個 repo 的 `CLAUDE.md`，往後新增的報告依此辦理；私有 repo 的連結檢查規則也納入 `yt-daily-report` |
| 2026-10-08 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 6 首《沒睡著的那一顆》（CPU 閒置巡檢工具改編）公開上架 | https://youtu.be/FucwR4sI2xM | 延續「每 48 小時公開 1 首」排程，原定台灣時間 02:30，實際 07:13 轉為公開並加進「ChouAP Tunes｜全部歌曲」；依 `yt-auto-publish` manifest 的 `released_at` 回填，開場留言由程式自動貼上，釘選仍為人工步驟。下一首（第 7 首）預計 10/10 凌晨 |
| 2026-10-10 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 7 首《記憶輪迴》（SIT 輪迴測試改編）公開上架 | https://youtu.be/Bq72EPgS9Lw | 延續「每 48 小時公開 1 首」排程，原定台灣時間 02:30，實際 06:47 轉為公開並加進「ChouAP Tunes｜全部歌曲」；依 `yt-auto-publish` manifest 的 `released_at` 回填。下一首（第 8 首）預計 10/12 凌晨 |
| 2026-10-12 | ChouAP Tunes：技術轉唱歌／音樂獨立子品牌線規劃 | 第 8 首《看門狗》（cleanboot 開機清理腳本改編）公開上架 | https://youtu.be/dqXvHTLoK2Y | 延續「每 48 小時公開 1 首」排程，原定台灣時間 02:30，實際 06:13 轉為公開並加進「ChouAP Tunes｜全部歌曲」；依 `yt-auto-publish` manifest 的 `released_at` 回填；第 5～8 首（10/5 核准佇列的四首）至此全數公開完畢 |
| 2026-10-20 | 二十秒的間歇｜AI創作歌曲·改編自Tabata間歇計時器重寫 | YouTube 上架（ChouAP Tunes 第 9 首） | https://youtu.be/kMF0ifXxPFA | 僅記錄公開連結 |
| 2026-10-21 | 免責聲明｜AI創作歌曲·改編自AI股市週報LINE Bot | YouTube 上架（ChouAP Tunes 第 10 首） | https://youtu.be/ZOhTjP-HFQA | 僅記錄公開連結 |
| 2026-10-22 | 高壓負載｜AI創作歌曲·改編自網卡吞吐量與RDMA頻寬驗證 | YouTube 上架（ChouAP Tunes 第 11 首） | https://youtu.be/8iWyNJjWZNU | 僅記錄公開連結 |
| 2026-10-23 | 鑰匙｜AI創作歌曲·改編自Windows Server 無人值守自動登入 | YouTube 上架（ChouAP Tunes 第 13 首） | https://youtu.be/S_mO-DQuYmw | 僅記錄公開連結 |
| 2026-10-24 | 等你說收到｜AI創作歌曲·改編自PXE 開機的 TFTP 伺服器 | YouTube 上架（ChouAP Tunes 第 14 首） | https://youtu.be/cQqyGlYbjgo | 僅記錄公開連結 |
| 2026-10-25 | 邁向日出｜AI創作歌曲·改編自Prime95 互動式壓力測試腳本 | YouTube 上架（ChouAP Tunes 第 15 首） | https://youtu.be/MbVHSIlRlBk | 僅記錄公開連結 |
| 2026-10-26 | 還來得及｜AI創作歌曲·改編自LVM 資料碟自動初始化工具 | YouTube 上架（ChouAP Tunes 第 16 首） | https://youtu.be/IyoAZaB6_QE | 僅記錄公開連結 |
| 2026-10-27 | 第七圈｜AI創作歌曲·改編自CPU 降速日誌分析工具（LoopCpuMap） | YouTube 上架（ChouAP Tunes 第 12 首） | https://youtu.be/xnsEtGhj4Ig | 僅記錄公開連結 |
| 2026-10-28 | 再來一次｜AI創作歌曲·改編自RAID 重開機一致性檢查 | YouTube 上架（ChouAP Tunes 第 17 首） | https://youtu.be/UyocsJUkLsc | 僅記錄公開連結 |
| 2026-10-29 | 重新開始｜AI創作歌曲·改編自NVMe SSD 韌體更新工具 | YouTube 上架（ChouAP Tunes 第 18 首） | https://youtu.be/6nWX6NQNkNg | 僅記錄公開連結 |
| 2026-10-30 | 真假之間｜AI創作歌曲·改編自儲存裝置壓力測試（Storage Stress） | YouTube 上架（ChouAP Tunes 第 19 首） | https://youtu.be/FHAW2dxgOUQ | 僅記錄公開連結 |
| 2026-10-31 | 結果保證｜AI創作歌曲·改編自CPU壓力測試的三段式降級工具 | YouTube 上架（ChouAP Tunes 第 20 首） | https://youtu.be/5uXBdtP-VI4 | 僅記錄公開連結 |
| 2026-11-01 | 不能重來｜AI創作歌曲·改編自一次性熔絲燒錄的先驗再燒流程 | YouTube 上架（ChouAP Tunes 第 21 首） | https://youtu.be/OAsa7wrpv7o | 僅記錄公開連結 |
| 2026-11-02 | 它換了名字｜AI創作歌曲·改編自網卡 RDMA 驅動安裝腳本的除錯 | YouTube 上架（ChouAP Tunes 第 22 首） | https://youtu.be/5PydA4MvHag | 僅記錄公開連結 |
| 2026-11-03 | 先別看（Don't Peek Yet）｜AI創作歌曲·改編自寫入記憶體 SPD 的兩步工具 | YouTube 上架（ChouAP Tunes 第 23 首） | https://youtu.be/U7srFOQ956E | 僅記錄公開連結 |
| 2026-11-04 | 瓦數不說謊（Watts Don't Lie）｜AI創作歌曲·改編自插滿硬碟的極限測試驗證 | YouTube 上架（ChouAP Tunes 第 24 首） | https://youtu.be/On5o2-11I9k | 僅記錄公開連結 |
| 2026-11-05 | 一切歸零（Reset to Zero）｜AI創作歌曲·改編自 GPU 認證測試無故重開機的排查故事 | YouTube 上架（ChouAP Tunes 第 25 首） | https://youtu.be/yqv3a6RnNDI | 僅記錄公開連結 |
| 2026-11-06 | 假警報（False Alarm）｜AI創作歌曲·改編自雙平台系統健檢機器人 | YouTube 上架（ChouAP Tunes 第 26 首） | https://youtu.be/4Vi1kcTNOlI | 僅記錄公開連結 |
| 2026-11-09 | 跑幾趟都一樣（Same Result Every Run）｜AI創作歌曲·改編自 Hyper-V 主機三階段建置腳本 | YouTube 上架（ChouAP Tunes 第 27 首） | https://youtu.be/1pQkk1XpCC0 | 僅記錄公開連結 |
| 2026-11-11 | 二次密碼（Second Password）｜AI創作歌曲·改編自伺服器帶外檢測與密碼防護機制 | YouTube 上架（ChouAP Tunes 第 28 首） | https://youtu.be/JXJRHRpYOwQ | 僅記錄公開連結 |
| 2026-11-12 | 魔術封包（Magic Packet）｜AI創作歌曲·改編自 Wake-on-LAN 網路遠端喚醒排查 | YouTube 上架（ChouAP Tunes 第 29 首） | https://youtu.be/3u34hOEDU5Q | 僅記錄公開連結 |
| 2026-11-13 | 唯一位址（Unique Address）｜AI創作歌曲·改編自網卡 MAC 位址燒錄與校驗 | YouTube 上架（ChouAP Tunes 第 30 首） | https://youtu.be/Hlmz0IooSmc | 僅記錄公開連結 |
| 2026-11-16 | 波特率（Baud Rate）｜AI創作歌曲·改編自串口主控台的波特率對齊 | YouTube 上架（ChouAP Tunes 第 31 首） | https://youtu.be/8mGWolieY2A | 僅記錄公開連結 |
| 2026-11-16 | 玉峰的靠山（競選歌曲，完整標題見影片） | YouTube 上架（ChouAP Tunes 第 37 首） | https://youtu.be/CWZFjEVtiz8 | 僅記錄公開連結；真實選舉的候選人專屬歌曲，這裡不寫人名與號次 |
| 2026-11-17 | 良品無罪（Not Guilty）｜AI創作歌曲·改編自 NVMe 溫度誤判的假過熱排查 | YouTube 上架（ChouAP Tunes 第 32 首） | https://youtu.be/HtpYsAap0yY | 僅記錄公開連結 |
| 2026-11-18 | 排除僥倖（Rule Out the Fluke）｜AI創作歌曲·改編自硬碟熱插拔檢核表 | YouTube 上架（ChouAP Tunes 第 33 首） | https://youtu.be/T0dx9GmI7SM | 僅記錄公開連結 |
| 2026-11-19 | 你沒有走散（You Are Not Lost）｜AI創作歌曲·改編自 BMC 風扇 SKU ID 切換工具 | YouTube 上架（ChouAP Tunes 第 34 首） | https://youtu.be/9IXMg0wBxZQ | 僅記錄公開連結 |
| 2026-11-20 | 從沒寄出（Never Sent）｜AI創作歌曲·改編自 Linux 日誌收集與清除工具組 | YouTube 上架（ChouAP Tunes 第 35 首） | https://youtu.be/QVMddcvMPwY | 僅記錄公開連結 |
| 2026-11-23 | 擦肩而過（Brush Past）｜AI創作歌曲·改編自 BMC 與 BIOS 設定對齊工具 | YouTube 上架（ChouAP Tunes 第 36 首） | https://youtu.be/4zw_v4zFa3w | 僅記錄公開連結 |
| 2026-11-24 | 空著等待（Left Waiting）｜AI創作歌曲·改編自 ESXi 評估授權重置工具 | YouTube 上架（ChouAP Tunes 第 38 首） | https://youtu.be/WyLQs2UTjDQ | 僅記錄公開連結 |
| 2026-11-25 | 倒帶（Rewind）｜AI創作歌曲·改編自資料碟初始化與還原工具 | YouTube 上架（ChouAP Tunes 第 39 首） | https://youtu.be/Wyzli8kPWVM | 僅記錄公開連結 |
| 2026-12-01 | 最心疼的奇蹟（The Most Heartaching Miracle）｜AI創作歌曲・人生階段：初次當爸爸 | YouTube 上架（南得呦 人生階段 第 9 章） | https://youtu.be/3Rv88Zke1xA | 僅記錄公開連結 |
| 2026-12-02 | 謝謝你，沒有放棄（Thank You for Not Giving Up）｜AI創作歌曲・人生階段：高中半工半讀 | YouTube 上架（南得呦 人生階段 第 1 章） | https://youtu.be/TmVI_X9TJxk | 僅記錄公開連結 |
| 2026-12-03 | 18歲的我很好（I'm Fine at 18）｜AI創作歌曲・人生階段：18歲出社會 | YouTube 上架（南得呦 人生階段 第 2 章） | https://youtu.be/_qTYSpsXGRk | 僅記錄公開連結 |
| 2026-12-04 | 謝謝你陪我走過（Thank You for Walking with Me）｜AI創作歌曲・獻給一起奮戰的護理夥伴 | YouTube 上架（南得呦 第 43 首） | https://youtu.be/OEoNLkIIt1o | 僅記錄公開連結 |
| 2026-12-09 | 磨練三年（Three Years of Growth）｜AI創作歌曲・因果人生：寫給國中的兒子 | YouTube 上架（南得呦 因果人生） | https://youtu.be/tgAmtD9tu2Y | 僅記錄公開連結 |
| 2026-12-09 | Godfather of Light（科技乾爹）｜AI創作歌曲・致敬半導體供應鏈的感恩讚頌曲 | YouTube 上架（ChouAP Tunes 第 45 首） | https://youtu.be/qRhv2Uco2bI | 僅記錄公開連結 |
| 2026-12-10 | A Life of Compounding（複利人生）｜AI創作歌曲・致敬股神巴菲特的美式民謠敘事曲 | YouTube 上架（ChouAP Tunes 第 46 首） | https://youtu.be/jwmQuzzKTCk | 僅記錄公開連結 |
| 2026-12-11 | 妳是我的光（You Are My Light）｜AI創作歌曲・獻給老婆與她的醫護團隊 | YouTube 上架（南得呦 第 48 首） | https://youtu.be/_rOlsymQa1E | 僅記錄公開連結 |
| 2026-12-14 | 不捨的祝福｜AI創作歌曲・南得呦：燈熄了，星光還在，愛還在 | YouTube 上架（南得呦 第 47 首） | https://youtu.be/L2bl13M_BXo | 僅記錄公開連結 |
| 2026-12-15 | 不動如山｜AI創作歌曲・台積電 ADR 重挫之夜的熱血搖滾男女對唱 | YouTube 上架（ChouAP Tunes 第 50 首） | https://youtu.be/zJx52xVHPxE | 僅記錄公開連結 |
| 2026-12-16 | 永遠的路｜AI創作歌曲・南得呦・因果人生：記憶會褪色，但愛永遠不會迷路 | YouTube 上架（南得呦 第 49 首） | https://youtu.be/IxrkJp6OAG0 | 僅記錄公開連結 |
| 2026-12-17 | 不平安夜｜AI創作歌曲・科技業的暗黑聖誕另類搖滾男女對唱 | YouTube 上架（ChouAP Tunes 第 51 首） | https://youtu.be/-LjO-bECdFA | 僅記錄公開連結 |
| 2026-12-18 | 西方聖誕（Western Christmas Night）｜AI創作歌曲・中英雙語溫馨聖誕夜 | YouTube 上架（南得呦 第 52 首） | https://youtu.be/TOj5CxDdW3s | 僅記錄公開連結 |
| 2026-12-28 | 碧候之路｜AI創作歌曲・因果人生：最短的假期，最長的回憶 | YouTube 上架（南得呦 第 53 首） | https://youtu.be/UXQ3cOPK_WE | 僅記錄公開連結 |
| 2026-12-30 | 只對妳投降｜AI創作歌曲・因果人生：全世界都別想，看我舉手的模樣 | YouTube 上架（南得呦 第 54 首） | https://youtu.be/kWzjb3LVUxY | 僅記錄公開連結 |
| 2027-01-01 | 晚點抵達｜AI創作歌曲・因果人生：晚一點出發，一樣能抵達 | YouTube 上架（南得呦 第 55 首） | https://youtu.be/t5LDkJSzqFU | 僅記錄公開連結 |
| 2027-01-02 | 晚點抵達｜AI創作歌曲・因果人生：晚一點出發，一樣能抵達 | Facebook 粉專手動發文（南得呦 第 55 首） | https://www.facebook.com/NanDeYou/ | 新建「南得呦」專屬粉專首篇貼文；主文附定案封面圖，第一則留言附已公開 YouTube 連結（https://youtu.be/t5LDkJSzqFU） |
| 2027-01-02 | DeepSeek會自己操作電腦了，你敢授權嗎？ | Facebook 粉專手動發文（Albert Biahal 短影音） | https://www.facebook.com/profile.php?id=61598159350191 | 新建「Albert Biahal」專屬粉專首篇貼文；主文附定案封面圖，第一則留言附已公開 YouTube 連結（https://youtu.be/griHXBQj4LQ） |
