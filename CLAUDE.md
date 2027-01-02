# CLAUDE.md
Albert.Chou
本檔案為 Claude Code 在此 repo 工作時的指引。

## 這個 repo 是什麼

`content-hub` 是 SIT 驗證與自動化實戰的**內容飛輪紀錄庫**：

```
技術工作 → GitHub 紀錄 → YouTube 影片 → NotebookLM
```

- **GitHub**：SEO 錨點，長期可被搜尋、引用的文字紀錄
- **YouTube**：示範教學層，把文字紀錄轉成可視化的操作教學
- **NotebookLM**：音訊再利用層，把既有內容轉成 podcast／音訊形式再擴散

三者環環相扣，同一份技術工作素材會依序流過這三層，而不是各自獨立產出。

## 新增主題的標準流程

1. **命名慣例**：`topics/YYYY-MM-DD_主題slug/`（日期為主題首次發布日）
2. **每個主題資料夾需包含三個檔案**：
   - `README.md`
   - `youtube_metadata.md`
   - `social_posts.md`
3. **一律從範本複製起手，不要憑空手寫**：
   - `README.md` ← `_templates/README_template.md`
   - `youtube_metadata.md` ← `_templates/youtube_metadata_template.md`
   - `social_posts.md` ← `_templates/social_posts_template.md`
   - 若需要腳本草稿，另有 `_templates/youtube_script_template.md`
   - 若是交接給 Cowork／Claude Code 開新任務，用 `_templates/cowork_task_prompts.md` 起手
4. **新主題建立後，記得回填**：
   - 根目錄 `README.md` 的「主題索引」表格新增一列
   - `_log/publish_log.md` 補一筆發布紀錄（見下）
5. **文字先行（尚未錄影／影片待錄）的主題，額外建立 `notebooklm_sources/`**：
   - 用途：放原始技術文件（`.md` / `.html`），作為繞過 Whisper 轉錄、直接手動餵給 NotebookLM 的標準文字進入點
   - 只放文字／HTML 來源，**不放音檔或影片檔**
   - 待該主題的 YouTube 影片實際錄製、逐字稿產出後，`notebooklm_sources/` 的角色可視情況保留（作為原始素材存檔）或由逐字稿取代

## `daily-tools/` — 每日工具挖掘候選池（獨立於 `topics/` 之外的頂層分類）

- **不是 `topics/` 的子項目**：`daily-tools/<YYYY-MM-DD>_<slug>/source.md` 跟 `topics/` 是平行的頂層分類，不套用上面「新增主題的標準流程」那一套規則
- **用途**：`daily-tool-digest` 自動化流程每日產出的候選工具介紹，作為 NotebookLM 音訊生成的原始素材
- **屬性：輕量候選池，不是正式主題**——不需要 `README.md`、`youtube_metadata.md`、`social_posts.md`，也不需要回填 `_log/publish_log.md`
- 一樣受本檔案「內容規範」的總規範約束（見下方）

## `notes/` — 輕量技術筆記（獨立於 `topics/` 之外的頂層分類）

- **不是 `topics/` 的子項目**：`notes/<YYYY-MM-DD>_<slug>/README.md` 跟 `topics/` 是平行的頂層分類，不套用上面「新增主題的標準流程」那一套規則
- **用途**：個人技術筆記、詞彙對照、心得整理等不打算做成影片的內容（例如 AI 專有名詞對照、工具用法筆記）
- **屬性：輕量筆記，不是正式主題**——不需要 `youtube_metadata.md`、`social_posts.md`，也不需要回填 `_log/publish_log.md`；只要一份 `README.md` 說清楚內容即可
- 一樣受本檔案「內容規範」的總規範約束（見下方）

## `trending-tech/` — 外部科技熱門候選池（獨立於 `topics/` 之外的頂層分類，2026-12-14 建立）

