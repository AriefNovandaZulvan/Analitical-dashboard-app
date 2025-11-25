from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.models.models import Order
from app.schemas.schemas import OrderSchema

order_bp = Blueprint('order', __name__, url_prefix='/api/orders')
order_schema = OrderSchema()
orders_schema = OrderSchema(many=True)

@order_bp.route('/', methods=['GET'])
@jwt_required()
def get_orders():
    try:
        orders = Order.query.all()
        return orders_schema.jsonify(orders)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
