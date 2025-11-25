from datetime import datetime, timedelta
from app.models.models import Order
from app import db
from flask import current_app

def send_rating_request():
    # Calculate the date 7 days ago from today
    seven_days_ago = datetime.utcnow() - timedelta(days=7)
    
    # Find orders that were paid 7 days ago and don't have a rating yet
    orders = Order.query.filter(
        Order.payment_date <= seven_days_ago,
        Order.rating == None
    ).all()
    
    # For each order, send an email requesting rating (mock implementation)
    for order in orders:
        # In a real implementation, this would send an actual email
        print(f"Sending rating request email to customer for order {order.id}")
        
        # Here we could integrate with an email service like SendGrid, SMTP, etc.
        # For now, we'll just log to console
        current_app.logger.info(f"Rating request sent for Order ID: {order.id}")
