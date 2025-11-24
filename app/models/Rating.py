from sqlalchemy import Column, Integer, String, DateTime, ForeignKey
from . import Base
from datetime import datetime

class Rating(Base):
    __tablename__ = 'ratings'

    id = Column(Integer, primary_key=True)
    customer_id = Column(Integer, ForeignKey('customers.id'))
    rating = Column(Integer)
    comment = Column(String(500))
    created_at = Column(DateTime, default=datetime.utcnow)
