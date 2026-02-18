def render_thermal_receipt(receipt: dict):
    lines = []

    lines.append({"type": "center", "text": "SMART INVENTORY SYSTEM"})
    lines.append({"type": "center", "text": "------------------------"})

    lines.append({"type": "left", "text": f"Receipt: {receipt['receipt_number']}"})
    lines.append({"type": "left", "text": f"Date: {receipt['date'][:19]}"})
    lines.append({"type": "left", "text": f"Cashier: {receipt['employee']['name']}"})
    lines.append({"type": "left", "text": "------------------------"})

    for item in receipt["items"]:
        lines.append({
            "type": "left",
            "text": f"{item['name']} x{item['qty']}"
        })
        lines.append({
            "type": "right",
            "text": f"{item['line_total']:.2f}"
        })

    lines.append({"type": "left", "text": "------------------------"})
    lines.append({"type": "left", "text": f"TOTAL: {receipt['totals']['total']:.2f}"})
    lines.append({"type": "left", "text": f"PAID: {receipt['totals']['paid']:.2f}"})
    lines.append({"type": "left", "text": f"CREDIT: {receipt['totals']['credit']:.2f}"})
    lines.append({"type": "center", "text": f"STATUS: {receipt['status']}"})

    lines.append({"type": "center", "text": "------------------------"})
    lines.append({"type": "center", "text": "THANK YOU"})

    return {
        "printer": "thermal",
        "lines": lines
    }
