# MEDIS HOT Master — local browse

## Quick start

```bash
cd "/Users/thomas/Documents/Data science/ReceiptCodes/data/medis-hot"
python3 serve_browse.py
```

Opens **http://127.0.0.1:8765/** in your browser.

## What you can do

- Switch **HOT13** (full, ~59k rows) vs **HOT9** (summary, ~38k rows)
- Search by **YJ code**, **receipt code**, **HOT code**, **販売名**, **告示名称**, manufacturer, etc.
- Paginate 50–500 rows per page

## Files

| Path | Description |
|------|-------------|
| `h20260430/MEDIS20260430.TXT` | Original HOT13 master (Shift_JIS) |
| `h20260430/MEDIS20260430_HOT9.TXT` | Original HOT9 master (Shift_JIS) |
| `browse/MEDIS20260430_utf8.csv` | UTF-8 export (open in Excel / DuckDB) |
| `browse/MEDIS20260430_HOT9_utf8.csv` | UTF-8 HOT9 export |
| `browse/hot_master.db` | SQLite for fast search in the web UI |
| `browse/index.html` | Browser UI |

## Rebuild after updating the ZIP

```bash
python3 build_browse_data.py
python3 serve_browse.py --rebuild
```

## Official source

[http://www2.medis.or.jp/hcode/index.html](http://www2.medis.or.jp/hcode/index.html)
