---
name: contexts-map-zh-tw
description: "依據第 2 步細分的限界上下文規格（terminology-manual/bounded-contexts.md）與第 3 步依上下文獨立鎖定的通用語言（terminology-manual/ubiquitous_language.md），無遺漏串接全部上下游依賴方向（U/D）並嚴密配置 9 大 DDD 上下文映射隔離與契約模式（OHS/PL、ACL 等），建立或更新 terminology-manual/contexts-map.md。[工作流第 4 步：事件風暴 → bounded-contexts-zh-tw → ubiquitous-language-zh-tw → contexts-map-zh-tw] 適用於繁體中文（台灣）請求。"
license: MIT
metadata:
  author: "Jinhan Han (pathcraft - Path Creator)"
  version: "1.2.0"
  language: "zh-TW"
---

# 上下文映射與整合契約產生器（`terminology-manual/contexts-map.md`）

## 目的與工作流定位
負責完整 DDD 流水線（**1. 事件風暴 → 2. 限界上下文識別 → 3. 通用語言精煉 → 4. 上下文映射（本 Skill）**）的 **最終第 4 步**。

以第 2 步（`bounded-contexts-zh-tw`）積極拆分的細粒度限界上下文節點，以及第 3 步（`ubiquitous-language-zh-tw`）100% 獨立隔離的領域詞彙表作為輸入，**在所有跨上下文連線（Edge）上無遺漏配置上下游依賴方向（Upstream/Downstream）、符合部署拓撲的非同步事件發佈（`Published Language`）、防腐層（`ACL`）、開放主機服務（`OHS`）與防越界紅線**，建立並維護活架構文件 **`terminology-manual/contexts-map.md`**。

### 為什麼要在最後第 4 步全面套用上下文映射？（專案開發的 3 大直接成果）
- 第 2 步積極切分邊界後，節點數與跨節點連線（Edge）必然大幅增加。
- 唯有在所有節點及其內部獨立語言（聚合、命令、領域事件、狀態列舉）定案後繪製映射圖，才能精準判斷**哪一道邊界需要模型轉譯（`ACL`）、哪一段流程該用非同步事件（`OHS + PL`）斷開耦合**，做到零遺漏。
- **專案開發時直接取得的 3 大工程成果**：
  1. **防腐層（`ACL`）與通訊介面骨架立即實作**：每條連線所需的 `Adapter`、`Translator/Mapper`、`Event Publisher/Consumer` 程式碼骨架直接導出。
  2. **徹底阻斷變更影響半徑（Blast Radius）**：外部服務或上游（`Upstream`）模型異動時，只需調整 `ACL` 內部轉換程式碼，下游核心領域邏輯完全不受影響。
  3. **契約先行平行開發與獨立測試**：先行凍結 API 與事件 Payload Schema（`Published Language`），不必等待上游實作完成，下游即可透過 `Mock` 與契約測試（`Contract Test`）平行開發。

### 活文件（Living Documentation）運作原則
- **預設輸出路徑**：若未另行指定，預設儲存至專案根目錄 `terminology-manual/contexts-map.md`。（無寫檔工具時，直接輸出可完整複製儲存的 Markdown。）
- **新建與更新模式**：檔案不存在時新建；已存在時保留既有連線與契約，套用模式轉換、新增連線或淘汰紀錄，並寫入 **第 7 節（演進變更紀錄）**。
- **與上游文件 100% 強一致對齊**：
  - 讀取 `terminology-manual/bounded-contexts.md` 中的**全部定案上下文節點、子域等級、外部系統與 Inbound/Outbound 契約**作為第一輸入。
  - 讀取 `terminology-manual/ubiquitous_language.md` 中的**第 5 節（跨上下文一詞多義）與第 7-2 節（領域事件名）**，確保本文件事件命名與 `ACL` 轉譯規則 **100% 一致**。
  - 若設計連線時發現過度雙向耦合或漏列事件，於 **第 6 節** 反向提出上游兩份文件的同步修訂建議。
- **禁止臆測與硬湊內容**：無依據的組織協作關係或執行期政策標註 `（假設）` 並移入 **第 4 節（待確認整合議題）**；確實不適用的區塊寫 `已確認，無`。
- **嚴禁範例污染**：絕不可將本 Skill 參考範例（`Sales`、`Shipping`、`Billing`、`PCI`、`HIPAA` 等）混入產出。

---

