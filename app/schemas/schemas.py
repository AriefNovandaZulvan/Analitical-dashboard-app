from marshmallow_sqlalchemy import SQLAlchemyAutoSchema
from app.models.models import Customer, Order, Rating

class CustomerSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Customer
        load_instance = True
        include_relationships = True
        
class OrderSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Order
        load_instance = True
        exclude = ('customer', 'rating')

class RatingSchema(SQLAlchemyAutoSchema):
    class Meta:
        model = Rating
        load_instance = True
        exclude = ('order',)
