from flask import Flask
from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker

app = Flask(__name__)

# Database configuration
DATABASE_URI = 'mysql+pymysql://root:@localhost/analytical_db'
app.config["SQLALCHEMY_TRACK_MODIFICATIONS"] = False
engine = create_engine(DATABASE_URI)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.cli.command("init-db")
def init_db():
    """Initialize the database."""
    from app.models.Customer import Customer
    from app.models.Rating import Rating
    Base.metadata.create_all(bind=engine)
    print("Initialized the database.")
    
from app.api import routes
