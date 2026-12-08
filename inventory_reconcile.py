import csv
import json
from datetime import datetime
from pathlib import Path


def reconcile_inventory(input_csv: str, output_json: str) -> dict:
    """Reconcile inbound/outbound warehouse stock and generate packing summary."""
    summary = {}

    with open(input_csv, mode="r", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        for row in reader:
            sku = row["sku"].strip()
            name = row["product_name"].strip()
            inbound = int(row.get("inbound_qty", 0) or 0)
            outbound = int(row.get("outbound_qty", 0) or 0)
            unit_weight_kg = float(row.get("unit_weight_kg", 0.0) or 0.0)

            if sku not in summary:
                summary[sku] = {
                    "product_name": name,
                    "total_inbound": 0,
                    "total_outbound": 0,
                    "net_stock": 0,
                    "outbound_gross_weight_kg": 0.0,
                }

            summary[sku]["total_inbound"] += inbound
            summary[sku]["total_outbound"] += outbound
            summary[sku]["net_stock"] += inbound - outbound
            summary[sku]["outbound_gross_weight_kg"] = round(
                summary[sku]["total_outbound"] * unit_weight_kg, 2
            )

    report = {
        "generated_at": datetime.utcnow().isoformat() + "Z",
        "total_skus": len(summary),
        "items": summary,
    }

    Path(output_json).write_text(
        json.dumps(report, indent=2, ensure_ascii=False), encoding="utf-8"
    )
    return report


if __name__ == "__main__":
    print("Logistics Inventory & Packing Summary CLI ready.")
