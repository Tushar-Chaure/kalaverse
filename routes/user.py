from flask import Blueprint, request, jsonify
from app import db
from models import UserInterest

user_routes = Blueprint('user', __name__)

@user_routes.route('/add-interests', methods=['POST'])
def add_interests():
    data = request.json
    user_id = data['user_id']
    interests = data['interests']

    for i in interests:
        ui = UserInterest(user_id=user_id, interest_id=i)
        db.session.add(ui)

    db.session.commit()
    return jsonify({"message": "Interests added"})