#!/usr/bin/env python
# coding: utf-8

# # Merge and Deduplicate RIS Files from EBSCO, Scopus, and Web of Science
# 

# In[ ]:


import pandas as pd
import re, math
from pathlib import Path

BASE_DIR = Path("xxx")
INFILE = BASE_DIR / "EBSCO-merge.xlsx"
OUTFILE = BASE_DIR / "EBSCO_ALL.ris"

def clean_text(x):
    if x is None: return ""
    if isinstance(x, float) and math.isnan(x): return ""
    s = str(x).replace("\r"," ").replace("\n"," ")
    return re.sub(r"\s+"," ",s).strip()

def year_from_any(x):
    s = clean_text(x)
    m = re.search(r"(19|20)\d{2}", s)
    return m.group(0) if m else ""

def split_list(s):
    s = clean_text(s)
    if not s: return []
    for sep in [";","|"]:
        if sep in s:
            return [p.strip() for p in s.split(sep) if p.strip()]
    return [s]

def guess_ty(doc_type):
    dt = clean_text(doc_type).lower()
    if any(k in dt for k in ["proceedings","conference","meeting","symposium"]): return "CONF"
    if any(k in dt for k in ["book","chapter"]): return "CHAP"
    return "JOUR"

df = pd.read_excel(INFILE)

with open(OUTFILE, "w", encoding="utf-8") as f:
    for _, r in df.iterrows():
        f.write(f"TY  - {guess_ty(r.get('docTypes'))}\n")

        ti = clean_text(r.get("title"))
        if ti: f.write(f"TI  - {ti}\n")

        for a in split_list(r.get("contributors")):
            f.write(f"AU  - {a}\n")

        py = year_from_any(r.get("publicationDate"))
        if py: f.write(f"PY  - {py}\n")

        jo = clean_text(r.get("source"))
        if jo: f.write(f"JO  - {jo}\n")

        vl = clean_text(r.get("volume"))
        if vl: f.write(f"VL  - {vl}\n")

        iss = clean_text(r.get("issue"))
        if iss: f.write(f"IS  - {iss}\n")

        sp = clean_text(r.get("pageStart"))
        if sp: f.write(f"SP  - {sp}\n")

        ep = clean_text(r.get("pageEnd"))
        if ep: f.write(f"EP  - {ep}\n")

        doi = clean_text(r.get("doi"))
        if doi: f.write(f"DO  - {doi}\n")

        ab = clean_text(r.get("abstract"))
        if ab: f.write(f"AB  - {ab}\n")

        sn = clean_text(r.get("issns"))
        if sn: f.write(f"SN  - {sn}\n")

        # keywords (subjects)
        for kw in split_list(r.get("subjects")):
            f.write(f"KW  - {kw}\n")

        f.write("ER  -\n\n")

print("✅ Saved:", OUTFILE)


# In[ ]:


# This script reads an Excel file exported from EBSCO (EBSCO-merge.xlsx) and converts each row into a bibliographic record in RIS format. Each row is treated as a single reference, and key fields such as title, authors, publication year, source, abstract, and keywords are extracted and written into a RIS file (EBSCO_ALL.ris) for use in reference managers like Zotero or EndNote.


# In[ ]:


import pandas as pd
import re, math
from pathlib import Path

BASE_DIR = Path("xxx")
INFILE = BASE_DIR / "scopus_CS.csv"
OUTFILE = BASE_DIR / "Scopus_CS.ris"

def clean_text(x):
    if x is None: return ""
    if isinstance(x, float) and math.isnan(x): return ""
    s = str(x).replace("\r"," ").replace("\n"," ")
    return re.sub(r"\s+"," ",s).strip()

def year_from_any(x):
    s = clean_text(x)
    m = re.search(r"(19|20)\d{2}", s)
    return m.group(0) if m else ""

def split_list(s):
    s = clean_text(s)
    if not s: return []
    for sep in [";","|"]:
        if sep in s:
            return [p.strip() for p in s.split(sep) if p.strip()]
    return [s]

def guess_ty(doc_type):
    dt = clean_text(doc_type).lower()
    if any(k in dt for k in ["conference","proceedings"]): return "CONF"
    return "JOUR"

df = pd.read_csv(INFILE, encoding="utf-8")

