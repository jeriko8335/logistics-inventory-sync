# logistics-inventory-sync
# Logistics Inventory & Packing Summary CLI

A lightweight, zero-dependency Python utility designed to streamline multi-vendor warehouse stock reconciliation, outbound weight calculation, and export packing list preparation for small-to-medium import/export operations.

## Why This Project?
Full-scale enterprise ERP and WMS platforms are often overly complex and expensive for growing trade teams, while manual spreadsheet tracking leads to version errors and bottlenecks. This open-source tool bridges that gap with simple, auditable CSV-to-JSON/report workflows.

## Key Features
- **Inbound/Outbound Stock Reconciliation:** Automatically aggregates multi-vendor SKU movements and calculates net remaining inventory.
- **Export Packing Summary:** Computes total outbound gross weight per SKU to speed up commercial invoice and packing list generation.
- **Zero External Dependencies:** Runs on standard Python 3.9+ without heavy third-party packages.

## Usage
1. Prepare an inventory ledger CSV with columns: `sku`, `product_name`, `inbound_qty`, `outbound_qty`, `unit_weight_kg`.
2. Run `reconcile_inventory("ledger.csv", "packing_summary.json")` to generate the reconciled report.

## License
Distributed under the MIT License. See `LICENSE` for more information.
