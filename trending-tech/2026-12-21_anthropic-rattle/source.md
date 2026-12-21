# anthropics/rattle
<!-- trending-tech-source-id: gh_anthropics/rattle -->

> 來源：GitHub Trending｜https://github.com/anthropics/rattle
> 熱度佐證：連續 2 天上榜（appearance_count），綜合分數 240.0

## 這是什麼

Anthropic 釋出的研究預覽專案：一個語法類似 Rust、帶依賴型別（dependent types）的程式語言 Rattle，目標是寫出「可形式化驗證」的程式，驗證範圍一路到 x86 Linux 執行檔的位元組層級。函式帶 `requires`／`ensures` 契約，呼叫端必須證明前置條件，因此實作可省略執行期檢查（例如不做邊界檢查的 `Vec::at`）。repo 內含三塊：語言與編譯器（`rattle/`）、證明助理與型別理論 AnTT（`antt/`）、x86 與 Linux 的形式化模型（`x86-model/`）。作者明講動機之一是：當 LLM 寫的程式碼越來越多，需要能驗證它。README 標註「不維護、不接受貢獻」、未經資安稽核、不可用於正式環境。

## 為什麼值得關注（技術角度）

- 「驗證到機器碼」：MIR 有形式化語意，編譯後端逐一證明保持語意；但前端（原始碼到 MIR）仍是信任的一環，證明終點也只到 x86／Linux 模型，與真實硬體的吻合是測試而非證明。
- 目標是比 Rust 快約 10 倍的 debug 編譯、增量編譯 100ms 內，同時有接近 LLVM O3 的驗證後端。
- 展示項目：驗證過的 zlib 解壓縮（初步比 libdeflate 快約 1.5 倍）、ray tracer，以及把 Mathlib 大部分翻譯進 AnTT。
- 附 AI agent skills 與 AGENTS.md／CLAUDE.md，是「LLM 寫碼＋形式驗證」的實驗範本。

## 可以怎麼寫成歌（音樂角度）

類別：外部技術與科技資訊。張力在「機器寫的程式，誰來證明它是對的」——信任一路往下推，推到最後仍停在一個「模型」上。可寫成工程師對「驗證通過」四個字的又敬又疑：證明到了位元組，卻不敢說碰得到真實的晶片。

## 可延伸應用角度

- 技術頻道：拆解 `requires`／`ensures` 契約如何取代執行期檢查，以及信任邊界（trusted base）在哪。
- 與 SIT 驗證對照：形式驗證 vs 實機測試，各自能保證什麼、不能保證什麼。
- 音樂頻道：以「證明的終點是一個模型」為副歌概念。
