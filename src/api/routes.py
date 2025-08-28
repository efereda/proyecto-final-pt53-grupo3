"""
This module takes care of starting the API Server, Loading the DB and Adding the endpoints
"""
from flask import Flask, request, jsonify, url_for, Blueprint
from api.models import db, User
from api.utils import generate_sitemap, APIException
from flask_cors import CORS
from flask_bcrypt import Bcrypt

api = Blueprint('api', __name__)
bcrypt = Bcrypt()

# Allow CORS requests to this API
CORS(api)


@api.route('/hello', methods=['POST', 'GET'])
def handle_hello():

    response_body = {
        "message": "Hello! I'm a message that came from the backend, check the network tab on the google inspector and you will see the GET request"
    }

    return jsonify(response_body), 200

@api.route('/user', methods=['POST'])
def create_user():

    data = request.get_json()
    email = data.get("email")
    password = data.get("password")
    first_name = data.get("first_name")
    last_name = data.get("last_name")
    username = data.get("username")

    
    if not email:
        return "El email es obligatorio", 400
    if not first_name:
        return "El nombre es obligatorio", 400
    if not last_name:
        return "El apellido es obligatorio", 400
    if not username:
        return "El nombre de usuario es obligatorio", 400
    if not password:
        return "La contraseña es obligatoria", 400
    if len(password) < 8:
        return "La contraseña debe tener al menos 8 caracteres", 400
    
    existing_user = User.query.filter_by(email=email).first()
    if existing_user:
        return "El correo electrónico ya está en uso", 400
    
    if User.query.filter_by(username=username).first(): 
        return "El nombre de usuario ya está en uso", 400

    
    new_user = User(
        email=email,
        password_hash=password,
        first_name=first_name,
        last_name=last_name,
        username=username,
        is_active=True 
    )

    hashed_password= bcrypt.generate_password_hash(password)
    User.password= hashed_password


    db.session.add(new_user)
    db.session.commit()

    return "Usuario creado exitosamente", 201