from flask import Blueprint, request, jsonify
from app import db
from models import Post

post_routes = Blueprint('post', __name__)

@post_routes.route('/create-post', methods=['POST'])
def create_post():
    data = request.json

    post = Post(
        user_id=data['user_id'],
        content=data['content'],
        image=data.get('image')
    )

    db.session.add(post)
    db.session.commit()

    return jsonify({"message": "Post created"})

@post_routes.route('/get-posts', methods=['GET'])
def get_posts():
    posts = Post.query.all()

    result = []
    for p in posts:
        result.append({
            "id": p.id,
            "content": p.content,
            "image": p.image
        })

    return jsonify(result)