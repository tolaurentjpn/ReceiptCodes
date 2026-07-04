# ReceiptCodes

Japanese claims-system code references and tools for database studies.

## Contents

| Path | Description |
|------|-------------|
| [`red-blood-cell-transfusion-japan.md`](red-blood-cell-transfusion-japan.md) | RBC transfusion codes (YJ, ATC, K920) and **transfusion dependence** definitions for myelofibrosis anemia studies |
| [`data/medis-hot/`](data/medis-hot/) | Local browser for the MEDIS 医薬品HOTコードマスター (YJ ↔ receipt code crosswalk) |

## RBC transfusion (myelofibrosis)

See [`red-blood-cell-transfusion-japan.md`](red-blood-cell-transfusion-japan.md) for:

- Core YJ codes for packed / washed / thawed RBC products
- ATC `B05AX01`
- Procedure code `K920`
- Unit weighting (`*-LR-1` = 1 unit, `*-LR-2` = 2 units)
- Rolling 12-week TD / TR / TI definitions (IWG-ELN aligned)

## MEDIS HOT master browser

Browse and export the official HOT code master (YJ, レセプト電算, HOT13/HOT9).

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
