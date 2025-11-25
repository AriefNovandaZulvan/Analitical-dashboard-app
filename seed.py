from app import db, create_app
from app.models.models import Customer, Order, Rating
from datetime import datetime, timedelta

def seed_database():
    app = create_app()
    
    with app.app_context():
        # Create tables
        db.create_all()
        
        # Create sample customer
        customer = Customer(
            name="John Doe",
            email="john@example.com",
            dob=datetime(1990, 1, 1).date()
        )
        
        # Create sample order
        order = Order(
            customer=customer,
            item_name="Sample Item",
            qty=2,
            url_item="http://example.com/item/123",
            payment_amount=100.0,
            payment_date=datetime.now()
        )
        
        db.session.add(customer)
        db.session.add(order)
        db.session.commit()
        
        print("Database seeded successfully!")

if __name__ == "__main__":
    seed_database()
