# PTT CFP 板資產配置研究

爬取 PTT [CFP（財務規劃）板](https://www.ptt.cc/bbs/CFP/index.html) 全部文章，分析台灣鄉民的資產配置策略與趨勢。

## 數據規模

| 指標 | 數值 |
|------|------|
| 文章總數 | 18,914 篇 |
| 推文總數 | 254,147 則 |
| 時間跨度 | 2006 ~ 2026 |
| 分析範圍 | 2023-2026 年（近 3 年） |

## 主要發現

### 按資產規模的主流配置

| 資產級距 | 股票 | 債券 | 現金 | 說明 |
|----------|------|------|------|------|
| 1000 萬+ | 40-70% | 20-50% | 10% | 指數 ETF 為主，保守到均衡 |
| 500-1000 萬 | 40-70% | 20-40% | 10-30% | 視年齡和風險承受度調整 |
| 100-500 萬 | 60-90% | 0-20% | 10-20% | 偏積極，增貸投資常見 |
| 100 萬以下 | — | — | — | 先還債 → 存緊急預備金 → 再投資 |

### CFP 板最推薦標的

**台股 ETF**

| 排名 | 標的 | 類型 | 板友態度 |
|------|------|------|----------|
| 1 | 006208 富邦台50 | 市值型 | 最受推薦，費用率最低 |
| 2 | 0050 元大台50 | 市值型 | 經典選擇 |
| 3 | 00878 國泰永續高股息 | 高股息 | 有爭議，資深版友不推薦 |

**美股 ETF**

| 排名 | 標的 | 類型 | 板友態度 |
|------|------|------|----------|
| 1 | VTI | 全美股市 | 被動投資派首選 |
| 2 | VT | 全球股市 | 最分散，懶人配置首選 |
| 3 | VOO | S&P 500 | 巴菲特推薦 |
| 4 | VGIT | 中期美國公債 | ffaarr 推薦，波動 < 長債 |
| 5 | BND/BNDW | 債券 | 退休族或保守配置 |

### 五大趨勢（2023-2026）

1. **指數投資成為主流共識** — VT/VTI/0050/006208，不猜進出場
2. **高股息 ETF 熱潮但爭議大** — 配息 ≠ 報酬，資深版友普遍不推薦
3. **槓桿投資兩極化** — 正二在年輕族群流行，但退休前必須降槓
4. **增貸投資常態化** — 房貸利率 2-2.5% < 預期報酬 7-10%
5. **4% 提領率法則** — 退休所需 = 年支出 × 25

### 板友共識語錄

> **ffaarr（多啦王）**：「資產配置 > 標的選擇 > 稅務成本。股債以中期公債 50:50，20年來最大下跌才 20%」

> **dogalan**：「以大盤指數為主，VT/VTI/VOO。先留緊急備用金，再按風險承受度配股債」

> **SweetLee**：「把高股息的砍掉、把有債的砍掉，只剩市值型。被動投資就是在幫你省時間」

> **opm**：「睡得著為主。定存實在擋不了通貨膨脹」

完整分析報告見 [`data/cfp-allocation-report.md`](data/cfp-allocation-report.md)。

---

## 使用方式

### 安裝

```bash
cd ptt-cfp-scraper
python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
```

### 爬取

```bash
# 爬最近 10 頁
python -m ptt_cfp_scraper scrape --pages 10

# 全量爬取（單線程）
python -m ptt_cfp_scraper scrape --pages all

# 並行爬取（4 個 worker，速度快 4 倍）
python -m ptt_cfp_scraper scrape --workers 4
```

### 查看統計

```bash
python -m ptt_cfp_scraper stats
```

### 測試

```bash
pytest -v
```

## 技術棧

- Python 3.12
- httpx（HTTP 請求，帶 PTT over-18 cookie）
- beautifulsoup4（HTML 解析）
- typer（CLI）
- SQLite（儲存，WAL mode 支援並行寫入）

## 資料結構

```
data/cfp.db
├── articles (id, board, title, category, author, date, content, url, scraped_at)
├── comments (article_id, tag, author, content, date_str)
└── allocations (article_id, asset_level, asset_tier, allocation, instruments, strategy, source, context)
```

## 禮貌爬取

- 每次請求間隔 1-2 秒
- 單一 worker 不並行請求
- 合理 User-Agent

## License

MIT

---

*本專案僅供研究參考，不構成投資建議。*
