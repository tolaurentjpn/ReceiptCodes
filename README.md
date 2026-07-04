# ReceiptCodes

Tools for working with Japanese claims-system drug codes.

## MEDIS HOT master browser

Browse and export the official [MEDIS 医薬品HOTコードマスター](http://www2.medis.or.jp/hcode/index.html) (YJ ↔ レセプト電算 ↔ HOT13/HOT9 crosswalk).

### Setup

1. Download the latest HOT master ZIP from MEDIS:  
   [http://www2.medis.or.jp/hcode/index.html](http://www2.medis.or.jp/hcode/index.html)  
   (e.g. `hYYYYMMDD.zip` — standard form)

2. Place and extract it under `data/medis-hot/`:

```bash
cd data/medis-hot
# download h20260430.zip (or current month) into this folder
unzip h20260430.zip
python3 build_browse_data.py
python3 serve_browse.py
```

3. Open [http://127.0.0.1:8765/](http://127.0.0.1:8765/)

Search by YJ code, receipt code, product name, etc. Use **Export Excel** to download matching rows.

### License note

The HOT master is published by [MEDIS-DC](https://www2.medis.or.jp/hcode/index.html).  
Use outside healthcare institutions or redistribution may require a [使用許諾申請書](https://www.medis.or.jp/4_hyojyun/medis-master/riyou/index.html).  
**This repository does not include the master data files** — download them yourself.

## Requirements

- Python 3.9+
- Modern browser (for the HOT browser UI)
- Network access on first load (sql.js and SheetJS CDNs)