with open(OUTFILE, "w", encoding="utf-8") as f:
    for _, r in df.iterrows():
        f.write(f"TY  - {guess_ty(r.get('Document Type'))}\n")

        ti = clean_text(r.get("Title"))
        if ti: f.write(f"TI  - {ti}\n")

        for a in split_list(r.get("Authors")):
            f.write(f"AU  - {a}\n")

        py = year_from_any(r.get("Year"))
        if py: f.write(f"PY  - {py}\n")

        jo = clean_text(r.get("Source title"))
        if jo: f.write(f"JO  - {jo}\n")

        vl = clean_text(r.get("Volume"))
        if vl: f.write(f"VL  - {vl}\n")

        iss = clean_text(r.get("Issue"))
        if iss: f.write(f"IS  - {iss}\n")

        sp = clean_text(r.get("Page start"))
        if sp: f.write(f"SP  - {sp}\n")

        ep = clean_text(r.get("Page end"))
        if ep: f.write(f"EP  - {ep}\n")

        artno = clean_text(r.get("Art. No."))
        if artno and not sp:
            f.write(f"SP  - {artno}\n")

        doi = clean_text(r.get("DOI"))
        if doi: f.write(f"DO  - {doi}\n")

        ab = clean_text(r.get("Abstract"))
        if ab: f.write(f"AB  - {ab}\n")

        sn = clean_text(r.get("ISSN"))
        if sn: f.write(f"SN  - {sn}\n")

        # keywords
        for kw in split_list(r.get("Author Keywords")):
            f.write(f"KW  - {kw}\n")
        for kw in split_list(r.get("Index Keywords")):
            f.write(f"KW  - {kw}\n")

        f.write("ER  -\n\n")

print("✅ Saved:", OUTFILE)

This script reads a CSV file exported from Scopus for coputer science (scopus_CS.csv) and converts each row into a bibliographic record in RIS format. Each row is treated as a single reference, with key information such as title, authors, publication year, source, abstract, and keywords extracted and written to a RIS file (Scopus_CS.ris) for use in reference management tools like Zotero, EndNote, or Mendeley.
# In[ ]:


import pandas as pd
import re, math
from pathlib import Path

BASE_DIR = Path("xxx")
INFILE = BASE_DIR / "scopus_M&P.csv"
OUTFILE = BASE_DIR / "Scopus_MP.ris"

def clean_text(x):
    if x is None: return ""
    if isinstance(x, float) and math.isnan(x): return ""
    s = str(x).replace("\r"," ").replace("\n"," ")
    return re.sub(r"\s+"," ",s).strip()

def year_from_any(x):
    s = clean_text(x)
    m = re.search(r"(19|20)\d{2}", s)
    return m.group(0) if m else ""

def split_list(s):
    s = clean_text(s)
    if not s: return []
    for sep in [";","|"]:
        if sep in s:
            return [p.strip() for p in s.split(sep) if p.strip()]
    return [s]

def guess_ty(doc_type):
    dt = clean_text(doc_type).lower()
    if any(k in dt for k in ["conference","proceedings"]): return "CONF"
    return "JOUR"

df = pd.read_csv(INFILE, encoding="utf-8")

with open(OUTFILE, "w", encoding="utf-8") as f:
    for _, r in df.iterrows():
        f.write(f"TY  - {guess_ty(r.get('Document Type'))}\n")

        ti = clean_text(r.get("Title"))
        if ti: f.write(f"TI  - {ti}\n")

        for a in split_list(r.get("Authors")):
            f.write(f"AU  - {a}\n")

        py = year_from_any(r.get("Year"))
        if py: f.write(f"PY  - {py}\n")

        jo = clean_text(r.get("Source title"))
        if jo: f.write(f"JO  - {jo}\n")

        vl = clean_text(r.get("Volume"))
        if vl: f.write(f"VL  - {vl}\n")

        iss = clean_text(r.get("Issue"))
        if iss: f.write(f"IS  - {iss}\n")

        sp = clean_text(r.get("Page start"))
        if sp: f.write(f"SP  - {sp}\n")

        ep = clean_text(r.get("Page end"))
        if ep: f.write(f"EP  - {ep}\n")

        artno = clean_text(r.get("Art. No."))
        if artno and not sp:
            f.write(f"SP  - {artno}\n")

        doi = clean_text(r.get("DOI"))
        if doi: f.write(f"DO  - {doi}\n")

        ab = clean_text(r.get("Abstract"))
        if ab: f.write(f"AB  - {ab}\n")

        sn = clean_text(r.get("ISSN"))
        if sn: f.write(f"SN  - {sn}\n")

        # keywords
        for kw in split_list(r.get("Author Keywords")):
            f.write(f"KW  - {kw}\n")
        for kw in split_list(r.get("Index Keywords")):
            f.write(f"KW  - {kw}\n")

        f.write("ER  -\n\n")