## 第 0 步：讀取上游產出並全量盤點連線（Edge）
挑選映射模式前，先把所有節點與連線無遺漏列清。

- **A. 存在上游文件（標準路徑）**：
  1. 從 `terminology-manual/bounded-contexts.md` 萃取所有限界上下文節點、子域分類（`Core`/`Supporting`/`Generic`）、Inbound/Outbound 契約與外部系統。
  2. 對照 `terminology-manual/ubiquitous_language.md` 的一詞多義（第 5 節）與正式過去式領域事件名稱（第 7-2 節）。
  3. 不需追問直接盤點全部連線產出初稿，並將上游未決的 `（假設）`、`未知`、`?` 與整合議題移入 **第 4 節**。
- **B. 僅提供自由描述或程式碼庫（無上游文件）**：
  - 建議先執行 `bounded-contexts-zh-tw` → `ubiquitous-language-zh-tw`；若使用者要求直接產出映射圖，僅一次打包詢問下列缺少資訊：
    1. 定案上下文清單與子域等級（`Core`/`Supporting`/`Generic`）
    2. 開發團隊結構（多團隊 vs 獨立開發者／單一小團隊）及是否有舊系統大泥球（`Big Ball of Mud`）
    3. 各上下文資料寫入權（Upstream）與消費訂閱方向（Downstream）——含匯出與全量覆寫還原等逆向流程
    4. 部署拓撲（分散式微服務 vs 單一行程模組化單體／本機單一 DB）與目前串接痛點

---

## 第 1 步：判別 9 大上下文映射模式（4 步推導 + 檢核矩陣）

判別 9 大上下文映射模式的核心基準不是技術堆疊，而是 **① 團隊間權力不對稱（協商籌碼） ② 溝通協調成本 ③ 核心子域（Core Domain）污染風險**。  
*（註：獨立開發者或單一小團隊專案中，以**下游消費上下文數量與變更耦合度**取代團隊人數判定上游供給策略，並於外部系統／舊系統邊界嚴格套用權力不對稱基準。）*

**細粒度架構 4 大隔離與契約鐵律（所有連線強制套用）**：
1. **依部署拓撲適配通訊與一致性策略（嚴防過度設計）**：僅在必須即時回傳強一致性結果的區段允許**同步呼叫（`REST` / `gRPC` / 內部唯讀介面）**，其餘狀態傳播一律以非同步領域事件（最終一致性）切斷時間與故障耦合：
   - **分散式微服務（MSA）**：`外部訊息佇列（Message Broker）+ Transactional Outbox`
   - **單一行程／模組化單體（含本機單一檔案 DB 如 SQLite）**：`行程內非同步事件匯流排（In-Process Event Bus）+ 本機 Outbox 資料表`（切勿盲目套用 Kafka/RabbitMQ）
2. **資料契約與弱 ID 參照（`Weak ID Reference`）**：明確定義 DTO／事件 Payload 核心 Schema；參照跨上下文標的時**嚴禁使用跨 Schema 實體外鍵（`FK`）或直接持有對方實體參照，必須使用弱 ID 值物件（如 `OrderId`）或本機唯讀快照欄位**。
3. **依部署拓撲適配容錯與補償策略（`Resilience & Compensation`）**：
   - **分散式 MSA**：`指數退避重試（Retry）+ 死信佇列（DLQ）+ 分散式補償交易（Saga）`
   - **模組化單體／本機 DB**：`本機重試 + 本機失敗事件（DLQ）資料表 + DB Savepoint 原子回滾（或補償事件）`
4. **防腐層（`ACL`）語言防禦與防越界紅線**：凡獨立語言有差異的邊界（特別是 `Core` 入口及外部／舊系統邊界）全面配置 `ACL`，並明定紅線：**「嚴禁跨上下文資料表直接 SQL JOIN」**、**「嚴禁直接 `import` 其他上下文的內部領域實體」**。

依 **Step 1 → Step 4** 順序判別每條連線，完整記錄所選模式的 **2 項必填要素** 與 **防越界紅線**。

### Step 1. 串接必要性與舊系統診斷
- **`Separate Ways`（各走各的路）**——*標記：圖中無實線連接（或虛線斷開）+ 第 5 節記為 `A ✕ B（斷開）`*
  - **適用條件**：協調串接成本高於各自重複實作成本，且皆非核心依賴（或現階段刻意暫緩執行期串接）。
  - **2 項必填要素**：1) **放棄整合的成本效益依據**；2) **完全斷開原則**（禁止任何 API 呼叫、事件訂閱、共用 DB 或共用領域函式庫）。
