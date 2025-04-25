from flask import Flask, request
from flask_sqlalchemy import SQLAlchemy
from flask_jwt_extended import JWTManager
import os
from config import Configuration
from db import db

app = Flask(__name__)
app.config.from_object(Configuration)

db.init_app(app)
jwt = JWTManager(app)

from routes.users import users_bp
app.register_blueprint(users_bp)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get('PORT', 5000)))