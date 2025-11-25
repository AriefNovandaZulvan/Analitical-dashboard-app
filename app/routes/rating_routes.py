from flask import Blueprint, jsonify, request
from flask_jwt_extended import jwt_required
from app.models.models import Rating, Order
from app.schemas.schemas import RatingSchema
from app import db

rating_bp = Blueprint('rating', __name__, url_prefix='/api/ratings')
rating_schema = RatingSchema()
ratings_schema = RatingSchema(many=True)

@rating_bp.route('/', methods=['GET'])
@jwt_required()
def get_ratings():
    try:
        ratings = Rating.query.all()
        return ratings_schema.jsonify(ratings)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

@rating_bp.route('/', methods=['POST'])
@jwt_required()
def submit_rating():
    try:
        data = request.get_json()
        order_id = data.get('order_id')
        rating_value = data.get('rating_value')
        
        if not order_id or rating_value is None:
            return jsonify({"error": "Missing required fields (order_id, rating_value)"}), 400
            
        # Check if rating already exists for this order
        order = Order.query.get(order_id)
        if not order:
            return jsonify({"error": "Order not found"}), 404
            
        if order.rating:
            return jsonify({"error": "Rating already submitted for this order"}), 400
            
        new_rating = Rating(
            order_id=order_id,
            rating_value=rating_value,
            feedback=data.get('feedback')
        )
        
        db.session.add(new_rating)
        db.session.commit()
        
        return rating_schema.jsonify(new_rating), 201
        
    except Exception as e:
        db.session.rollback()
        return jsonify({"error": str(e)}), 500
