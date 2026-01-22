from settings import get_settings
from sqlalchemy import func, text
from sqlmodel import select
from datetime import datetime
settings = get_settings()
from order.models import PurchaseOrder

def generate_po_number(session) -> str:
    date_part = datetime.now().strftime("%Y%m%d")

    # lock table until transaction finishes
    session.exec(text("LOCK TABLE purchaseorder IN EXCLUSIVE MODE"))

    last_count = session.exec(
        select(func.count(PurchaseOrder.id))
    ).one()

    next_number = last_count + 1
    return f"{settings.COMPANY_CODE}-PO-{date_part}-{next_number:05d}"