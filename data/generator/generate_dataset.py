"""
Generates the SAP-style dataset for the project (fictional company, synthetic data).

You do NOT need to run this - the CSV files are already in data/raw/.
It is kept here for transparency: anyone can see how the data was created.

Company : Havelstahl Verbindungstechnik GmbH (fictional), plant 1000, Brandenburg
Period  : calendar year 2026, exported from SAP on 2026-12-31
"""
from datetime import date, timedelta
from pathlib import Path

import numpy as np
import pandas as pd

rng = np.random.default_rng(2026)
OUT = Path(__file__).resolve().parents[1] / "raw"
START = date(2026, 1, 5)            # first Monday of 2026
WEEKS = 52

SUPPLIERS = pd.DataFrame([
    ("V1001", "Spreetal Draht GmbH", "Eisenhuettenstadt", "DE", "30 days net", "FCA", 15, (14, 18)),
    ("V1002", "Oderwerk Wire s.r.o.", "Ostrava", "CZ", "45 days net", "DAP", 15, (18, 32)),
    ("V1003", "Uckermark Normteile GmbH", "Schwedt", "DE", "30 days 2% / 60 net", "DAP", 7, (6, 9)),
    ("V1004", "Rhein-Fastener Trading BV", "Venlo", "NL", "60 days net", "DAP", 10, (12, 20)),
    ("V1005", "Lausitz Verpackung GmbH", "Cottbus", "DE", "30 days net", "FCA", 5, (4, 6)),
    ("V1006", "Fläming Werkzeugtechnik GmbH", "Jüterbog", "DE", "30 days net", "EXW", 20, (18, 35)),
], columns=["supplier_id", "supplier_name", "city", "country", "payment_terms", "incoterms",
            "sap_lead_time", "actual_range"])

rows = []


def add(mid, desc, mtype, group, unit, price, sup, demand, pattern, sloc):
    rows.append(dict(material_id=mid, description=desc, material_type=mtype, material_group=group,
                     base_unit=unit, unit_price_eur=price, supplier_id=sup, weekly_demand=demand,
                     pattern=pattern, storage_location=sloc))


# Wire rod (raw material, kg)
for i, (dia, grade, d) in enumerate([(5.3, "10B21", 5200), (7.1, "10B21", 8400), (8.9, "10B21", 9800),
                                      (10.7, "10B21", 6100), (14.5, "10B21", 2600), (7.1, "23MnB4", 3900),
                                      (8.9, "23MnB4", 2300), (10.7, "23MnB4", 900)]):
    add(f"RM-{1001 + i}", f"Wire rod {grade} dia {dia} mm", "ROH", "WIRE", "KG",
        1.05 if grade == "10B21" else 1.32, "V1001" if i % 3 else "V1002", d, "X" if d > 3000 else "Y", "RM01")

# Purchased nuts and washers (trading goods for assembly kits, PC)
sizes = ["M6", "M8", "M10", "M12", "M16", "M20"]
for i, s in enumerate(sizes):
    base = [42000, 36000, 28000, 15000, 6000, 1800][i]
    p = [0.011, 0.016, 0.024, 0.041, 0.095, 0.21][i]
    add(f"TG-{2001 + i}", f"Hex nut ISO 4032 {s} 8 zinc-plated", "HAWA", "NUTS", "PC", p, "V1003",
        base, "X" if i < 4 else "Y", "FG01")
    add(f"TG-{2101 + i}", f"Washer ISO 7089 {s} zinc-plated", "HAWA", "WASHERS", "PC", p * 0.45, "V1003",
        int(base * 0.8), "X" if i < 3 else "Z", "FG01")
    add(f"TG-{2201 + i}", f"Flange nut DIN 6923 {s} 8 black", "HAWA", "NUTS", "PC", p * 1.6, "V1004",
        int(base * 0.25), "Z" if i > 2 else "Y", "FG01")
    add(f"TG-{2301 + i}", f"Lock nut ISO 7040 {s} 8 zinc-flake", "HAWA", "NUTS", "PC", p * 2.4, "V1004",
        int(base * 0.12), "Z", "FG01")