- **`Big Ball of Mud`（大泥球）**——*標記：`[Big Ball of Mud]` 隔離標籤*
  - **適用條件**：對接邊界混亂、模型糾纏的既有舊系統。
  - **2 項必填要素**：1) **實體／邏輯隔離邊界與禁止直連舊 DB JOIN**；2) **消費端入口強制搭配 `ACL`**。

### Step 2. 團隊關係與資料寫入權判別（對等協作 vs 上下游定方向）
#### 1）對等雙向關係（溝通成本極低，無 U/D 之分）
- **`Partnership`（夥伴關係）**——*標記：`Context A <--[Partnership]--> Context B`*
  - **2 項必填要素**：1) **無上下游方向的對等雙向標記**；2) **同步發版／共同 E2E 測試基準及邊界穩定後轉為 `OHS/PL` 或 `C/S` 的退場條件**。
- **`Shared Kernel`（`SK`，共享核心）**——*標記：`Context A <--[SK]--> Context B`*
  - **適用條件**：僅共享雙方語意與不變條件 100% 一致的不變值物件（VO）或基礎型別；嚴禁共享可變實體或聚合。
  - **2 項必填要素**：1) **最小明確共享範圍**（精確至檔案／套件／VO，確認排除 Entity／Aggregate）；2) **共同審批程序**（`CODEOWNERS` 雙簽 + 雙方整合測試全數通過）。

#### 2）非對稱上下游關係（絕大多數實務情境）——*標記：`Upstream(U) --> Downstream(D)`*
- 獨占資料**寫入（Write）權**並提供事件／介面的一方為 **`Upstream（U，上游）`**，訂閱或查詢消費的一方為 **`Downstream（D，下游）`**。
- 若同一對上下文在不同業務流程中**寫入主導權反轉**（例如：**快照匯出收集** vs **全量快照覆寫還原**），**嚴禁壓縮成單一箭頭**，必須在圖表與第 5 節契約表中拆成獨立反向列。
- **兩個 `Core` 核心上下文間禁止雙向同步循環耦合規則**：若積極拆分導致兩個 `Core` 上下文互相依賴，**絕對禁止雙向同步阻塞呼叫**；必須改為單向非同步事件鏈——由一方非同步發佈判定結果事件，更新另一方的本機唯讀快照欄位。

### Step 3. 上游（Upstream）供給策略判別
- **`Customer-Supplier`（`C/S`，客戶－供應商）**（下游僅 1~2 個內部上下文且可排程協商）：
  - **2 項必填要素**：1) **明確固定 `U → D` 方向**；2) **自動化契約驗證機制**（如消費者驅動契約測試 `Contract Test` + Backlog 需求反映程序）。
- **`Open Host Service`（`OHS`，開放主機服務）**（下游 ≥ 3 個上下文或面向外部多消費者）：
  - **2 項必填要素**：1) **標準通訊協定與版本向下相容／淘汰政策（Deprecation Policy）**；2) **建議與 `Published Language` 成對搭配**。
- **`Published Language`（`PL`，發佈語言）**（多上下文交換事件或標準 Payload，常與 `OHS` 成對配置）：
  - **2 項必填要素**：1) **中立且可機器驗證的 Schema 格式與版本**（Protobuf、Avro、OpenAPI、JSON Schema 等）；2) **嚴禁直接暴露上游內部資料表結構**。

### Step 4. 下游（Downstream）防禦策略判別
- **`Anti-Corruption Layer`（`ACL`，防腐層）**（下游為 `Core` 核心子域、第 3 步獨立語言有差異，或上游為外部／舊系統污染源）：
  - **2 項必填要素**：1) **轉譯與欄位捨棄規則**（對照 `ubiquitous_language.md` 明定上游詞彙／列舉如何對應至下游內部語言，以及在邊界直接捨棄哪些多餘欄位）；2) **強制配置於下游基礎設施／轉接器層內部**（`Adapter + Translator + Facade`）。
- **`Conformist`（`CF`，順從者）**（對上游無協商籌碼且無維持轉譯層之實益）：
  - **2 項必填要素**：1) **明確放棄轉譯並承擔上游變更連帶修改風險**；2) **確認下游屬於 `Supporting` 或 `Generic` 非核心子域（絕非 `Core`）**。

