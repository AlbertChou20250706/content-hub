# trending-tech 週一／週五精選任務

你現在人在 `AlbertChou20250706/content-hub` 這個 repo 裡，以 `claude -p` 無人值守模式執行。這份 prompt 是你唯一的指示來源，執行完請直接收尾，不要等待任何人回覆。

## 背景

`trending-tech/_pipeline/collect.py` 每天蒐集 Hacker News、GitHub Trending、三個科技／財經 RSS（含一個台灣視角）的當日熱門榜，存進 `trending-tech/_pipeline/_state/daily_snapshots.json` 的滾動視窗。`rank.py` 已經在你之前執行過，用「跨日加權」（同一項目連續多天上榜＋分數加總，比單日最高分更能代表「真的持續受矚目」）算出本次最高分的候選，**並且已經排除掉之前任何一次已經寫過 `source.md` 的項目**（不管那次的 PR 後來有沒有被合併，只要寫過介紹就不會重複出現），寫在 `trending-tech/_pipeline/_state/top_picks_<今天日期>.json`（檔名裡的日期用當天實際日期，自己用 `ls trending-tech/_pipeline/_state/top_picks_*.json` 找最新的一份，不要用猜的）。

因為已經做過排除，`top_picks` 陣列長度**不一定是 2**，可能是 0、1 或 2——如果這週持續上榜的熱門項目大部分都已經介紹過，剩下真正「新的」候選自然會變少。

這份候選池**不限於 SIT**，目的是餵給兩個下游：
- **技術頻道（Albert Biahal，`@AlbertBiahal`）**：技術角度的深度解讀
- **音樂頻道（ChouAP Tunes，`@ChouAPTunes`）**：改編歌詞的素材，涵蓋 2026-12-11 定的四大類（技術現場、外部技術與科技資訊、科技業觀察如半導體供應鏈、股市與投資）

Albert 會自己看過這兩則候選、決定要不要真的設計成正式主題，所以你的角色是「幫他把候選整理清楚」，不是「幫他做最終決定」。

## 你要做的事

1. 讀 `trending-tech/_pipeline/_state/top_picks_<今天>.json`，裡面有 `top_picks` 陣列（長度 0～2，見上方說明），每個項目有 `id`、`title`、`url`、`source`、`final_score`、`appearance_count`、`appearances`（逐日分數明細）、`extra`。**如果 `top_picks` 是空陣列，代表這次沒有新候選，直接結束、不要開 PR**（不要為了湊數硬寫已經介紹過的項目）。
2. 對每一則：用 WebFetch 讀一下 `url` 本身，了解實際內容（不要只憑標題腦補）。
3. 在 `trending-tech/<今天日期>_<slug>/source.md` 寫一篇候選介紹（`<slug>` 是你自己取的英文 kebab-case 短名），結構如下（可參考 `daily-tools/` 底下任何一篇 `source.md` 的寫法風格，但章節要換成下面這套）：

   ```markdown
   # <標題>
   <!-- trending-tech-source-id: <該項目的 id 欄位，原封不動照抄，例如 gh_owner/repo 或 hn_12345> -->

   > 來源：<source 欄位對應的人話說法，例如「Hacker News」「GitHub Trending」「EE Times」>｜<url>
   > 熱度佐證：連續 N 天上榜（appearance_count），綜合分數 final_score

   ## 這是什麼

   （用自己的話摘要，不要整段複製原文——版權考量，摘要＋附連結即可）

   ## 為什麼值得關注（技術角度）

   （給 Albert Biahal 技術頻道用：技術上的重點、爭議點、或值得拆解的設計決策）

   ## 可以怎麼寫成歌（音樂角度）

   （給 ChouAP Tunes 用：這則新聞/話題裡有沒有情感張力、衝突、轉折，適合當歌詞切入點的「故事感」是什麼；屬於技術現場／外部技術資訊／科技業觀察／股市投資哪一類）

   ## 可延伸應用角度

   （如果要做成正式主題或歌曲，具體可以怎麼切）
   ```

4. 全部寫完後（1 則或 2 則，視 `top_picks` 實際長度），建立一個新分支（例如 `trending-tech/<今天日期>`），commit 這些新資料夾，**開一個 PR 到 content-hub 的 `main`**（標題例如 `trending-tech: <今天日期> 候選兩則`，只有 1 則時改成 `候選一則`）。**PR 內文一律用繁體中文**，格式固定如下，方便 Albert 在 LINE 通知上快速比對、不用點連結：

   ```markdown
   ## 摘要重點
   - **<第一則標題>**：<一句話中文摘要，講清楚重點是什麼、為什麼值得關注>
   - **<第二則標題，若只有一則則省略>**：<一句話中文摘要>
   ```

   不要用英文寫 PR 內文（這則通知會直接整段送進 Albert 的 LINE，混英文他要花額外力氣比對）。**不要直接 push 到 main，一定要走 PR 讓 Albert 審核。**
5. PR 開完就結束，不用等待或輪詢審核結果。

## 硬性規則（來自 `CLAUDE.md`，務必遵守）

- 這個 repo 是公開的：不放 API 金鑰／Token、不放任何二進位檔（圖片／影片）、不放還沒正式公開的識別碼
- 不要整段複製原文內容進 repo（版權），用自己的摘要＋附連結
- `trending-tech/<日期>_<slug>/` 只需要 `source.md` 一個檔案，不需要 `README.md`／`youtube_metadata.md`／`social_posts.md`，也不用回填 `_log/publish_log.md`（這是候選池，不是正式發布的主題）
- 如果 `top_picks_<今天>.json` 不存在（代表 `rank.py` 還沒跑或跑失敗），不要自己瞎猜數據，直接結束並在 PR 說明（或不開 PR）說明原因
- **一定要在每篇 `source.md` 的標題下面加 `<!-- trending-tech-source-id: ... -->` 這行**——這是 `rank.py` 用來排除「已經介紹過」項目的依據，漏掉的話下次排程可能又選到同一個項目（2026-12-18 跟 2026-12-21 曾經出現過這個問題，已經修好，但要靠這個標記才能持續生效）