- **跟 `daily-tools/` 的差異**：`daily-tools/` 是 `daily-tool-digest` 挖 Albert **自己過去寫的工具／腳本**當候選；`trending-tech/` 是**外部**來源（Hacker News、GitHub Trending、數位時代、EE Times）的熱門話題候選池，範圍不侷限在 SIT，涵蓋 ChouAP Tunes 2026-12-11 定的四大類（技術現場、外部技術與科技資訊、科技業觀察、股市與投資）
- **不是 `topics/` 的子項目**：`trending-tech/<YYYY-MM-DD>_<slug>/source.md` 跟 `topics/` 是平行的頂層分類，不套用「新增主題的標準流程」那一套規則
- **屬性：輕量候選池，不是正式主題**——不需要 `README.md`（用 `source.md`）、`youtube_metadata.md`、`social_posts.md`，也不需要回填 `_log/publish_log.md`；Albert 自己過濾後才決定要不要設計成技術頻道（Albert Biahal）或音樂頻道（ChouAP Tunes）的正式主題
- **兩階段自動化**（程式碼在 `trending-tech/_pipeline/`，workflow 在根目錄 `.github/workflows/trending-tech-*.yml`，檔名前綴比照既有規則）：
  1. **每日蒐集**（`trending-tech-collect.yml`，每天 23:00 台灣時間）：`collect.py` 抓四個來源的當日熱門榜——Hacker News 官方 API（全球、英文）、GitHub 官方 Search API（全球，查「最近 3 天內新建立、star 數最高」的 repo 近似 Trending，不爬 HTML，用 Actions 自動附的 `GITHUB_TOKEN` 驗證）、數位時代最新文章列表（中文、台灣視角，只記標題與連結，2027-01-02 加入）、EE Times RSS（全球半導體產業英文媒體）——都免金鑰；**兩個 Google News 股市來源 2027-01-02 移除**（連結是轉址頁讀不到原文，且多是幾天就過期的行情）（來源清單在 `trending-tech/_pipeline/sources.json`，可直接改不用動程式），寫進滾動視窗的 `trending-tech/_pipeline/_state/daily_snapshots.json`（保留最近 7 天），直接 commit 到 `main`，不開 PR——這步只是記錄原始數據，沒有內容判斷
  2. **週一、週五精選**（`trending-tech-curate.yml`，台灣時間 10:00）：`rank.py` 用「跨日加權」（同一項目連續多天上榜 + 分數加總）排出一份候選池（最多 16 則，**排除以前提過的所有項目，包含已關閉或還開著的 PR**——2027-01-02 修正：2026-12-21 那版其實只認得已合併的，沒合併的會再被提出來；現在會讀所有 PR 的內容來比對），`claude -p` 讀入這份候選池搭配 `PROMPT_curate.md` 的指示，**自己用「一般大眾看不看得懂、有沒有興趣」篩選出 2 則來寫**（不是機械式選分數最高的——純熱度分數會嚴重偏向 HN／GitHub 開發者社群愛看的學術型／小眾開發議題，對頻道觀眾來說門檻太高，2026-12-21 同步修正），各自寫一篇 `source.md`（技術角度＋音樂／故事張力角度兩個方向都寫，全程白話文），**開 PR 到 content-hub 讓 Albert 審核**，不直接 push 到 main；**讀不到原文就不寫，不可只憑標題寫；不選當日股市行情與廣告業配**（2027-01-02）；因此候選數可能是 0～2 則，不是每次都固定兩則
