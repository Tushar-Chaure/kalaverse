from flask import Flask
from flask_sqlalchemy import SQLAlchemy
from flask_cors import CORS

app = Flask(__name__)

# Database config
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)
CORS(app)

# Import models
from models import *

# Import routes
from routes.auth import auth_routes
from routes.user import user_routes
from routes.post import post_routes
from routes.marketplace import market_routes

# Register routes
app.register_blueprint(auth_routes)
app.register_blueprint(user_routes)
app.register_blueprint(post_routes)
app.register_blueprint(market_routes)

# Create DB
@app.before_first_request
def create_tables():
    db.create_all()

if __name__ == "__main__":
    app.run(debug=True)