print("✅ Saved:", OUTFILE)

This script reads a CSV file exported from Scopus business, management and psychology (scopus_M&P.csv) and converts each row into a bibliographic record in RIS format. Each row is treated as a single reference, and key information such as title, authors, publication year, source, volume/issue, pages or article number, DOI, abstract, ISSN, and keywords is extracted and written to a RIS file (Scopus_MP.ris) for use in reference management tools such as Zotero, EndNote, or Mendeley.
# In[ ]:


import pandas as pd
import re, math
from pathlib import Path

BASE_DIR = Path("xxx")
INFILE = BASE_DIR / "WOS merge.xlsx"  # or WOS_clean.xlsx / WOS_merge_repaired.xlsx
OUTFILE = BASE_DIR / "WOS_ALL.ris"

def clean_text(x):
    if x is None: return ""
    if isinstance(x, float) and math.isnan(x): return ""
    s = str(x).replace("\r"," ").replace("\n"," ")
    return re.sub(r"\s+"," ",s).strip()

def year_from_any(x):
    s = clean_text(x)
    m = re.search(r"(19|20)\d{2}", s)
    return m.group(0) if m else ""

def split_list(s):
    s = clean_text(s)
    if not s: return []
    for sep in [";","|"]:
        if sep in s:
            return [p.strip() for p in s.split(sep) if p.strip()]
    return [s]

# 1) sheets list
xf = pd.ExcelFile(INFILE)
print("Sheets:", xf.sheet_names)
if len(xf.sheet_names) == 0:
    raise ValueError("❌ No readable sheets found. Please use Excel 'Open and Repair' or copy to a new workbook.")

# 2) 
sheet = xf.sheet_names[0]
df = pd.read_excel(INFILE, sheet_name=sheet)
print("Using sheet:", sheet, "Rows:", len(df))

with open(OUTFILE, "w", encoding="utf-8") as f:
    for _, r in df.iterrows():
        f.write("TY  - JOUR\n")

        ti = clean_text(r.get("Article Title"))
        if ti: f.write(f"TI  - {ti}\n")

        for a in split_list(r.get("Authors")):
            f.write(f"AU  - {a}\n")

        py = year_from_any(r.get("Publication Year"))
        if py: f.write(f"PY  - {py}\n")

        jo = clean_text(r.get("Source Title"))
        if jo: f.write(f"JO  - {jo}\n")

        vl = clean_text(r.get("Volume"))
        if vl: f.write(f"VL  - {vl}\n")

        iss = clean_text(r.get("Issue"))
        if iss: f.write(f"IS  - {iss}\n")

        sp = clean_text(r.get("Start Page"))
        if sp: f.write(f"SP  - {sp}\n")

        ep = clean_text(r.get("End Page"))
        if ep: f.write(f"EP  - {ep}\n")

        doi = clean_text(r.get("DOI"))
        if doi: f.write(f"DO  - {doi}\n")

        ab = clean_text(r.get("Abstract"))
        if ab: f.write(f"AB  - {ab}\n")

        sn = clean_text(r.get("ISSN"))
        if sn: f.write(f"SN  - {sn}\n")

        f.write("ER  -\n\n")

print("✅ Saved:", OUTFILE)

This script reads an Excel file exported from Web of Science (WOS merge.xlsx) and converts each row into a bibliographic record in RIS format. The script automatically detects and uses the first available worksheet in the file. Each row is treated as a single reference, and key information such as title, authors, publication year, source journal, volume, issue, pages, DOI, abstract, and ISSN is extracted and written to a RIS file (WOS_ALL.ris) for use in reference management tools like Zotero, EndNote, or Mendeley.
# In[ ]:


from pathlib import Path
import re
import pandas as pd

# ====== adjusting path ======
BASE_DIR = Path("/Users/marzieh/Desktop/cheatic life/Research assistant/2.Screening Stage/All_combined_raw")

RIS_FILES = [
    BASE_DIR / "EBSCO_ALL.ris",
    BASE_DIR / "Scopus_CS.ris",
    BASE_DIR / "Scopus_MP.ris",
    BASE_DIR / "WOS_ALL.ris",
]

OUT_MASTER = BASE_DIR / "MASTER_DEDUP.ris"
OUT_REPORT = BASE_DIR / "DEDUP_REPORT.csv"