### 9 大模式快速判別檢核矩陣
| 判別問題 | 判斷結果 | 套用模式 |
|---|---|---|
| 各自獨立實作是否比串接整合更划算？ | 是 | `Separate Ways` |
| 是否為內部結構腐化、必須隔離的舊系統？ | 是 | `Big Ball of Mud`（+ 消費端 `ACL`） |
| 兩團隊是否必須對等共同規劃、同步部署？ | 是 | `Partnership` |
| 兩個緊密團隊是否必須共享極小不變核心值物件？ | 是 | `Shared Kernel (SK)` |
| 上游是否需同時服務 ≥ 3 個下游上下文／團隊？ | 是 | `OHS` + `Published Language (PL)` |
| 上游能否將下游需求排入 Backlog 並以契約保護？ | 是 | `Customer-Supplier (C/S)` |
| 無法與上游協商 + 必須保護我方 `Core` 核心子域或獨立語言？ | 是 | `Anti-Corruption Layer (ACL)` |
| 無法與上游協商 + 非核心子域（`Supporting`/`Generic`）想省下轉譯成本？ | 是 | `Conformist (CF)` |

---

## 第 2 步：產出 `terminology-manual/contexts-map.md`（標準輸出範本）
嚴格依循下方範本；確實不適用的區塊寫 `已確認，無`。

````markdown
# <專案名稱> 上下文映射（Context Map）與整合契約說明書

> 最後更新：<YYYY-MM-DD> | 文件目的：細粒度限界上下文間依賴方向、隔離模式與防越界紅線單一基準書  
> 工作流位置：1. 事件風暴 → 2. Bounded Contexts → 3. Ubiquitous Language → **4. Context Map（本文件）**  
> 輸入依據：`terminology-manual/bounded-contexts.md`、`terminology-manual/ubiquitous_language.md`

---

## Part A. 全局依賴關係與上下文映射圖（PM · 領域專家 · 工程師共通）

### 1. 全量連線（Edge）盤點與通訊·一致性總表
| # | Upstream（供給／寫入方） | Downstream（消費／訂閱方） | 通訊與一致性策略（同步唯讀介面·REST·gRPC / 非同步匯流排·訊息佇列·Outbox） | 交換資料契約（與詞彙表 7-2 完全一致的事件·DTO 與核心 Payload） | 套用模式（As-Is → To-Be） |
|---|---|---|---|---|---|
| 1 | `<上下文 A>` | `<上下文 B>` | `<非同步事件（Outbox · 最終一致性）/ 同步唯讀介面>` | `<PastTenseEvent { id, ... }>` | `<U: OHS/PL → D: ACL>` |

### 2. As-Is 上下文映射圖（現況誠實診斷）
> 如實呈現目前協作關係、舊系統大泥球（`Big Ball of Mud`）、刻意斷開（`Separate Ways`）與務實的 `Conformist`，不美化現況。  
> **Mermaid 相容性硬性規範**：**嚴禁使用 `A & B --> C` 等 `&` 多節點合併縮寫語法**，必須逐條撰寫個別連線以確保所有 Mermaid 檢視器正常解析。當連線超過 12 條或有橫跨全領域的備份／稽核節點時，請以 `subgraph` 劃分領域群組，或將橫切備份／稽核流程拆成獨立輔助 `mermaid` 區塊以維持可讀性。

```mermaid
flowchart LR
  A["<上下文 A (Core)>"] -->|"U: OHS/PL → D: ACL"| B["<上下文 B (Supporting)>"]
```

### 3. To-Be 上下文映射圖（目標架構演進藍圖）
> 呈現隨業務演進將緊密耦合或暫緩連線轉為鬆耦合非同步契約（`OHS+PL`、`ACL`）的目標架構。（若與現況完全相同，寫 `已確認，無`）  
> As-Is 中的所有上下文與外部系統節點除非明確淘汰，否則必須於 To-Be 完整保留；移除或合併的節點須於圖下以 1 行說明理由。

```mermaid
flowchart LR
  A["<上下文 A>"] -->|"U: OHS/PL → D: ACL"| B["<上下文 B>"]
```

### 4. 待確認整合與契約議題（Open Questions）
| 優先順序 | 相關上下文 | 模糊或衝突點 | 決策者 | 確認問題 |
|---|---|---|---|---|
| `<[高]/[中]/[低]>` | `<上下文 A ↔ B>` | `<（假設）項目或鎖定／一致性衝突>` | `<PM / 架構師 / 技術負責人>` | `<可用是／否或選項回答的問題>` |

