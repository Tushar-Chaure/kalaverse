from flask import Blueprint, request, jsonify
from app import db
from models import Product

market_routes = Blueprint('market', __name__)

@market_routes.route('/add-product', methods=['POST'])
def add_product():
    data = request.json

    product = Product(
        title=data['title'],
        price=data['price'],
        artist_id=data['artist_id']
    )

    db.session.add(product)
    db.session.commit()

    return jsonify({"message": "Product added"})

@market_routes.route('/products', methods=['GET'])
def get_products():
    products = Product.query.all()

    result = []
    for p in products:
        result.append({
            "title": p.title,
            "price": p.price
        })

    return jsonify(result)