# Inventory Optimization & Material Management (SAP MM)

**Company:** Havelstahl Verbindungstechnik GmbH (fictional fastener manufacturer, plant 1000, Brandenburg)
**My role in the case:** Junior Materials Planner, Purchasing & Materials Management
**Tools:** Excel · SQL (SQLite) · Python (pandas) · Power BI · SAP MM process
**Data:** SAP MM export for 2026: material master, suppliers, stock, goods movements, purchase orders (synthetic data, see `data/generator`)

---

## 1. Business problem

> *"In 2026, production stopped several times because nuts or wire rod were missing.
> At the same time, finance says our warehouse is full of material nobody uses.
> Purchasing says the suppliers are late. Find out what is really going on and
> fix the planning parameters in SAP."*
> – Head of Supply Chain, January 2027

The MRP parameters in SAP (reorder points, safety stocks, fixed lot sizes, planned delivery times)
were set at the SAP go-live and have never been reviewed.

## 2. Objectives
1. Measure the current situation: inventory value, stock-outs, supplier delivery performance
2. Classify all materials with **ABC / XYZ analysis**
3. Calculate **EOQ, safety stock and reorder point** per material
4. Identify **excess and obsolete** inventory
5. Propose new **SAP MM parameters** (MRP type, lot size, safety stock, reorder point, planned delivery time)
6. Build a **stock monitoring dashboard** in Power BI
7. Document the **SAP MM procure-to-pay workflow** (purchase requisition → PO → goods receipt → invoice)

## 3. Results
*(filled in at the end of the project)*

| KPI | Before | After (proposal) |
|---|---|---|
| Inventory value | | |
| Materials with stock-out in 2026 | | |
| Excess + obsolete stock | | |
| Supplier on-time delivery | | |

## 4. Project structure

| Folder | Tool | Content |
|---|---|---|
| `data/` | – | SAP MM export (CSV + Excel), data dictionary |
| `excel/` | Excel | Inventory model: data cleaning, ABC, EOQ, safety stock, reorder point |
| `sql/` | SQLite | Database + business queries |
| `python/` | pandas, matplotlib | ABC-XYZ, EOQ / safety stock model, excess & obsolete, supplier analysis |
| `powerbi/` | Power BI | Stock monitoring dashboard |
| `sap_mm_workflow/` | SAP S/4HANA | Procure-to-pay process map, transactions, parameter change list |

## 5. How to run
```bash
pip install -r requirements.txt
python python/inventory_analysis.py
```

---
*All company, supplier and material data is fictional and was generated for this portfolio project.*