---

## Part B. 逐條連線詳細整合契約與防越界紅線（工程師 · 架構師專用）

### 5. Context Mapping 連線詳細契約 · 容錯補償 · 防越界紅線
| 連線（`U --> D`） | 套用模式與選用理由（籌碼·溝通·污染風險） | 模式必填 2 要素 | 資料契約與參照規則（禁 `FK` · `Weak ID` / 快照） | 容錯與補償策略（MSA：`Retry·DLQ·Saga` / 本機·單體：`行程內匯流排·本機DLQ·Savepoint`） | 防越界紅線（Guardrail） |
|---|---|---|---|---|---|
| `<A --> B>` | `<模式名>` —— `<1 行依據>` | 1) `<必填要素 1>`<br>2) `<必填要素 2>` | `<DTO/Event Schema + 禁實體 FK · 弱 ID 或唯讀快照規則>` | `<符合部署拓撲的重試、失敗隔離與回滾／補償方式>` | `<例：嚴禁跨上下文資料表直接 SQL JOIN，嚴禁直接 import 內部實體>` |

### 6. 上游文件反向同步建議（如適用）
> 整理連線設計時發現的漏列事件、雙向耦合拆解事件或一詞多義轉譯補充項。（若已 100% 對齊，寫 `已確認，無`）
- `terminology-manual/bounded-contexts.md`：`<建議修訂項目或 已確認，無>`
- `terminology-manual/ubiquitous_language.md`：`<建議修訂項目或 已確認，無>`

### 7. 整合契約演進與變更紀錄（Living Changelog）
| 日期 | 變更類型 | 變更前 | 變更後 | 變更理由（觸發訊號） | 受影響契約與模組 |
|---|---|---|---|---|---|
| `<YYYY-MM-DD>` | `<初稿建立 / 新增連線 / 模式轉換>` | `<原模式>` | `<新模式>` | `<觸發原因>` | `<受影響範圍>` |
````

---

## 第 3 步：映射演進規則（更新模式）
更新 `terminology-manual/contexts-map.md` 時，確認下列訊號即刻反映並記入 **第 7 節**：
- **模式轉換（Pattern Shift）**：下游消費者增至 3 個以上時將 `C/S` 升級為 `OHS + PL`；`Partnership` 達成退場條件後轉為 `OHS + PL` 或 `C/S`。
- **防禦升級（Defense Upgrade）**：`Generic`/`Supporting` 升格為 `Core` 時，將 `Conformist` 替換為 `ACL`。
- **同步轉非同步隔離**：跨上下文同步呼叫發生連鎖故障風險時，改為 `OHS + PL` 非同步事件訂閱。
- **反向同步上游**：新增跨邊界事件或調整職責時，於 **第 6 節** 同步提出 `bounded-contexts.md` 與 `ubiquitous_language.md` 更新項。

---

## 第 4 步：輸出前自我檢查清單
儲存或輸出 `terminology-manual/contexts-map.md` 前逐項確認：

- [ ] **路徑正確且與上游 100% 對齊**：已儲存至 `terminology-manual/contexts-map.md`，涵蓋 `bounded-contexts.md` 所有上下文與外部系統節點，且事件名與 `ubiquitous_language.md` 第 7-2 節 100% 一致。
- [ ] **連線全數無遺漏**：包含匯出收集與全量覆寫還原等上下游主導權反轉流程，皆於第 1、2~3、5 節獨立分列。
- [ ] **拓撲適配、核心域解耦與 Mermaid 零錯誤**：徹底消除兩個 `Core` 間的雙向同步阻塞呼叫；依部署拓撲（分散式 MSA vs 模組化單體／本機 DB）開立相符的非同步與容錯方案；Mermaid 圖絕未使用 `&` 縮寫語法（超過 12 條連線時已用 `subgraph` 或輔助圖拆分）。
- [ ] **第 5 節契約四要素完備**：每條連線皆包含 ① 模式必填 2 要素 ② Payload 契約與 `Weak ID`／快照規則（禁實體 `FK`）③ 容錯補償策略 ④ 禁跨表 `JOIN` 與禁直接 `import` 內部實體紅線。
- [ ] **節點連續性與無範例污染**：As-Is 節點於 To-Be 無故不遺失，未確認項已標註 `（假設）` 列入第 4 節，且無 `Sales`、`Shipping`、`Billing`、`PCI`、`HIPAA` 範例殘留。
