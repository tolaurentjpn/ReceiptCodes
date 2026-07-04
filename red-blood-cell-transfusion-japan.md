# Red Blood Cell Transfusion — Japanese Claims System Codes

Reference code list for identifying **red blood cell (RBC) transfusion** and measuring **transfusion dependence** in Japanese administrative claims databases (NDB, DPC/DPCDB, JMDC, and related receipt-based datasets).

**Study use case:** anemia in **myelofibrosis (MF)** — quantify RBC units over time to classify transfusion dependence (TD), transfusion requiring (TR), and transfusion independent (TI).

**Last updated:** 2026-06-08  
**Primary sources:** [Japanese Red Cross Society (JRC) fee/product tables](https://www.jrc.or.jp/mr/transfusion/mfee/), [KEGG MEDICUS](https://www.kegg.jp/kegg/medicus/), [WHO ATC/DDD Index](https://atcddd.fhi.no/atc_ddd_index/?code=B05AX01), [IWG-MRT/ELN 2013 MF criteria](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828070/), [2024 IWG-ELN MF anemia criteria](https://ashpublications.org/blood/article/144/17/1813/517301/Proposals-for-revised-International-Working-Group)

---

## 1. Scope and definitions

### 1.1 MF anemia study — recommended product scope

For MF-related anemia, use **packed / washed / thawed erythrocyte products only** (core list in §6.1). These are the products used for chronic anemia management.

| Include | Exclude for MF anemia |
|---------|------------------------|
| `人赤血球液`, `洗浄人赤血球液`, `解凍人赤血球液` (+ irradiated variants) | Platelets, FFP/plasma, albumin |
| | `合成血液` (neonatal exchange transfusion) |
| | `人全血液` (rare in adult MF; adds plasma/platelets) |
| | `K920-2` transfusion management fee without product |
| | Autologous banking / procedure-only `K920` without `IY` product |

**Exclude** (not RBC transfusion): platelet products, FFP/plasma (`新鮮凍結血漿`), albumin, cryoprecipitate, autologous blood banking fees alone, and transfusion-management fees without product administration.

### 1.2 Japanese RBC unit convention

| Product size | Source blood | Packed RBC volume | **Japanese units** |
|--------------|--------------|-------------------|--------------------|
| `*-LR-1`, `*-1` (200 mL source) | 200 mL donation | ~140 mL | **1 unit** |
| `*-LR-2`, `*-2` (400 mL source) | 400 mL donation | ~280 mL | **2 units** |

One Japanese unit (~140 mL) ≈ half a US/UK standard unit (~280 mL). IWG trial definitions count **units transfused**, not bags — weight 400 mL-source products as **2 units** each.

### 1.3 Transfusion dependence definitions (clinical → claims)

| Definition | Threshold | Window | Notes |
|------------|-----------|--------|-------|
| **IWG-MRT / ELN 2013** (trial enrollment) | ≥ **6 units** PRBC | 12 weeks before enrollment | Also requires Hb < 8.5 g/dL (85 g/L), no bleeding/treatment-induced anemia; most recent transfusion within 28 days |
| **IWG-ELN 2024** (revised trial) | ≥ **3 units** RBC | 12 weeks before enrollment | Reflects restrictive transfusion practice; no Hb threshold in simplified TDA definition |
| **Claims — Medicare MF study** | ≥ **6 transfusion claims** on separate dates | Any rolling **12-week** window within landmark period | Each claim ≈ 1 transfusion episode; landmark = 180 days post-anemia index |
| **Claims — German MF study** | ≥ **3 transfusion events** | Any rolling **12-week** window | Within 180-day landmark after first anemia treatment |
| **Claims — MOMENTUM trial mirror** | ≥ **6 transfusion claims** | **3 months** (12 weeks) pre-index | Used in US commercial claims analyses |

**Recommended for Japanese claims (unit-based, primary):**

> **Transfusion dependent (TD):** ≥ **3 Japanese RBC units** (sensitivity: ≥ **6 units**) in any rolling **84-day (12-week)** window.  
> **Transfusion requiring (TR):** ≥ 1 unit but below TD threshold in the assessment window.  
> **Transfusion independent (TI):** 0 units in the assessment window.

Use the **2024 IWG-ELN (≥ 3 units / 12 weeks)** as the primary definition; report **≥ 6 units / 12 weeks** (2013 IWG) as a sensitivity analysis to align with older trial literature.

---

## 2. Code systems in Japanese claims data

| Code type | Japanese name | Digits | Where in claims data | Role for RBC transfusion |
|-----------|---------------|--------|----------------------|--------------------------|
| **YJ code** | 個別医薬品コード (YJコード) | 12 | `IY` (医薬品) records; DPC EF drug files | **Primary identifier** for specific blood products |
| **Receipt computer code** | レセプト電算コード | 9 | Same drug records (often alongside YJ) | Billing code; starts with `6` for drugs |
| **Drug price code** | 薬価基準収載医薬品コード (YK) | 9 | Master tables | For 銘柄別収載 products, equals first 9 digits of YJ |
| **Procedure code** | 診療行為コード (K-code) | Variable | `SI` / `SIN` (診療行為) records; DPC Form 1 / EF | Identifies transfusion **procedure** (not product type) |
| **ATC code** | ATC分類 | 7 | External drug dictionaries; sometimes linked via YJ master | International drug classification |

> **Study tip (DPC/NDB):** RBC exposure is best captured from **drug (`IY`) records** using YJ codes below. Procedure code `K920` confirms a transfusion was billed but does **not** distinguish RBC from platelets or plasma. In DPC receipts, the same event may appear in both `SI`/`IY` and `CD` tables — avoid double counting.

---

## 3. ATC codes

| ATC code | Name (EN) | Name (JA context) | Notes |
|----------|-----------|-------------------|-------|
| **B05AX01** | Erythrocytes | 赤血球（エリスロサイト） | **Primary ATC code for RBC products** |
| B05AX | Other blood products | その他血液製剤 | Parent group |
| B05A | Blood and related products | 血液及び関連製品 | |
| B05 | Blood substitutes and perfusion solutions | 血液代用物質・灌流用溶液 | |
| B | Blood and blood forming organs | 血液・造血器系 | |

**Related ATC codes (not RBC — exclude unless intended):**

| ATC code | Name | Product type |
|----------|------|--------------|
| B05AX02 | Thrombocytes | Platelets |
| B05AX03 | Blood plasma | Plasma / FFP |
| B05AX04 | Stem cells from umbilical cord blood | Cord blood |

No WHO defined daily dose (DDD) is established for `B05AX01` due to wide dosing variability.

**Mapping note:** Japanese blood products are biological products billed via the drug fee schedule. ATC codes are typically applied through **YJ-to-ATC crosswalk tables** (e.g., KEGG, MDV, or institutional masters), not always stored directly in raw claims extracts.

---

## 4. Procedure codes (診療行為コード)

### 4.1 Primary transfusion procedures

| Code | Name (JA) | Name (EN) | Relevance to RBC |
|------|-----------|-----------|------------------|
| **K920** | 輸血 | Transfusion | Main transfusion procedure fee; includes saved homologous blood (`保存血液輸血`) used for RBC |
| K920-2 | 輸血管理料 | Transfusion management fee | Facility-level monthly fee; **not** a product administration |
| K920-2-1 | 輸血適正使用加算 | Appropriate-use add-on | Quality metric; not product-specific |
| K920-2-2 | 貯血式自己血輸血管理体制加算 | Pre-deposit autologous blood add-on | Autologous banking |
| K910-5 | 胎児輸血術 | Fetal intrauterine transfusion | Specialized fetal RBC transfusion |
| M005 | 血液照射 | Blood irradiation | Irradiation fee (often prior to transfusion) |

### 4.2 K920 subcategories (fee schedule)

| Subcategory | Description | Typical RBC relevance |
|-------------|-------------|----------------------|
| 2. 保存血液輸血 | Homologous stored blood transfusion | **Yes** — standard RBC/platelet route |
| 1. 自家採血輸血 | Autologous blood transfusion | Sometimes RBC |
| 3. 自己血貯血 | Pre-deposit autologous storage | Storage fee |
| 4. 自己血輸血 | Autologous transfusion | Sometimes RBC |
| 5. 希釈式自己血輸血 | Hemodilutional autologous | Intraoperative |
| 6. 交換輸血 | Exchange transfusion | **Yes** — neonatal / specialized |

### 4.3 Related bundled test codes (billed with K920)

| Code | Test | Points (approx.) |
|------|------|------------------|
| K920 | ABO + Rh blood typing (with transfusion) | 54 |
| K920 | Irregular antibody screen | 197 |
| K920 | Crossmatch (per bag) | 30 |
| K920 | Indirect Coombs | 47 |
| K920 | Computer crossmatch | 30 |

### 4.4 DPC-specific note

In DPC aggregate reporting, cases with **only** `K920`, `K920-2`, or `K923` (intraoperative autologous recovery) are often classified as **no surgery**. `K920` is also used as a process variable for transfusion in DPC EF files alongside drug records.

---

## 5. Drug / product codes (YJ codes)

All products below are manufactured by **日本赤十字社** under the current LR (leukocyte-reduced) product line.  
**薬効分類番号:** `6342` (血液成分製剤) for RBC components; `6341` (全血製剤) for whole blood.

### 5.1 Core RBC products — `人赤血球液` (packed RBC)

| Product (JA) | Brand (日赤) | Abbrev. | YJ code | Volume / unit | ATC |
|--------------|--------------|---------|---------|---------------|-----|
| 赤血球液-LR | 赤血球液-LR「日赤」 | RBC-LR-1 | **6342405X3031** | 200 mL source (~140 mL RBC) | B05AX01 |
| 赤血球液-LR | 赤血球液-LR「日赤」 | RBC-LR-2 | **6342405X4038** | 400 mL source (~280 mL RBC) | B05AX01 |
| 照射赤血球液-LR | 照射赤血球液-LR「日赤」 | Ir-RBC-LR-1 | **6342410X3032** | 200 mL source | B05AX01 |
| 照射赤血球液-LR | 照射赤血球液-LR「日赤」 | Ir-RBC-LR-2 | **6342410X4039** | 400 mL source | B05AX01 |

**Generic name (薬価基準名):** `人赤血球液`  
**KEGG DRUG:** D08821

---

### 5.2 Washed RBC — `洗浄人赤血球液`

| Product (JA) | Brand (日赤) | Abbrev. | YJ code | Volume / unit | ATC |
|--------------|--------------|---------|---------|---------------|-----|
| 洗浄赤血球液-LR | 洗浄赤血球液-LR「日赤」 | WRC-LR-1 | **6342408X5020** | 200 mL source | B05AX01 |
| 洗浄赤血球液-LR | 洗浄赤血球液-LR「日赤」 | WRC-LR-2 | **6342408X6026** | 400 mL source | B05AX01 |
| 照射洗浄赤血球液-LR | 照射洗浄赤血球液-LR「日赤」 | Ir-WRC-LR-1 | **6342415X5020** | 200 mL source | B05AX01 |
| 照射洗浄赤血球液-LR | 照射洗浄赤血球液-LR「日赤」 | Ir-WRC-LR-2 | **6342415X6026** | 400 mL source | B05AX01 |

**Generic name:** `洗浄人赤血球液`  
**KEGG DRUG:** D08822

---

### 5.3 Frozen-thawed RBC — `解凍人赤血球液`

| Product (JA) | Brand (日赤) | Abbrev. | YJ code | Volume / unit | ATC |
|--------------|--------------|---------|---------|---------------|-----|
| 解凍赤血球液-LR | 解凍赤血球液-LR「日赤」 | FTRC-LR-1 | **6342403X5027** | 200 mL source | B05AX01 |
| 解凍赤血球液-LR | 解凍赤血球液-LR「日赤」 | FTRC-LR-2 | **6342403X6023** | 400 mL source | B05AX01 |
| 照射解凍赤血球液-LR | 照射解凍赤血球液-LR「日赤」 | Ir-FTRC-LR-1 | **6342413X5020** | 200 mL source | B05AX01 |
| 照射解凍赤血球液-LR | 照射解凍赤血球液-LR「日赤」 | Ir-FTRC-LR-2 | **6342413X6027** | 400 mL source | B05AX01 |

---

### 5.4 Exchange-transfusion products (contain RBCs) — optional

| Product (JA) | Brand (日赤) | Abbrev. | YJ code | Volume / unit | ATC |
|--------------|--------------|---------|---------|---------------|-----|
| 合成血液-LR | 合成血液-LR「日赤」 | BET-LR-1 | **6342402X5022** | ~150 mL (RBC + plasma) | B05AX01 |
| 合成血液-LR | 合成血液-LR「日赤」 | BET-LR-2 | **6342402X6029** | ~300 mL | B05AX01 |
| 照射合成血液-LR | 照射合成血液-LR「日赤」 | Ir-BET-LR-1 | **6342414X5025** | ~150 mL | B05AX01 |
| 照射合成血液-LR | 照射合成血液-LR「日赤」 | Ir-BET-LR-2 | **6342414X6021** | ~300 mL | B05AX01 |

**Indication:** ABO incompatibility hemolytic disease of the newborn (exchange transfusion).

---

### 5.5 Whole blood (optional broad definition)

| Product (JA) | Brand (日赤) | Abbrev. | YJ code | Volume / unit | ATC |
|--------------|--------------|---------|---------|---------------|-----|
| 人全血液-LR | 人全血液-LR「日赤」 | WB-LR-1 | **6341403X5020** | 200 mL | B05AX01* |
| 人全血液-LR | 人全血液-LR「日赤」 | WB-LR-2 | **6341403X6026** | 400 mL | B05AX01* |
| 照射人全血液-LR | 照射人全血液-LR「日赤」 | Ir-WB-LR-1 | **6341404X3021** | 200 mL | B05AX01* |
| 照射人全血液-LR | 照射人全血液-LR「日赤」 | Ir-WB-LR-2 | **6341404X4028** | 400 mL | B05AX01* |

\*Whole blood contains RBCs plus plasma and platelets; use only if whole-blood transfusion should be included.  
**薬効分類番号:** `6341` (全血製剤)  
**KEGG DRUG:** D06467

---

## 6. Master code lists for database queries

### 6.1 Core RBC YJ codes (16 products)

```
6342405X3031
6342405X4038
6342410X3032
6342410X4039
6342408X5020
6342408X6026
6342415X5020
6342415X6026
6342403X5027
6342403X6023
6342413X5020
6342413X6027
```

### 6.2 Extended (core + exchange transfusion)

Add to core list:

```
6342402X5022
6342402X6029
6342414X5025
6342414X6021
```

### 6.3 Broad (extended + whole blood)

Add to extended list:

```
6341403X5020
6341403X6026
6341404X3021
6341404X4028
```

### 6.4 SQL / regex patterns (use with caution)

| Pattern | Matches | Risk |
|---------|---------|------|
| `6342405%`, `6342410%`, `6342408%`, `6342415%`, `6342403%`, `6342413%` | Core RBC products | Low |
| `6342402%`, `6342414%` | Exchange blood | Low |
| `6341403%`, `6341404%` | Whole blood | Low |
| `63424%` | **All** blood components incl. FFP & platelets | **High — overcapture** |
| `6342%` | All 6342 biological blood products | **High — overcapture** |

### 6.5 Procedure code list (supplementary)

```
K920
K910-5
```

---

## 7. Measuring transfusion amount and dependence (MF anemia)

### 7.1 Myelofibrosis cohort identification

| Code system | Code | Description |
|-------------|------|-------------|
| ICD-10 | **D47.4** | Osteomyelofibrosis / myelofibrosis with myeloid metaplasia (primary MF) |
| ICD-10 | D47.1 | Chronic myeloproliferative disease (may include PMF — verify locally) |
| ICD-10 | C94.4 | Acute panmyelosis with myelofibrosis (distinct entity — usually **exclude**) |
| ICD-10 | D75.81 | Myelofibrosis (secondary, e.g. post-MPN) — used in some US claims studies |
| Receipt disease name | `骨髄線維症` etc. | Map via [MEDIS 標準病名マスター](http://www2.medis.or.jp/stdcd/byomei/) to receipt 傷病名コード |

**Suggested MF cohort algorithm (claims):** ≥ 1 inpatient or ≥ 2 outpatient claims with D47.4 (or D47.1) on separate dates within 90 days, excluding C94.4.

---

### 7.2 Data source and fields for RBC amount

| Database | Table / file | Key fields | Notes |
|----------|--------------|------------|-------|
| NDB | `IYA` (医薬品) | `医薬品コード` (YJ), `診療年月日`, `数量` / `使用量` | Primary source for **units** |
| NDB | `SIN` / `SI` (診療行為) | `診療行為コード` = K920, `診療年月日` | Episode date; does not give units |
| DPC | EF file `IY` | Drug code, administration date, quantity | Daily drug records during admission |
| DPC | Form 1 / CD | May duplicate `IY` | **Deduplicate** before summing |

**Primary metric:** weighted RBC **units** from `IY`/`IYA` records, not raw bag count alone.

---

### 7.3 YJ code → unit weight mapping

Apply per `IY` record: `weighted_units = 数量 × unit_weight`.

| YJ code | Product | `unit_weight` |
|---------|---------|---------------|
| 6342405X3031 | 赤血球液-LR「日赤」 RBC-LR-1 | **1** |
| 6342405X4038 | 赤血球液-LR「日赤」 RBC-LR-2 | **2** |
| 6342410X3032 | 照射赤血球液-LR Ir-RBC-LR-1 | **1** |
| 6342410X4039 | 照射赤血球液-LR Ir-RBC-LR-2 | **2** |
| 6342408X5020 | 洗浄赤血球液-LR WRC-LR-1 | **1** |
| 6342408X6026 | 洗浄赤血球液-LR WRC-LR-2 | **2** |
| 6342415X5020 | 照射洗浄赤血球液-LR Ir-WRC-LR-1 | **1** |
| 6342415X6026 | 照射洗浄赤血球液-LR Ir-WRC-LR-2 | **2** |
| 6342403X5027 | 解凍赤血球液-LR FTRC-LR-1 | **1** |
| 6342403X6023 | 解凍赤血球液-LR FTRC-LR-2 | **2** |
| 6342413X5020 | 照射解凍赤血球液-LR Ir-FTRC-LR-1 | **1** |
| 6342413X6027 | 照射解凍赤血球液-LR Ir-FTRC-LR-2 | **2** |

If `数量` is missing or zero, impute **1 bag** per record (flag as sensitivity analysis).

---

### 7.4 Unit aggregation over time

**Step 1 — Build transfusion events**

```
For each patient:
  Select IYA/IY records where 医薬品コード IN (§6.1 core YJ list)
  Compute weighted_units per record (§7.3)
  Group by 診療年月日 → daily_units = SUM(weighted_units) per date
```

**Step 2 — Rolling 12-week (84-day) windows**

For each candidate index date *t* (e.g., MF diagnosis, start of JAK inhibitor, or anemia treatment):

```
window_units(t) = MAX over all [t-84, t] subwindows of SUM(daily_units)
```

**Step 3 — Classify transfusion status at *t***

| Status | Primary rule (2024 IWG-ELN aligned) | Sensitivity rule (2013 IWG / Medicare) |
|--------|-------------------------------------|--------------------------------------|
| **TD** | `window_units(t) ≥ 3` | `window_units(t) ≥ 6` |
| **TR** | `0 < window_units(t) < 3` | `0 < window_units(t) < 6` |
| **TI** | `window_units(t) = 0` | same |

**Alternative (claim-episode based):** count days with ≥ 1 RBC `IY` record; TD if ≥ 6 distinct transfusion dates in any 84-day window (Medicare MF approach). This typically **underestimates** units when multiple bags are given per visit — prefer unit-weighted approach above.

---

### 7.5 Suggested study design for MF transfusion dependence

| Element | Recommendation |
|---------|----------------|
| Index date | MF diagnosis date (first D47.4 claim) **or** first anemia-treatment date |
| Landmark period | 180 days after index (allows 12-week rolling assessment + wash-in) |
| Baseline transfusion assessment | Rolling 84-day window ending at landmark end (or at treatment start) |
| Outcomes follow-up | From day 181+ to avoid immortal-time bias |
| Continuous exposure | Monthly / quarterly `rolling_12wk_units` as time-varying covariate |
| Hb adjustment (optional) | Link laboratory claims if available; 2013 IWG requires Hb < 8.5 g/dL — usually **not** reproducible in claims alone |

**Time-varying TD:** Re-evaluate rolling 12-week unit sum at each month; a patient can move TI → TR → TD over follow-up.

---

### 7.6 Pseudocode (SQL-like)

```sql
-- Weighted units per administration record
WITH rbc_admin AS (
  SELECT
    patient_id,
    service_date,
    yj_code,
    COALESCE(quantity, 1) AS bags,
    COALESCE(quantity, 1) * unit_weight AS weighted_units
  FROM iya_records
  JOIN yj_unit_weights USING (yj_code)   -- §7.3
  WHERE yj_code IN (/* §6.1 core list */)
),

daily AS (
  SELECT patient_id, service_date, SUM(weighted_units) AS daily_units
  FROM rbc_admin
  GROUP BY 1, 2
),

-- Rolling 12-week sum for each patient-date
rolling AS (
  SELECT
    d1.patient_id,
    d1.service_date AS anchor_date,
    SUM(d2.daily_units) AS units_12wk
  FROM daily d1
  JOIN daily d2
    ON d1.patient_id = d2.patient_id
   AND d2.service_date BETWEEN d1.service_date - 84 AND d1.service_date
  GROUP BY 1, 2
)

SELECT
  patient_id,
  anchor_date,
  units_12wk,
  CASE
    WHEN units_12wk >= 3 THEN 'TD'   -- primary (2024 IWG-ELN)
    WHEN units_12wk >= 1 THEN 'TR'
    ELSE 'TI'
  END AS transfusion_status
FROM rolling;
```

---

### 7.7 Deduplication and data quality checks

| Issue | Action |
|-------|--------|
| Duplicate `IY` + `CD` records (DPC) | Keep one source or dedupe on `patient_id + date + yj_code` |
| `数量` = 0 or null | Impute 1 bag; run sensitivity excluding these |
| Outpatient vs inpatient transfusion | Both valid; use all care settings |
| Platelet given same day | Excluded by YJ filter; do not use `K920` alone |
| Pre-MF transfusions | Restrict window to post-MF diagnosis if defining MF-related dependence |

### 7.8 Combining with procedure codes

| Approach | Sensitivity | Specificity | Comment |
|----------|-------------|-------------|---------|
| YJ unit sum (§7.3–7.4) | High | High | **Recommended for TD amount** |
| K920 claim count | Moderate | Low | Episode proxy; misses product type and bag size |
| YJ + K920 | Moderate | Highest | Use YJ for units; K920 only to validate event dates |

### 7.9 DPC EF file

DPC discharge data includes daily blood product administration in EF (claims) files. Reconstruct `daily_units` from EF `IY` records with administration dates — same unit-weighting logic applies.

---

## 8. Products explicitly excluded from RBC definition

| Product | YJ code (example) | ATC | Reason |
|---------|-------------------|-----|--------|
| 新鮮凍結血漿-LR | 6342406X9026 (480 mL) | B05AX03 | Plasma, not RBC |
| 濃厚血小板-LR | 6342407X… | B05AX02 | Platelets |
| 照射濃厚血小板-LR | 6342409X… | B05AX02 | Platelets |
| アルブミン製剤 | various | B05AA | Colloid, not transfusion |

---

## 9. References

### Codes and fee schedule
1. Japanese Red Cross Society. [薬価・診療報酬｜輸血の実施](https://www.jrc.or.jp/mr/transfusion/mfee/) (product prices and K920 fee schedule)
2. Japan Society for Transfusion Medicine and Cell Therapy. [診療報酬（輸血関連）](https://yuketsu.jstmct.or.jp/medical/medicine_and_medical_information/fee/)
3. WHO Collaborating Centre for Drug Statistics Methodology. [ATC: B05AX01 erythrocytes](https://atcddd.fhi.no/atc_ddd_index/?code=B05AX01)
4. KEGG MEDICUS — individual product YJ codes (e.g., [赤血球液-LR](https://www.kegg.jp/medicus-bin/japic_med?japic_code=00063085))

### MF transfusion dependence definitions
5. Tefferi A, et al. Revised IWG-MRT/ELN response criteria for myelofibrosis (2013). [PMC4828070](https://pmc.ncbi.nlm.nih.gov/articles/PMC4828070/) — TD = ≥ 6 units / 12 weeks, Hb < 8.5 g/dL
6. Mesa RA, et al. Proposals for revised IWG-ELN criteria for anemia response in MF (2024). [*Blood* 2024](https://ashpublications.org/blood/article/144/17/1813/517301/Proposals-for-revised-International-Working-Group) — TDA = ≥ 3 units / 12 weeks

### Claims-database operationalizations
7. Parasuraman S, et al. Medicare MF study — TD = ≥ 6 transfusion claims in any 12-week window. [PMC11607217](https://pmc.ncbi.nlm.nih.gov/articles/PMC11607217/)
8. German AOK MF anemia study — TD = ≥ 3 transfusions in 12 weeks. [*Ann Hematol* 2026](https://link.springer.com/article/10.1007/s00277-026-07033-w)

### Japanese database methods
9. Yasunaga H. Updated information on the Diagnosis Procedure Combination data. *Ann Clin Epidemiol.* 2024. [PMC11668689](https://pmc.ncbi.nlm.nih.gov/articles/PMC11668689/)
10. NIPH. Notes on duplicate counting across SI/IY/TO and CD tables in NDB DPC receipts. *J Health Sci.* 2019;68(2). [PDF](https://www.niph.go.jp/journal/data/68-2/201968020011.pdf)

---

## 10. Changelog

| Date | Change |
|------|--------|
| 2026-06-08 | Initial version — JRC/KEGG product codes, K920 procedures, ATC B05AX01 |
| 2026-06-08 | Added MF anemia focus — transfusion dependence definitions, unit weighting, rolling 12-week algorithm, TD/TR/TI classification |