# Packaging
for i, (d, p, dem) in enumerate([("Carton small 4L", 0.55, 900), ("Carton medium 6L", 0.70, 700),
                                  ("Carton large 10L", 0.95, 300), ("Euro pallet 1200x800", 9.50, 60),
                                  ("Stretch film roll 500 mm", 14.0, 12), ("Label roll 100x50", 6.2, 15),
                                  ("Pallet collar 1200x800", 4.1, 35), ("VCI corrosion bag 300x400", 0.18, 1500),
                                  ("Strapping band PET 12 mm", 38.0, 3), ("Desiccant bag 33 g", 0.09, 800)]):
    add(f"PK-{3001 + i}", d, "VERP", "PACK", "PC", p, "V1005", dem, "X" if dem > 50 else "Y", "PK01")

# Spare parts (MRO) for the cold-heading machines - expensive, lumpy
for i, (d, p, dem) in enumerate([("Heading die M6 carbide", 420, 1.2), ("Heading die M8 carbide", 460, 1.4),
                                  ("Heading die M10 carbide", 510, 1.1), ("Heading die M12 carbide", 590, 0.8),
                                  ("Punch pin hex M6-M8", 95, 3.0), ("Punch pin hex M10-M12", 120, 2.2),
                                  ("Thread rolling die set M8", 780, 0.5), ("Thread rolling die set M10", 840, 0.45),
                                  ("Cutter blade wire 5-11 mm", 65, 4.0), ("Spindle bearing 6312-2RS", 185, 0.3),
                                  ("Hydraulic filter element", 48, 1.0), ("Drive belt XPB 2360", 72, 0.25)]):
    add(f"SP-{4001 + i}", d, "ERSA", "SPARES", "PC", p, "V1006", dem, "Z", "SP01")

mm = pd.DataFrame(rows)
mm.loc[mm.material_type == "HAWA", "pattern"] = mm.loc[mm.material_type == "HAWA", "pattern"]

# 7 obsolete items: demand stopped in spring 2026 (customer projects ended / machine retired)
obsolete = ["TG-2306", "TG-2206", "TG-2106", "SP-4012", "PK-3009", "TG-2305", "SP-4010"]
end_week = {m: int(rng.integers(8, 18)) for m in obsolete}

# ---------------- current SAP parameters (set at go-live, never reviewed) ----------------
sup = SUPPLIERS.set_index("supplier_id")
mm["planned_delivery_time_days"] = mm.supplier_id.map(sup.sap_lead_time)
mm["mrp_type"] = "VB"                                   # reorder point planning for all
mm["lot_size_procedure"] = "FX"
fixed = {"ROH": 24000, "VERP": None, "ERSA": 4}
mm["fixed_lot_size"] = 0.0
mm["reorder_point"] = 0.0
mm["safety_stock"] = 0.0
for i, r in mm.iterrows():
    d, lt = r.weekly_demand, r.planned_delivery_time_days / 5
    if r.material_type == "ROH":
        lot = 24000
    elif r.material_type == "HAWA":
        lot = 50000 if d > 10000 else 20000             # "round" lots from the old system
    elif r.material_type == "VERP":
        lot = max(round(d * 6, -1), 10)
    else:
        lot = 4
    guess = d * rng.uniform(0.6, 1.6)                   # go-live demand estimate, never updated
    ss = round(guess * rng.uniform(0.3, 2.0), 0 if d < 50 else -1)
    mm.at[i, "fixed_lot_size"] = lot
    mm.at[i, "safety_stock"] = ss
    mm.at[i, "reorder_point"] = round(ss + guess * lt, 0 if d < 50 else -1)

# ---------------- simulate 2026 ----------------
weeks = [START + timedelta(weeks=w) for w in range(WEEKS)]
cal = np.array([0.3 if w in (0, 51) else (0.65 if 30 <= w <= 32 else 1.0) for w in range(WEEKS)])
mov, pos, opening = [], [], {}
doc, po_no = 4900010000, 4500020000

