# walidboulanouar/freefall

> 來源：GitHub Trending（近 3 天新建立 repo 中 star 最高者）｜https://github.com/walidboulanouar/freefall
> 熱度佐證：連續 3 天上榜（appearance_count），綜合分數 420.0

## 這是什麼

Freefall 是一個開源（MIT）的「語音＋螢幕」代理程式：使用者用說的，它看著螢幕，再用滑鼠鍵盤代為操作。主要版本是 macOS 14+（Apple silicon）選單列 App，用 push-to-talk（預設 ⌃Space）觸發，有 Dry-run、Background、Drive、Guide 四種模式；Windows／Linux 仍在預覽階段。README 自稱是「OpenAI Skydive 的第一名開源替代品」，這個說法頁面上沒有佐證。撰寫時約 27.5k star、4.8k fork。

架構上：螢幕串流與語音進入規劃模型，一行輸出一個指令；較快的決策模型回答簡單是非題；每個指令先過安全閘門再由執行器操作電腦，新畫面再回饋給規劃模型。支援 OpenAI、Anthropic、Gemini、OpenRouter 與 Ollama 等本地模型，並提供 MCP server 讓 Claude Code、Cursor 等其他代理呼叫它。

## 為什麼值得關注（技術角度）

- **電腦操作代理的開源化**：同類功能多是閉源產品，這裡把「感知（螢幕擷取）→ 規劃 → 安全閘門 → 執行」的流程攤開，可拆解。
- **延遲設計**：模型還在輸出時動作就開始執行（串流式執行）、簡單指令（如「往下捲」）完全不呼叫模型。但文中的延遲數字（例如 23 ms p50）來自作者在 M1 Pro、模擬 App 上的離線測試，不含模型時間，需持保留態度。
- **安全與隱私**：寄出、刪除、付款、輸入憑證前會詢問，Esc 兩下緊急停止；但螢幕、語音與當前 App 文字會送到使用者選的模型供應商，只有本地模型才完全留在本機。
- **爭議點**：star 數在數天內從約 1.6k 衝到 2.5 萬，成長曲線陡峭，值得查證是否異常；macOS 版未做 Apple Developer ID 簽章，使用者要繞過 Gatekeeper；Live mode 的 OpenAI Realtime 後端尚未對真實 API 跑過。
- 與 SIT／自動化實戰的關聯：「讓 AI 代操 GUI」可對照測試儀器、治具軟體的自動化。

## 可以怎麼寫成歌（音樂角度）

類別：**外部技術與科技資訊**。

- 張力：「對電腦說一句話，它自己動手」的便利，對上「把整個螢幕交給 AI 看」的不安；「按 Esc 兩下就能喊停」是很具象的歌詞意象。
- 故事感：工程師每天重複點擊的瑣事，終於有人替你點；但你敢不敢把付款畫面也讓它看？
- 轉折：開源免費 vs. 短時間暴紅的星星數字，是真實熱度還是泡沫。

## 可延伸應用角度

- 技術頻道：實測 Dry-run 模式，跑一段儀器軟體或報表操作，檢視安全閘門的觸發時機；或拆解其 MCP server 如何被 Claude Code 呼叫。
- 技術頻道：star 暴增的查證方法（時間序列、fork／issue 比例）。
- 音樂頻道：以「你說，它點」為副歌主題，寫一首關於把操作權交出去的歌。