- **需要的 Secret**：`CLAUDE_CODE_OAUTH_TOKEN`（給週一／週五那支 `claude-code-action` 用）——這個要 Albert 自己到 repo 設定加，Claude Code session 不能自己建立 Secret。這個 token 吃的是 Albert 自己 Claude Code／claude.ai 訂閱的額度（Pro／Max／Ultra／Team／Enterprise 都支援），不是另外單獨計費的 Anthropic Console API Key，取得方式：在任一台已登入該訂閱帳號、裝了 Claude Code CLI 的機器上執行 `claude setup-token`，瀏覽器跳出授權畫面按同意後，終端機會印出一長串 token，複製貼進 repo 的 `CLAUDE_CODE_OAUTH_TOKEN` 這個 Secret（**不是** `ANTHROPIC_API_KEY`，名字要對）。注意：這個 token 綁定執行 `setup-token` 當下登入的那個訂閱帳號、有效期一年到期要重新產生，而且跟 Albert 平常互動用 Claude Code／claude.ai 的額度是**同一個池子**，不是獨立配額。
- 一樣受本檔案「內容規範」的總規範約束（見下方）；`sources.json` 裡的來源都是公開 RSS／API，不需要也不可以放任何金鑰進去

## `_log/publish_log.md` 是發布歷史的唯一真實來源

- 每次新主題**發布完成**（YouTube 上架、social post 發出等動作），都要在 `_log/publish_log.md` 補一筆紀錄
- 要查「這個主題是什麼時候發的、發了哪些平台」，一律**先看這份 log**，不要用資料夾建立時間或其他線索推測
- 格式沿用既有表格欄位：日期／主題／動作／連結／備註

## 內容規範：Markdown 為主，允許程式碼，但公開曝險優先於方便

- 這個 repo 以 **Markdown 內容為主**，**也允許放程式碼**（原始碼、腳本、CI 設定等工程檔案）。主題若有對應的自動化／工具程式碼，可以直接放在該主題資料夾底下（例如 `topics/YYYY-MM-DD_主題slug/scripts/`），跟該主題的技術紀錄放在一起，方便查閱與維護
  - GitHub Actions workflow 檔案受平台限制，一律要放在 repo 根目錄的 `.github/workflows/`（無法放進子資料夾）；多個主題的 workflow 共存時，**檔名請加上主題 slug 前綴**避免混淆，並在 workflow 內用相對路徑指向對應主題資料夾下的程式碼
- **【安全規則，優先於上面的方便性考量】這個 repo 是公開（Public）的**。任何要放進來的程式碼、其執行產生的狀態檔（佇列 JSON、log 等），都**不能包含**：
  - API 金鑰、Token 等機密——一律走 GitHub Secrets，絕不寫死在程式碼或 commit 進 repo
  - 任何「本來就要保密到正式公開那一刻」的識別碼或內容（例如 YouTube **Unlisted 影片的 video_id**——這種連結不需要搜尋、只要有 ID 就能看，一旦寫進公開 repo 的 git 歷史，等於在正式發布前就先洩漏）
  - **若一個自動化的核心功能本質上需要「保密到公開那一刻」（例如排程延遲公開這類設計），該自動化的程式碼與狀態檔應該維持放在獨立的 Private repo**，content-hub 這邊只保留技術規劃紀錄、部署踩坑心得，兩邊互相參照（content-hub 這邊只寫 Private repo 的名稱與檔案路徑、不放超連結，見下一條）（範例：`topics/2026-09-16_youtube-auto-publish-scheduler/` 的技術紀錄放這裡，程式碼與含未公開 video_id 的佇列狀態放在獨立的 Private repo `yt-auto-publish`，不搬進來）
  - 沒有這類保密需求的一般自動化／工具（例如純資料彙整、不涉及未公開內容的排程任務），可以直接把程式碼放進 content-hub 對應主題資料夾
  - **判斷流程（規劃新自動化主題時一律先走這一步）**：先判斷是否涉及「未公開內容」。有 → 維持獨立 Private repo；沒有 → 可直接寫進 content-hub 對應主題資料夾。**判斷不出來、或有任何疑慮時，一律先預設當作「有保密需求」處理**（維持獨立 Private repo），並主動告知使用者、由使用者做最終決策——不要自行認定「應該沒關係」就直接放進公開的 content-hub
  - **不要在公開紀錄裡放指向 Private repo 的超連結**（外人點進去是 404 死連結）。`chouap-tunes`、`yt-auto-publish` 與 `yt-daily-report`（三個都是 Private；`yt-daily-report` 從 2026-10-07 起一併納入）從 2026-10-05 起一律只寫名稱與檔案路徑（例如 `chouap-tunes/pilots/001-dsox4024g.md`），不做連結。自我檢查：`grep -rnE "github.com/AlbertChou20250706/(chouap-tunes|yt-auto-publish|yt-daily-report)" . --exclude-dir=.git` 應該沒有任何結果
