from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.models.models import Customer
from app.schemas.schemas import CustomerSchema

customer_bp = Blueprint('customer', __name__, url_prefix='/api/customers')
customer_schema = CustomerSchema()
customers_schema = CustomerSchema(many=True)

@customer_bp.route('/', methods=['GET'])
@jwt_required()
def get_customers():
    try:
        page = request.args.get('page', 1, type=int)
        per_page = request.args.get('per_page', 100, type=int)
        
        customers = Customer.query.paginate(page=page, per_page=per_page)
        return customers_schema.jsonify(customers.items)
    except Exception as e:
        return jsonify({"error": str(e)}), 500
