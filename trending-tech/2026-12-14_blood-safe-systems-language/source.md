# anomalyco/blood

> 來源：GitHub Trending（近 3 天新建立 repo 中 star 最高者）｜https://github.com/anomalyco/blood
> 熱度佐證：連續 1 天上榜（appearance_count），綜合分數 100.0（原始 star 1,558）

## 這是什麼

Blood 是一個處於 pre-release 的系統程式語言（MIT 授權），主打：

- **零 `unsafe`**：編譯器、標準函式庫與工具都宣稱完全以安全的 Blood 寫成。
- **型別化的 effect／capability**：函式用 `needs` 宣告所需服務（如 `Fs`、`Net`、`Tasks`、`Arena`），用 `fails` 宣告可能的錯誤。
- **所有權與值語意、無 GC**：目標是可預測的記憶體使用與原生執行檔。
- **增量、以定義定址的編譯器**：型別檢查、所有權驗證與受影響測試希望在毫秒內重跑。
- **自舉（self-hosting）編譯器**：但原始碼尚未釋出，README 稱「下週」公開。

目前已提供五個以 Blood 寫成的 CLI 工具（`bgrep`、`bfd`、`bdu`、`bjq`、`bawk`，分別對標 ripgrep、fd、du、jq、awk），附帶專案自己的效能數字（例如 bfd 比 fd 快 1.88 倍，未經獨立驗證）。README 並未與 Rust 做比較。

## 為什麼值得關注（技術角度）

- 「零 unsafe 的系統語言」是強主張：底層如何做到不靠 unsafe 實作 allocator、FFI、並行？值得等原始碼公開後驗證。
- effect system 把 I/O 與錯誤變成型別簽章的一部分，對可測試性與權限收斂（capability）很有意義，與 SIT 自動化腳本的「最小權限」想法相通。
- 風險：compiler 未開源、benchmark 為自報、star 暴增可能含炒作成分，須保持懷疑。

## 可以怎麼寫成歌（音樂角度）

- 類別：**外部技術與科技資訊**。
- 故事張力：「承諾與兌現」——一個宣稱「完全沒有後門」的語言，與「下週才公開原始碼」的懸念；工程師對新語言的又期待又懷疑。
- 歌詞切入點：「zero unsafe」像一句誓言；每個工具都是對老前輩（grep、jq、awk）的致敬與挑戰。曲風可偏帶緊張感的電子搖滾。

## 可延伸應用角度

- 技術頻道：待原始碼公開後，實測 bgrep／bjq 對比 ripgrep／jq，並拆解 effect 系統設計；先做「一週後追蹤」較穩妥。
- 音樂頻道：寫成「新語言誓言」主題歌，副歌以「沒有 unsafe」為 hook。
- 建議觀察：下週原始碼是否真的釋出，作為是否升級為正式主題的判斷點。