- **不放圖片／影片等二進位檔**（截圖、影片檔請放在其他地方，這裡只放連結）
- 例外：主題資料夾內的 `notebooklm_sources/` 可放 `.html` 文字來源文件（用途見上方「新增主題的標準流程」第 5 點）
- 目的：內容以 Markdown 為主維持可檢索性，程式碼跟著對應主題放一起方便維護追蹤；但「這個 repo 任何人都看得到」這件事永遠是第一考量，方便性不能凌駕於此

## 兩個音樂頻道的公開日與系列名（2026-12-06，擁有者定案）

> 這兩條規則曾經只在對話裡，程式與文件一直寫「兩邊星期一到五」，導致後來的對話查不到。**以這一節為準**，改規則時要同步改程式與這裡。

- **公開日（台灣時間，一天最多一首，六日休）**：**南得呦（`@NanDeYou`）＝星期一、三、五**；**ChouAP Tunes（`@ChouAPTunes`）＝星期二、四**。兩個頻道不會同一天公開。
  - 實作：私有 repo `yt-auto-publish` 的 `scripts/channels.py`（每個頻道的 `release_weekdays`）與 `scripts/chouap_tunes_release.py`（`is_release_day`）。每天 07:23／07:53 的啟動照常跑，**程式自己判斷當天能不能公開**；不是公開日時 approved 的歌會留著等下一個公開日。
  - 排核准時間要看公開日：例如週二核准南得呦的歌，要到週三才會公開。
  - ChouAP Tunes 說明欄的更新頻率那一行，**039 號起**是「每週二、週四，各一首新歌；其餘時間設計新歌。」；**038 號以前維持舊的「每週一至週五…」，不改**（擁有者決定）。
- **系列名**：南得呦的自傳系列叫「**因果人生**」（2026-12-06 擁有者定案；歷經「人生階段」→「人生」→「因果人生」），**不用「階段」、不用章節（第 N 章）**。封面小字只放 `因果人生`；YouTube 標題「…｜AI創作歌曲・因果人生：…」、說明欄第一行「【南得呦】因果人生，一則故事、一首歌。用 AI 輔助、不同曲風，把歷經的過程寫成歌。」、「這是「因果人生」系列的一首，…」、標籤 `#因果人生`。已公開的 040～043 標題與說明欄已用腳本改好（置頂留言與播放清單名稱、頻道簡介頁由擁有者在 Studio 手動改）。
- **ChouAP Tunes 的定位與說明欄第一行（2026-12-11，擁有者指定）**：定位從「技術現場」擴大為「**工程師的真實日常＋產業技術**」，內容類型有四類：技術現場（SIT 除錯、硬體驗證、系統整合）、外部技術與科技資訊、科技業觀察（例如半導體供應鏈）、股市與投資。**新歌**的影片說明欄第一行寫「【ChouAP Tunes】把工程師的真實日常與產業技術，用 AI 輔助、不同曲風，唱成一首首歌。」（取代 001～046 用的「【ChouAP Tunes】用 AI 把工程師的日常技術細節寫成歌。」）。**已公開影片**的第一行要不要一起改、改到第幾首，由擁有者決定（038 以前先前已決定不動；要改一律先 dry-run）。頻道簡介頁與播放清單的文字由擁有者在 Studio 手動更新。

## 品牌風格（2026-10-07 起，擁有者定案）

這是擁有者的新風格，所有對外呈現（Email 報告、HTML 報告與 Log、縮圖、簡報、網頁）都依這份規則；三個頻道各有自己的樣式（2026-11-29 起多了「因果人生」系列的新頻道「南得呦」）：

