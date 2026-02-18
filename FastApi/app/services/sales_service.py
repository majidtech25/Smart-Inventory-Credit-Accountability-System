from fastapi import HTTPException
from sqlalchemy.orm import Session

def create_sale(
    db: Session,
    organization_id: int,
    employee_id: int,
    sales_day_id: int,
    items: list[dict],
    paid_amount: float
):
    from app.models.sale import Sale
    from app.models.sale_item import SaleItem
    from app.models.sales_day import SalesDay
    from app.models.credit import Credit
    from app.services.receipt_service import generate_receipt_number
    from app.services.audit_auto import auto_log


    sales_day = db.query(SalesDay).filter_by(id=sales_day_id).first()
    if not sales_day or sales_day.is_closed:
        raise HTTPException(status_code=400, detail="Sales day closed")

    if not items:
        raise HTTPException(status_code=400, detail="Sale must have items")

    total = 0.0
    sale_items = []

    for item in items:
        line_total = item["quantity"] * item["unit_price"]
        total += line_total

        sale_items.append(
            SaleItem(
                product_name=item["product_name"],
                quantity=item["quantity"],
                unit_price=item["unit_price"],
                line_total=line_total
            )
        )

    if paid_amount < 0 or paid_amount > total:
        raise HTTPException(status_code=400, detail="Invalid paid amount")

    credit_amount = total - paid_amount

    receipt_number = generate_receipt_number(
        db, organization_id, sales_day.date
    )

    sale = Sale(
        organization_id=organization_id,
        sales_day_id=sales_day_id,
        employee_id=employee_id,
        receipt_number=receipt_number,
        total_amount=total,
        paid_amount=paid_amount,
        credit_amount=credit_amount
    )

    db.add(sale)
    db.flush()

    for si in sale_items:
        si.sale_id = sale.id
        db.add(si)

    # 🔥 AUTO-CREATE CREDIT
    if credit_amount > 0:
        credit = Credit(
            sale_id=sale.id,
            sales_day_id=sales_day_id,
            employee_id=employee_id,
            amount=credit_amount
        )
        db.add(credit)

    auto_log(
    db=db,
    instance=sale,
    action="CREATE",
    user_id=employee_id,
    organization_id=organization_id
)

   

    db.commit()
    db.refresh(sale)
    return sale
