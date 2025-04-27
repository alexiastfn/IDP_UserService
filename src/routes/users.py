from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token, jwt_required, get_jwt_identity
from services.user_service import UserService
from config import Configuration
import jwt



users_bp = Blueprint('users', __name__)
user_service = UserService()

@users_bp.route('/register', methods=['POST'])
def register():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({"msg": "Username and password are required"}), 400
    
    user = user_service.register_user(username, password)
    if user:
        return jsonify({"msg": "User registered successfully"}), 201
    return jsonify({"msg": "User registration failed"}), 400




@users_bp.route('/login', methods=['POST'])
def login():
    data = request.get_json()
    username = data.get('username')
    password = data.get('password')
    
    if not username or not password:
        return jsonify({"msg": "Username and password are required"}), 400
    
    token = user_service.login_user(username, password)
    if token:
        return jsonify(access_token=token), 200
    return jsonify({"msg": "Invalid username or password"}), 401





@users_bp.route('/validate', methods=['GET'])
def validate():
    auth_header = request.headers.get('Authorization', '')
    if not auth_header.startswith('Bearer '):
        return jsonify({"msg": "Missing or invalid Authorization header"}), 401

    token = auth_header.split(" ")[1]

    try:
        payload = jwt.decode(token, Configuration.JWT_SECRET_KEY, algorithms=["HS256"])
        username = payload.get("sub")
        if not username:
            return jsonify({"msg": "Token missing 'sub' claim"}), 401
        return jsonify({"username": username}), 200
    except jwt.ExpiredSignatureError:
        return jsonify({"msg": "Token has expired"}), 401
    except jwt.InvalidTokenError:
        return jsonify({"msg": "Invalid token"}), 401
    

@users_bp.route('/user_exists', methods=['POST'])
def user_exists():
    data = request.get_json()
    username = data.get('username')

    if not username:
        return jsonify({"msg": "Username is required"}), 400

    user = user_service.find_user_by_username(username)
    if user:
        return jsonify({"exists": True}), 200
    else:
        return jsonify({"exists": False}), 200