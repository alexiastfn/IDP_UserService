from flask import current_app
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from werkzeug.security import generate_password_hash, check_password_hash
from models.user import User
from db import db
import datetime
from flask import request

class UserService:
    def register_user(self, username, password):
        existing_user = User.query.filter_by(username=username).first()
        if existing_user:
            return None
            
        hashed_password = generate_password_hash(password, method='pbkdf2:sha256')
        new_user = User(username=username, password=hashed_password)
        db.session.add(new_user)
        db.session.commit()
        return new_user
    
    def login_user(self, username, password):
        user = User.query.filter_by(username=username).first()
        if user and check_password_hash(user.password, password):
            access_token = create_access_token(identity=username, additional_claims={"iss": "InstrumentePentruDezvoltareaProgramelorTM"}, expires_delta=datetime.timedelta(days=7))
            return access_token
        return None
    
    # def validate_token(self):
    #     current_user = get_jwt_identity()
    #     return current_user

    def validate_and_get_username(self):
        current_user = get_jwt_identity()
        return current_user
    
    def find_user_by_username(self, username):
        return User.query.filter_by(username=username).first()