# ====== tools ======
def norm_text(s: str) -> str:
    if s is None:
        return ""
    s = str(s).strip().lower()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[^\w\s]", "", s)  # removing syntex
    return s.strip()

def norm_doi(doi: str) -> str:
    doi = (doi or "").strip().lower()
    doi = doi.replace("https://doi.org/", "").replace("http://doi.org/", "")
    doi = doi.replace("doi:", "").strip()
    return doi

def pick_first(rec: dict, tags: list[str]) -> str:
   
    for t in tags:
        vals = rec.get(t, [])
        if vals:
            return vals[0]
    return ""

def all_vals(rec: dict, tag: str) -> list[str]:
    return rec.get(tag, [])

# ====== خواندن RIS ======
def read_ris(path: Path) -> list[dict]:
    
    records = []
    cur = {}
    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for line in f:
            line = line.rstrip("\n")
            if not line.strip():
                continue

            # پایان رکورد
            if line.startswith("ER  -"):
                if cur:
                    records.append(cur)
                cur = {}
                continue

            m = re.match(r"^([A-Z0-9]{2})\s{2}-\s?(.*)$", line)
            if m:
                tag = m.group(1)
                val = m.group(2).strip()
                cur.setdefault(tag, []).append(val)
            else:
                
                if cur:
                    last_tag = list(cur.keys())[-1]
                    cur[last_tag][-1] = (cur[last_tag][-1] + " " + line.strip()).strip()

    return records

# ====== writing RIS ======
def write_ris(records: list[dict], out_path: Path):
    with open(out_path, "w", encoding="utf-8") as f:
        for rec in records:
            # ordersا
            order = ["TY", "TI", "T1", "AU", "A1", "PY", "Y1", "JO", "JF", "T2",
                     "VL", "IS", "SP", "EP", "DO", "AB", "SN", "KW"]
            used = set()

            for tag in order:
                if tag in rec:
                    for v in rec[tag]:
                        f.write(f"{tag}  - {v}\n")
                    used.add(tag)

            # بقیه تگ‌ها (اگر وجود داشت)
            for tag, vals in rec.items():
                if tag in used:
                    continue
                for v in vals:
                    f.write(f"{tag}  - {v}\n")

            f.write("ER  -\n\n")

# ====== Dedup ======
def dedup_key(rec: dict) -> tuple[str, str]:
    """
    اول DOI، اگر نبود Title+Year
    """
    doi = norm_doi(pick_first(rec, ["DO"]))
    if doi:
        return ("DOI", doi)

    title = norm_text(pick_first(rec, ["TI", "T1"]))
    year = pick_first(rec, ["PY", "Y1"])
    year = re.findall(r"(19|20)\d{2}", year)
    year = year[0] if year else ""

    if title:
        return ("TITLE_YEAR", f"{title}|{year}")

 
    return ("FALLBACK", norm_text(str(rec)))

# ====== Merge + Dedup ======
def merge_and_dedup(paths: list[Path]):
    all_records = []
    src_labels = []

    for p in paths:
        recs = read_ris(p)
        all_records.extend(recs)
        src_labels.extend([p.name] * len(recs))

    seen = {}
    kept = []
    report_rows = []

    for rec, src in zip(all_records, src_labels):
        ktype, key = dedup_key(rec)

        title = pick_first(rec, ["TI", "T1"])
        doi = pick_first(rec, ["DO"])
        year = pick_first(rec, ["PY", "Y1"])
        authors = "; ".join(all_vals(rec, "AU")) or "; ".join(all_vals(rec, "A1"))

        if (ktype, key) not in seen:
            idx = len(kept)
            seen[(ktype, key)] = idx
            kept.append(rec)
            report_rows.append({
                "status": "KEPT",
                "match_type": ktype,
                "key": key,
                "source": src,
                "title": title,
                "doi": doi,
                "year": year,
                "authors": authors
            })
        else:
            # Duplicate -> drop
            report_rows.append({
                "status": "DROPPED_DUPLICATE",
                "match_type": ktype,
                "key": key,
                "source": src,
                "title": title,
                "doi": doi,
                "year": year,
                "authors": authors,
                "duplicate_of_index": seen[(ktype, key)]
            })

    return kept, pd.DataFrame(report_rows)

def main():
    for p in RIS_FILES:
        if not p.exists():
            raise FileNotFoundError(f"Not found: {p}")

    kept, report = merge_and_dedup(RIS_FILES)

    write_ris(kept, OUT_MASTER)
    report.to_csv(OUT_REPORT, index=False, encoding="utf-8")

    print("✅ Merge + Dedup done")
    print("Total input records:", len(report))
    print("Kept:", (report["status"] == "KEPT").sum())
    print("Dropped duplicates:", (report["status"] == "DROPPED_DUPLICATE").sum())
    print("Saved master RIS:", OUT_MASTER)
    print("Saved report CSV:", OUT_REPORT)

