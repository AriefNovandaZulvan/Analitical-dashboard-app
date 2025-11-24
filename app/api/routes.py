from flask import jsonify, request
from ..business.customer_service import get_customer_data
from ..business.rating_service import save_rating
from .. import app

@app.route('/api/test', methods=['GET'])
def test_api():
    return jsonify({"message": "API is working!"})

@app.route('/api/customers', methods=['GET'])
def get_customers():
    customers = get_customer_data()
    return jsonify(customers)

@app.route('/api/ratings', methods=['POST'])
def submit_rating():
    data = request.get_json()
    result = save_rating(data)
    return jsonify({"message": "Rating received", "data": result})