for _, r in mm.iterrows():
    mid, d = r.material_id, r.weekly_demand
    if r.pattern == "X":
        dem = d * (1 + rng.normal(0, 0.12, WEEKS))
    elif r.pattern == "Y":
        dem = d * (1 + 0.3 * np.sin(np.arange(WEEKS) / 52 * 2 * np.pi + rng.uniform(0, 6))) * (1 + rng.normal(0, 0.25, WEEKS))
    else:
        p = 0.35 if d >= 1 else d
        hit = rng.random(WEEKS) < min(p, 0.9)
        dem = hit * max(d / min(p, 0.9), 1) * rng.lognormal(0, 0.45, WEEKS)
    dem = np.clip(dem, 0, None) * (cal if r.material_type != "ERSA" else 1)
    if mid in end_week:
        dem[end_week[mid]:] = 0
    dem = np.round(dem, 0) if d >= 1 else np.round(dem)
    unit_round = 10 if r.base_unit == "KG" else (100 if d > 5000 else 1)
    dem = np.round(dem / unit_round) * unit_round

    stock = float(r.reorder_point + r.fixed_lot_size * rng.uniform(0.2, 0.9))
    if mid in obsolete:
        stock += r.fixed_lot_size * rng.uniform(1.0, 2.5)      # bought a lot just before demand stopped
    if mid == "RM-1008":
        stock = 61000                                          # 2.5 trucks for a low-volume grade
    stock = round(stock, -1) if d > 50 else round(stock)
    opening[mid] = stock
    open_po = []                                                # (arrival_week, qty, po, po_date, req_date)
    lo, hi = sup.loc[r.supplier_id, "actual_range"]
    for w, monday in enumerate(weeks):
        # goods receipts
        for o in [o for o in open_po if o[0] == w]:
            stock += o[1]
            gr_date = o[5]
            doc += 1
            mov.append((doc, gr_date, "101", mid, o[1], r.base_unit, r.storage_location, o[2]))
            pos.append(dict(po_number=o[2], po_item=10, material_id=mid, supplier_id=r.supplier_id,
                            po_date=o[3], requested_delivery_date=o[4], gr_date=gr_date,
                            order_qty=o[1], received_qty=o[1], net_price_eur=r.unit_price_eur))
            open_po.remove(o)
        # goods issues (to production 261 / to cost centre 201 for spares and packaging)
        need = dem[w]
        issued = min(need, stock)
        if issued > 0:
            parts = 1 if issued < 3 else int(rng.integers(1, 4))
            split = np.round(np.full(parts, issued / parts), 2)
            split[-1] = issued - split[:-1].sum()
            for q in split:
                doc += 1
                day = monday + timedelta(days=int(rng.integers(0, 5)))
                bwart = "261" if r.material_type in ("ROH", "HAWA") else "201"
                mov.append((doc, day, bwart, mid, round(float(q), 2), r.base_unit, r.storage_location, ""))
            stock -= issued
        # reorder point check (inventory position)
        ip = stock + sum(o[1] for o in open_po)
        while r.mrp_type == "VB" and ip <= r.reorder_point and need > 0 or (ip <= r.reorder_point and stock < r.safety_stock and mid not in end_week):
            po_no += 10
            po_date = monday + timedelta(days=int(rng.integers(0, 3)))
            wd = int(rng.integers(lo, hi + 1))
            req = np.busday_offset(np.datetime64(po_date), r.planned_delivery_time_days, roll="forward").astype(date)
            grd = np.busday_offset(np.datetime64(po_date), wd, roll="forward").astype(date)
            arr = max((grd - START).days // 7, w + 1)
            open_po.append((arr, float(r.fixed_lot_size), str(po_no), po_date, req, grd))
            ip += r.fixed_lot_size
    for o in open_po:     # still open at year end
        pos.append(dict(po_number=o[2], po_item=10, material_id=mid, supplier_id=r.supplier_id, po_date=o[3],
                        requested_delivery_date=o[4], gr_date=None, order_qty=o[1], received_qty=0,
                        net_price_eur=r.unit_price_eur))
    mm.loc[mm.material_id == mid, "_end_stock"] = stock

# ---------------- write files ----------------
OUT.mkdir(parents=True, exist_ok=True)
master = mm[["material_id", "description", "material_type", "material_group", "base_unit", "unit_price_eur",
             "supplier_id", "mrp_type", "lot_size_procedure", "fixed_lot_size", "safety_stock", "reorder_point",
             "planned_delivery_time_days", "storage_location"]].copy()
master.insert(1, "plant", "1000")
master["unit_price_eur"] = master.unit_price_eur.round(4)

# realistic data-quality problems to clean on day 2
master.loc[master.material_id == "TG-2104", "unit_price_eur"] = np.nan
master.loc[master.material_id == "PK-3006", "unit_price_eur"] = np.nan
master.loc[master.material_id == "SP-4005", "planned_delivery_time_days"] = 0
master.loc[master.material_id == "TG-2203", "description"] = "  flange nut din 6923 m12 8 black "
master = pd.concat([master, master[master.material_id == "TG-2003"]], ignore_index=True)   # duplicate row
master.to_csv(OUT / "material_master.csv", index=False)

s = SUPPLIERS.drop(columns=["sap_lead_time", "actual_range"]).copy()
s.loc[s.supplier_id == "V1003", "supplier_name"] = "UCKERMARK NORMTEILE GMBH"
s.to_csv(OUT / "suppliers.csv", index=False)

stock = pd.DataFrame(dict(material_id=mm.material_id, plant="1000", storage_location=mm.storage_location,
                          unrestricted_qty=mm._end_stock.round(2), quality_inspection_qty=0, blocked_qty=0))
stock.loc[stock.material_id == "PK-3004", "blocked_qty"] = 40           # damaged pallets
stock.loc[stock.material_id == "TG-2005", "quality_inspection_qty"] = 2000
stock.to_csv(OUT / "stock_on_hand_2026-12-31.csv", index=False)

pd.DataFrame(dict(material_id=list(opening), opening_qty_2026_01_01=list(opening.values()))).to_csv(
    OUT / "opening_stock_2026-01-01.csv", index=False)

mv = pd.DataFrame(mov, columns=["material_doc", "posting_date", "movement_type", "material_id", "quantity",
                                "unit", "storage_location", "po_number"]).sort_values(["posting_date", "material_doc"])
mv.to_csv(OUT / "goods_movements_2026.csv", index=False)
po = pd.DataFrame(pos).sort_values("po_number")
po.to_csv(OUT / "purchase_orders_2026.csv", index=False)

ID_COLS = {"material_id": str, "supplier_id": str, "plant": str, "storage_location": str,
           "po_number": str, "material_doc": str}
DATE_COLS = ["posting_date", "po_date", "requested_delivery_date", "gr_date"]
with pd.ExcelWriter(OUT.parent / "havelstahl_sap_mm_export_2026.xlsx", engine="openpyxl") as xw:
    for f in ["material_master", "suppliers", "opening_stock_2026-01-01", "stock_on_hand_2026-12-31",
              "goods_movements_2026", "purchase_orders_2026"]:
        df = pd.read_csv(OUT / f"{f}.csv", dtype=ID_COLS)
        for c in DATE_COLS:
            if c in df.columns:
                df[c] = pd.to_datetime(df[c])
        df.to_excel(xw, sheet_name=f[:31], index=False)          # numbers stay numbers, dates stay dates
        ws = xw.sheets[f[:31]]
        for col in ws.columns:                                      # readable column widths + date format
            width = max(len(str(c.value)) if c.value is not None else 0 for c in col[:50]) + 2
            ws.column_dimensions[col[0].column_letter].width = min(width, 45)
            if col[0].value in DATE_COLS:
                for c in col[1:]:
                    c.number_format = "yyyy-mm-dd"

print({f.name: sum(1 for _ in open(f)) - 1 for f in OUT.glob("*.csv")})
