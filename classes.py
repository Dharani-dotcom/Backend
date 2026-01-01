from flask import Blueprint, request, jsonify
from models import Class
from app import db
from flask_jwt_extended import jwt_required, get_jwt_identity
from models import User

class_bp = Blueprint('classes', __name__)

def is_admin():
    user_id = get_jwt_identity()
    user = User.query.get(user_id)
    return user.role == "admin"

@class_bp.route('/', methods=['GET'])
def get_classes():
    classes = Class.query.all()
    result = []
    for c in classes:
        result.append({
            'id': c.id,
            'title': c.title,
            'subject': c.subject,
            'date': c.date.strftime('%Y-%m-%d %H:%M'),
            'price': c.price,
            'seats': c.seats
        })
    return jsonify(result)

# Admin-only: Add Class
@class_bp.route('/add', methods=['POST'])
@jwt_required()
def add_class():
    if not is_admin():
        return jsonify({'msg': 'Admin access required'}), 403

    data = request.json
    new_class = Class(
        title=data['title'],
        subject=data['subject'],
        date=data['date'],
        price=data['price'],
        seats=data.get('seats', 10)
    )
    db.session.add(new_class)
    db.session.commit()
    return jsonify({'msg': 'Class added successfully'})

# Admin-only: Update Class
@class_bp.route('/update/<int:class_id>', methods=['PUT'])
@jwt_required()
def update_class(class_id):
    if not is_admin():
        return jsonify({'msg': 'Admin access required'}), 403

    cls = Class.query.get(class_id)
    if not cls:
        return jsonify({'msg': 'Class not found'}), 404

    data = request.json
    cls.title = data.get('title', cls.title)
    cls.subject = data.get('subject', cls.subject)
    cls.date = data.get('date', cls.date)
    cls.price = data.get('price', cls.price)
    cls.seats = data.get('seats', cls.seats)

    db.session.commit()
    return jsonify({'msg': 'Class updated successfully'})

# Admin-only: Delete Class
@class_bp.route('/delete/<int:class_id>', methods=['DELETE'])
@jwt_required()
def delete_class(class_id):
    if not is_admin():
        return jsonify({'msg': 'Admin access required'}), 403

    cls = Class.query.get(class_id)
    if not cls:
        return jsonify({'msg': 'Class not found'}), 404

    db.session.delete(cls)
    db.session.commit()
    return jsonify({'msg': 'Class deleted successfully'})
