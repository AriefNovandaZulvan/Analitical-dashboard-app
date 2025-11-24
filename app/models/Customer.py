from sqlalchemy import Column, Integer, String, Float, Date

from . import Base

class Customer(Base):
    __tablename__ = 'customers'

    id = Column(Integer, primary_key=True)
    name = Column(String(100))
    email = Column(String(100))
    dob = Column(Date)
    item_name = Column(String(100))
    qty = Column(Integer)
    url_item = Column(String(200))
    payment_amount = Column(Float)
    payment_date = Column(Date)
