import sys
from pathlib import Path
sys.path.append(str(Path(__file__).parent.parent.parent))

from apscheduler.schedulers.background import BackgroundScheduler
from datetime import datetime, timedelta
from app.business.customer_service import get_customer_data
from app import app

def send_rating_request():
    customers = get_customer_data()
    today = datetime.now().date()
    seven_days_ago = today - timedelta(days=7)
    
    for customer in customers:
        payment_date = datetime.strptime(customer['payment_date'], '%Y-%m-%d').date()
        
        if payment_date == seven_days_ago:
            # Implement logic to send rating request via email or WhatsApp
            print(f"Sending rating request to {customer['email']}")

def schedule_email_jobs():
    scheduler = BackgroundScheduler()
    # Schedule to run daily at 00:00
    scheduler.add_job(send_rating_request, 'cron', hour=0, minute=0)
    scheduler.start()

if __name__ == "__main__":
    with app.app_context():
        schedule_email_jobs()
