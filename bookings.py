from flask import Blueprint, request, jsonify
from models import Booking, Class
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity

booking_bp = Blueprint('booking', __name__)

@booking_bp.route('/book', methods=['POST'])
@jwt_required()
def book_class():
    user_id = get_jwt_identity()
    data = request.json
    class_id = data.get('class_id')

    cls = Class.query.get(class_id)
    if not cls:
        return jsonify({'msg': 'Class not found'}), 404

    if cls.seats <= 0:
        return jsonify({'msg': 'No seats available'}), 400

    # Simulate payment success
    payment_status = "paid"

    booking = Booking(
        user_id=user_id,
        class_id=class_id,
        payment_status=payment_status
    )

    cls.seats -= 1
    db.session.add(booking)
    db.session.commit()

    return jsonify({'msg': 'Booking successful', 'class': cls.title})
