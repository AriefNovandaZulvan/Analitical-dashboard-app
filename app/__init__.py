from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_marshmallow import Marshmallow
from flask_swagger import swagger
from flask_jwt_extended import JWTManager
from apscheduler.schedulers.background import BackgroundScheduler
import os
from dotenv import load_dotenv
from datetime import datetime, timedelta

# Load environment variables from .env file
load_dotenv()

# Initialize extensions
db = SQLAlchemy()
ma = Marshmallow()
jwt = JWTManager()
scheduler = BackgroundScheduler()

def create_app():
    app = Flask(__name__)
    
    # Configure the app
    app.config.from_object('config.Config')
    
    # Initialize extensions with app
    db.init_app(app)
    ma.init_app(app)
    
    # Initialize Swagger and add security definitions
    swagger_obj = swagger(app)
    jwt.init_app(app)
    scheduler.start()
    
    # Add JWT security scheme to Swagger documentation
    with app.app_context():
        swagger_obj['securityDefinitions'] = {
            'Bearer': {
                'type': 'apiKey',
                'in': 'header',
                'name': 'Authorization'
            }
        }
        swagger_obj['security'] = [{'Bearer': []}]
    
    from app.tasks import send_rating_request
    
    # Schedule email job to run daily at 00:00
    scheduler.add_job(func=send_rating_request, trigger='cron', hour=0)
    
    # Import and register routes
    from app.routes.customer_routes import customer_bp
    from app.routes.order_routes import order_bp
    from app.routes.rating_routes import rating_bp
    
    app.register_blueprint(customer_bp)
    app.register_blueprint(order_bp)
    app.register_blueprint(rating_bp)
    
    return app