if __name__ == "__main__":
    main()

This script takes multiple RIS files exported from different databases (EBSCO, Scopus, and Web of Science), merges them into a single dataset, and removes duplicate references. Duplicates are identified primarily using DOI; if no DOI is available, the script falls back to matching title and publication year. The final output consists of one clean, de-duplicated RIS file (MASTER_DEDUP.ris) for use in reference managers, along with a CSV report (DEDUP_REPORT.csv) that documents which records were kept or removed and why.
# In[ ]:


import pandas as pd
from pathlib import Path

BASE_DIR = Path("xxx")

report_csv = BASE_DIR / "DEDUP_REPORT.csv"
out_xlsx   = BASE_DIR / "DEDUP_REPORT_with_KEPT.xlsx"

df = pd.read_csv(report_csv)

kept = df[df["status"] == "KEPT"].copy()

with pd.ExcelWriter(out_xlsx, engine="openpyxl") as writer:
    df.to_excel(writer, index=False, sheet_name="REPORT_ALL")
    kept.to_excel(writer, index=False, sheet_name="NO_DUPLICATES_KEPT")

print("✅ Saved:", out_xlsx)
print("Rows (all):", len(df), " | Rows (kept):", len(kept))

This script reads the deduplication report (DEDUP_REPORT.csv) and creates an Excel file with two sheets: one containing all records from the report, and another containing only the references that were kept after deduplication. This makes it easier to review which records were retained and which were removed as duplicates.
# In[ ]:


from pathlib import Path
import re
import pandas as pd

# ====== path ======
BASE_DIR = Path("xxx")

RIS_FILES = [
    BASE_DIR / "EBSCO_ALL.ris",
    BASE_DIR / "Scopus_CS.ris",
    BASE_DIR / "Scopus_MP.ris",
    BASE_DIR / "WOS_ALL.ris",
]

OUT_EXCEL = BASE_DIR / "MERGED_then_DEDUP.xlsx"

# ====== normalizing tools======
def norm_text(s: str) -> str:
    if s is None:
        return ""
    s = str(s).strip().lower()
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"[^\w\s]", "", s)
    return s.strip()

def norm_doi(doi: str) -> str:
    doi = (doi or "").strip().lower()
    doi = doi.replace("https://doi.org/", "").replace("http://doi.org/", "")
    doi = doi.replace("doi:", "").strip()
    return doi

def extract_year(x: str) -> str:
    s = (x or "").strip()
    m = re.search(r"(?:19|20)\d{2}", s)
    return m.group(0) if m else ""

def pick_first(rec: dict, tags: list[str]) -> str:
    for t in tags:
        vals = rec.get(t, [])
        if vals:
            return vals[0]
    return ""

def join_vals(rec: dict, tag: str, sep="; ") -> str:
    vals = rec.get(tag, [])
    vals = [v.strip() for v in vals if v and str(v).strip()]
    return sep.join(vals)

# ======  RIS ======
def read_ris(path: Path) -> list[dict]:
    records = []
    cur = {}
    last_tag = None

    if not path.exists():
        raise FileNotFoundError(f"File not found: {path}")

    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        for raw in f:
            line = raw.rstrip("\n")

            if not line.strip():
                continue

            if line.startswith("ER  -"):
                if cur:
                    records.append(cur)
                cur = {}
                last_tag = None
                continue

            m = re.match(r"^([A-Z0-9]{2})\s{2}-\s?(.*)$", line)
            if m:
                tag = m.group(1)
                val = m.group(2).strip()
                cur.setdefault(tag, []).append(val)
                last_tag = tag
            else:
                # continuation line
                if cur and last_tag:
                    cur[last_tag][-1] = (cur[last_tag][-1] + " " + line.strip()).strip()

    if cur:
        records.append(cur)

    return records