| | 技術頻道 | 音樂頻道 | 因果人生頻道 |
|---|---|---|---|
| 頻道名稱／帳號 | **Albert Biahal**（`@AlbertBiahal`） | **ChouAP Tunes**（`@ChouAPTunes`） | **南得呦**（`@NanDeYou`） |
| 頻道說明 | Albert 的技術與自動化實戰基地 | 把工程師的真實日常與產業技術，用 AI 輔助、不同曲風，唱成一首首歌（2026-12-11 起，與頻道頁一致；2026-11-22 起原為「把工程師的真實日常，用 AI 輔助、不同曲風，唱成一首首歌」） | 因果人生，一則故事、一首歌（頻道簡介頁由擁有者在 Studio 更新） |
| 整體印象 | 炭黑 ＋ 琥珀橘的音波與電路 | 深青藍 ＋ 青藍（cyan）的音波與電路 | 黑 ＋ 紅 ＋ 白（M1）；現代線條的泰雅織紋菱形「祖靈之眼」 |
| 地色（橫幅） | `#1d1e25`（頭像底 `#212224`、最深 `#0f0f0f`） | `#09262e`（頭像底 `#1d3037`、最深 `#04141b`） | `#0e0e10`（頭像底 `#18181c`、最深 `#060607`） |
| 強調色 | `#f99815`、`#d88716`、`#b9761a` | `#16e5f5`、`#1ac9d7`、`#37949c` | `#e63946`、`#c8323f`、`#9b2a34`（白 `#f4f4f4`） |
| 白底上的文字／連結色 | `#9a5500` | `#0b7285` | `#c1121f` |
| 對應的產出 | YT日報、技術影片發布的 Log | ChouAP Tunes 互動日報、發布與製作流程的 Log／HTML 報告 | 「因果人生」系列歌曲的發布與製作流程的 Log／HTML 報告（之後的互動日報同理） |

- **一份內容屬於哪個頻道，就用哪個頻道的樣式**，不混用（技術頻道的報告不出現青藍與紅，音樂頻道的報告不出現橘色與紅，南得呦的報告不出現橘色與青藍）。整體品牌 ChouAP.Cloud 只放在頁尾這類次要位置。
- **版面照頻道頁**：圓角深色橫幅（內有該頻道強調色的音波）→ 圓形頭像（強調色圓環）＋ 粗體大名稱 ＋ `@帳號 • 日期` ＋ 說明 ＋ 灰色圓角標籤（`#f2f2f2`）→ 內容。白底、字型 Roboto／Noto Sans TC，標題黑色 `#0f0f0f`。
- **亮的強調色只用在裝飾**（音波、線、圓環）和深色底上的文字；白底上的文字、連結一律用上表的「文字／連結色」（對比 4.5:1 以上；橘 `#f99815` 與青藍 `#16e5f5` 在白底上只有 2.2 與 1.6，讀不清楚）。
- **增減是語意色，不是品牌色**：增加綠 `#15803d`、減少紅 `#b91c1c`、不變或沒有資料灰 `#6b6b6b`。
- **六級 Log 色（INFO／PASS／WARN／FAIL／CRIT／ERROR）維持原樣**，只換頁面的地色、框線與強調色。
- 色票是從頻道頁截圖實測的；橫幅、頭像圖片本身不放進 repo（只留色票與規則）。
- 新增任何 Email、HTML 報告、Log 頁面，先套用上面的規則，不要另外發明配色。
- **工具／腳本的 HTML 報告與 Log，從 `_templates/html_report_template.html` 起手**（2026-12-23）：單一檔案、離線可開，已含 logo、三個頻道的樣式（改 `data-channel`）、可收合章節與六級 Log；件數與總判定由 Log 列自動計算。SIT 與一般工具用技術頻道樣式（`tech`）。
- **實作**：私有 repo `yt-auto-publish` 的 `scripts/brand_email.py`（色票、橫幅、頭像、頁面外框、表格、數字方塊、HTML 無害化）與 `yt-daily-report` 的 `src/brand_email.py` 是**內容相同的兩份拷貝**（南得呦的 `life` 主題除外：南得呦的報告目前只在 `yt-auto-publish` 產生，`life` 只在那一份，等 `yt-daily-report` 也要出南得呦的報告時再同步）；`chouap-tunes` 的三個 HTML 報告在各自的 CSS 裡用音樂頻道的色（`prepare_release.py` 的報告在 `--channel nandeyou` 時改用南得呦的色）。只寫名稱與路徑，不放連結（見上方「不要在公開紀錄裡放指向 Private repo 的超連結」）。

