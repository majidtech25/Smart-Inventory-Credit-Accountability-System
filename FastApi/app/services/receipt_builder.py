from sqlalchemy.orm import Session
from fastapi import HTTPException

def build_receipt(db: Session, sale_id: int):
    from app.models.sale import Sale
    from app.models.sale_item import SaleItem
    from app.models.user import User
    from app.models.credit import Credit

    sale = db.query(Sale).filter_by(id=sale_id).first()
    if not sale:
        raise HTTPException(status_code=404, detail="Sale not found")

    employee = db.query(User).filter_by(id=sale.employee_id).first()
    items = db.query(SaleItem).filter_by(sale_id=sale.id).all()

    credit = db.query(Credit).filter_by(sale_id=sale.id).first()

    payment_status = (
        "PAID" if sale.credit_amount == 0
        else "FULL CREDIT" if sale.paid_amount == 0
        else "PARTIAL CREDIT"
    )

    return {
        "receipt_number": sale.receipt_number,
        "date": sale.created_at.isoformat(),
        "employee": {
            "id": employee.id,
            "name": employee.email
        },
        "items": [
            {
                "name": i.product_name,
                "qty": i.quantity,
                "unit_price": i.unit_price,
                "line_total": i.line_total
            }
            for i in items
        ],
        "totals": {
            "total": sale.total_amount,
            "paid": sale.paid_amount,
            "credit": sale.credit_amount
        },
        "credit": {
            "exists": credit is not None,
            "cleared": credit.is_cleared if credit else None
        },
        "status": payment_status
    }