# ====== creating RIS records ======
def record_to_row(rec: dict, source_file: str, input_index: int) -> dict:
    ty = pick_first(rec, ["TY"])
    title = pick_first(rec, ["TI", "T1"])
    year_raw = pick_first(rec, ["PY", "Y1"])
    year = extract_year(year_raw)
    journal = pick_first(rec, ["JO", "JF", "T2"])
    vol = pick_first(rec, ["VL"])
    iss = pick_first(rec, ["IS"])
    sp = pick_first(rec, ["SP"])
    ep = pick_first(rec, ["EP"])
    doi = pick_first(rec, ["DO"])
    doi_norm = norm_doi(doi)
    ab = pick_first(rec, ["AB"])
    sn = pick_first(rec, ["SN"])
    kw = join_vals(rec, "KW", sep="; ")
    au = join_vals(rec, "AU", sep="; ") or join_vals(rec, "A1", sep="; ")

    known_tags = {"TY","TI","T1","AU","A1","PY","Y1","JO","JF","T2","VL","IS","SP","EP","DO","AB","SN","KW","ER"}
    extras = []
    for tag, vals in rec.items():
        if tag in known_tags:
            continue
        for v in vals:
            v = (v or "").strip()
            if v:
                extras.append(f"{tag}: {v}")
    extra_tags = " | ".join(extras)

    return {
        "input_index": input_index,      
        "source_file": source_file,      
        "TY": ty,
        "title": title,
        "authors": au,
        "year": year,
        "year_raw": year_raw,
        "journal": journal,
        "volume": vol,
        "issue": iss,
        "start_page": sp,
        "end_page": ep,
        "doi": doi,
        "doi_norm": doi_norm,
        "issn": sn,
        "keywords": kw,
        "abstract": ab,
        "extra_tags": extra_tags,
    }

# ====== کلید dedup ======
def dedup_key(row: dict) -> tuple[str, str]:
    # 1) DOI
    if row.get("doi_norm"):
        return ("DOI", row["doi_norm"])

    # 2) Title + Year
    title = norm_text(row.get("title"))
    year = row.get("year") or ""
    if title:
        return ("TITLE_YEAR", f"{title}|{year}")

    
    return ("FALLBACK", norm_text(str(row)))

# ====== Main: Merge -> Excel -> Dedup sheets ======
def main():
    for p in RIS_FILES:
        if not p.exists():
            raise FileNotFoundError(f"Not found: {p}")

    # 1) Merge all RIS into one DataFrame (بدون حذف)
    all_rows = []
    idx = 0
    for p in RIS_FILES:
        recs = read_ris(p)
        for rec in recs:
            all_rows.append(record_to_row(rec, source_file=p.name, input_index=idx))
            idx += 1

    df_all = pd.DataFrame(all_rows)
    print("✅ Merged total rows:", len(df_all))

    # 2) Dedup
    seen = {}
    kept_rows = []
    dropped_rows = []

    for _, r in df_all.iterrows():
        row = r.to_dict()
        ktype, key = dedup_key(row)

        if (ktype, key) not in seen:
            kept_index = len(kept_rows)  # index داخل KEPT
            seen[(ktype, key)] = kept_index

            row["status"] = "KEPT"
            row["match_type"] = ktype
            row["dedup_key"] = key
            row["kept_index"] = kept_index
            row["duplicate_of_index"] = None

            kept_rows.append(row)
        else:
            row["status"] = "DROPPED_DUPLICATE"
            row["match_type"] = ktype
            row["dedup_key"] = key
            row["kept_index"] = None
            row["duplicate_of_index"] = seen[(ktype, key)]  

            dropped_rows.append(row)

    df_kept = pd.DataFrame(kept_rows)
    df_dup = pd.DataFrame(dropped_rows)

    print("Kept:", len(df_kept))
    print("Dropped duplicates:", len(df_dup))

    # 3) Save to Excel with 3 sheets
    with pd.ExcelWriter(OUT_EXCEL, engine="openpyxl") as writer:
        df_all.to_excel(writer, sheet_name="ALL_MERGED_RAW", index=False)
        df_kept.to_excel(writer, sheet_name="NO_DUPLICATES_KEPT", index=False)
        df_dup.to_excel(writer, sheet_name="DROPPED_DUPLICATES", index=False)

    print("✅ Saved Excel:", OUT_EXCEL)

if __name__ == "__main__":
    main()

his script reads multiple RIS files (from EBSCO, Scopus, and Web of Science), merges all references into a single table, and then removes duplicates. It converts each RIS record into a spreadsheet-friendly row (title, authors, year, journal, DOI, keywords, abstract, etc.), keeps track of which source file each record came from, and identifies duplicates mainly by DOI (or by title + year if DOI is missing). Finally, it saves the results into one Excel file (MERGED_then_DEDUP.xlsx) with three sheets: all merged records, the de-duplicated “kept” set, and the records that were dropped as duplicates.