## 社群貼文自動化的教訓（2026-12-20，擁有者定案）

- **真實事件**：Albert 曾用瀏覽器自動化（程式控制一個已登入 Facebook 帳號的真實瀏覽器，模擬人手動發文）做 FB 社群貼文自動發布，跑了三天後**帳號被 Facebook 封鎖，拿回帳號時社團已經被刪除**，無法復原
- **原因**：Facebook、YouTube 這類平台都有偵測「這是機器人還是真人在操作」的機制，自動化登入帳號去發文、按讚、點擊，就算動作上模仿真人，仍然很容易被判定為異常行為而觸發封鎖；而且**社群貼文（Community Post）這個功能，YouTube Data API 從來沒有開放過公開 API**，唯一能自動化的方式就是瀏覽器自動化模擬人工操作，本質上跟害 Albert 的 FB 自動化是同一種風險
- **規則（以後規劃任何新自動化都要先想到這條）**：**不要用瀏覽器自動化模擬人工登入操作去自動發布社群貼文**（FB、YouTube 皆然），尤其 YouTube 頻道是 Albert 的主力平台，帳號若因此被盯上代價遠高於一個 FB 社團
  - **社群貼文（FB）維持純手動**：Claude／agy 把該支影片的相關內容（標題、重點、連結等）準備好交給 Albert，由 Albert 自己手動貼上去
  - **YouTube Studio「貼文」分頁**：只能繼續走安全的路線——觀察既有、已核准的 API 呼叫（例如改說明欄的 `videos.update`）會不會順便讓 YouTube 自動把已公開影片補登進這個分頁（2026-12-20 起 agy 正在協助觀察），**不要為了讓貼文分頁自動補齊而另外寫瀏覽器登入自動化**
- 這條規則目的是提醒以後（包含 Claude 自己）規劃任何「自動發文」類型的自動化之前，先確認是否要用瀏覽器模擬登入操作——如果是，先想清楚帳號被封的風險划不划算，而不是預設「技術上可行就該做」

## 修改程式碼時要回報旗標變動（2026-12-23，擁有者定案）

適用於所有程式碼修改（包含不在這個 repo 裡的工具、交給 agy 部署的檔案）：

- **每次改完程式碼，都要說明有沒有動到旗標**。「旗標」包含：命令列參數、環境變數、檔案開頭的可調常數、開關（true／false）、設定檔欄位、瀏覽器 `localStorage` 的 key、版號常數、顏色變數。
- **有動到**：用表格逐一列出「檔案／旗標名稱／舊值 → 新值／影響／使用者需不需要動作」。新增、改名、移除、改預設值、名稱沒變但行為變了，都算有動到。
- **沒動到**：也要明講「這次沒有改到旗標」，不要省略不提。
- 會影響既有資料或既有用法的旗標（例如 `localStorage` 的 key、預設值、被移除的參數）放在最前面。
- 交給 agy 執行的 prompt 也要附上同一份旗標清單。

## 開發模式提醒

- **Cloud session 為主力**：跨裝置接續撰寫／編輯內容，是主要工作模式
- **Local session 僅做臨時小幅修改**：改完務必 `commit + push` 回 GitHub，不要留在本機未同步
