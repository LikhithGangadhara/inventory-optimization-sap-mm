# Data dictionary: SAP MM export 2026

Exported from SAP on 2026-12-31, plant 1000. The SAP source table is shown so you know where
each field lives in a real system.

## material_master.csv  (SAP: MARA, MAKT, MARC, MBEW)
| Column | SAP field | Meaning |
|---|---|---|
| material_id | MARA-MATNR | Material number |
| plant | MARC-WERKS | Plant |
| description | MAKT-MAKTX | Material description |
| material_type | MARA-MTART | ROH raw material · HAWA trading goods · VERP packaging · ERSA spare parts |
| material_group | MARA-MATKL | WIRE, NUTS, WASHERS, PACK, SPARES |
| base_unit | MARA-MEINS | KG or PC |
| unit_price_eur | MBEW-STPRS / PEINH | Standard price per base unit |
| supplier_id | EORD / EINA-LIFNR | Main supplier (source list) |
| mrp_type | MARC-DISMM | VB = manual reorder point planning |
| lot_size_procedure | MARC-DISLS | FX = fixed lot size |
| fixed_lot_size | MARC-BSTFE | Quantity ordered each time |
| safety_stock | MARC-EISBE | Safety stock |
| reorder_point | MARC-MINBE | Reorder point: order when stock + open POs ≤ this |
| planned_delivery_time_days | MARC-PLIFZ | Planned delivery time in working days |
| storage_location | MARD-LGORT | RM01 raw · FG01 trading goods · PK01 packaging · SP01 spares |

## suppliers.csv  (SAP: LFA1 / Business Partner)
supplier_id, supplier_name, city, country, payment_terms, incoterms

## opening_stock_2026-01-01.csv / stock_on_hand_2026-12-31.csv  (SAP: MARD, report MB52 / MMBE)
| Column | Meaning |
|---|---|
| unrestricted_qty | Usable stock |
| quality_inspection_qty | Stock in quality inspection (not usable yet) |
| blocked_qty | Blocked stock (damaged, not usable) |

## goods_movements_2026.csv  (SAP: MSEG / MATDOC, report MB51)
| Column | Meaning |
|---|---|
| material_doc | Material document number |
| posting_date | Posting date |
| movement_type | **101** goods receipt for purchase order · **261** goods issue to production order · **201** goods issue to cost centre |
| quantity | Always positive. The movement type tells you the direction (101 = in, 261/201 = out) |
| po_number | Purchase order (only for 101) |

## purchase_orders_2026.csv  (SAP: EKKO, EKPO, EKET, report ME2M / ME80FN)
| Column | Meaning |
|---|---|
| po_number, po_item | Purchase order and item |
| po_date | Date the PO was created |
| requested_delivery_date | Delivery date in the PO (EKET-EINDT) = PO date + planned delivery time |
| gr_date | Actual goods receipt date (empty = still open) |
| order_qty, received_qty | Ordered and received quantity |
| net_price_eur | Net price per base unit |

## Known data-quality issues (you clean them on Day 2)
The export contains a few typical master-data errors. Finding them is part of the job.
