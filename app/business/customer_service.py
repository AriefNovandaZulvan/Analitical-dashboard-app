from sqlalchemy.orm import Session
from sqlalchemy import exc

from app.models.Customer import Customer
from app import get_db

def get_customer_data(db: Session = next(get_db())):
    try:
        customers = db.query(Customer).all()
        return [
            {
                "name": customer.name,
                "email": customer.email,
                "dob": str(customer.dob),
                "item_name": customer.item_name,
                "qty": customer.qty,
                "url_item": customer.url_item,
                "payment_amount": customer.payment_amount,
                "payment_date": str(customer.payment_date)
            }
            for customer in customers
        ]
    except exc.ProgrammingError as e:
        print(f"Table error: {e}")
        return []
    except Exception as e:
        print(f"Database error: {e}")
        return []
