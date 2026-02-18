def render_receipt_html(receipt: dict) -> str:
    items_html = "".join(
        f"""
        <tr>
            <td>{i['name']}</td>
            <td>{i['qty']}</td>
            <td>{i['unit_price']}</td>
            <td>{i['line_total']}</td>
        </tr>
        """
        for i in receipt["items"]
    )

    return f"""
    <html>
    <head>
        <style>
            body {{ font-family: Arial; }}
            table {{ width: 100%; border-collapse: collapse; }}
            td, th {{ border: 1px solid #ddd; padding: 6px; }}
        </style>
    </head>
    <body>
        <h2>Receipt {receipt['receipt_number']}</h2>
        <p>Date: {receipt['date']}</p>
        <p>Cashier: {receipt['employee']['name']}</p>

        <table>
            <tr>
                <th>Item</th><th>Qty</th><th>Unit</th><th>Total</th>
            </tr>
            {items_html}
        </table>

        <h3>Total: {receipt['totals']['total']}</h3>
        <h3>Paid: {receipt['totals']['paid']}</h3>
        <h3>Credit: {receipt['totals']['credit']}</h3>

        <h2>Status: {receipt['status']}</h2>
    </body>
    </html>
    """
