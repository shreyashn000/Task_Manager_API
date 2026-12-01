
import re

from flask import Blueprint, request, jsonify
from flask_jwt_extended import create_access_token

from app.extensions import db
from app.models import User

api = Blueprint("api", __name__, url_prefix="/api")


# USER REGISTRATION
@api.route("/register", methods=["POST"])
def register():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "Request body must be valid JSON"}), 400

    username = data.get("username")
    email = data.get("email")
    password = data.get("password")

    if not all(isinstance(value, str) and value.strip()
               for value in [username, email, password]):
        return jsonify({
            "message": "Username, email and password are required"
        }), 400

    username = username.strip()
    email = email.strip().lower()

    if len(username) > 80:
        return jsonify({"message": "Username is too long"}), 400

    if len(password) < 8:
        return jsonify({
            "message": "Password must contain at least 8 characters"
        }), 400

    if not re.fullmatch(r"[^@\s]+@[^@\s]+\.[^@\s]+", email):
        return jsonify({"message": "Invalid email address"}), 400

    existing_user = User.query.filter_by(email=email).first()

    if existing_user:
        return jsonify({"message": "Email already registered"}), 409

    user = User(username=username, email=email)
    user.set_password(password)

    db.session.add(user)
    db.session.commit()

    return jsonify({
        "message": "User registered successfully",
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
    }), 201


# USER LOGIN
@api.route("/login", methods=["POST"])
def login():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "Request body must be valid JSON"}), 400

    email = data.get("email")
    password = data.get("password")

    if not isinstance(email, str) or not email.strip():
        return jsonify({"message": "Email is required"}), 400

    if not isinstance(password, str) or not password:
        return jsonify({"message": "Password is required"}), 400

    email = email.strip().lower()

    user = User.query.filter_by(email=email).first()

    if not user or not user.check_password(password):
        return jsonify({"message": "Invalid email or password"}), 401

    access_token = create_access_token(identity=str(user.id))

    return jsonify({
        "message": "Login successful",
        "access_token": access_token,
        "user": {
            "id": user.id,
            "username": user.username,
            "email": user.email
        }
    }), 200


from flask_jwt_extended import jwt_required, get_jwt_identity
from app.models import Task


# GET TASK BELONGING TO CURRENT USER
def get_user_task(task_id):
    user_id = int(get_jwt_identity())

    return Task.query.filter_by(
        id=task_id,
        user_id=user_id
    ).first()


# CREATE TASK
@api.route("/tasks", methods=["POST"])
@jwt_required()
def create_task():
    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "Request body must be valid JSON"}), 400

    title = data.get("title")
    description = data.get("description", "")

    if not isinstance(title, str) or not title.strip():
        return jsonify({"message": "Task title is required"}), 400

    if len(title.strip()) > 150:
        return jsonify({"message": "Task title is too long"}), 400

    if not isinstance(description, str):
        return jsonify({"message": "Description must be text"}), 400

    task = Task(
        title=title.strip(),
        description=description,
        user_id=int(get_jwt_identity())
    )

    db.session.add(task)
    db.session.commit()

    return jsonify({
        "message": "Task created successfully",
        "task": {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        }
    }), 201


# GET ALL TASKS
@api.route("/tasks", methods=["GET"])
@jwt_required()
def get_tasks():
    user_id = int(get_jwt_identity())

    tasks = Task.query.filter_by(user_id=user_id).all()

    return jsonify({
        "tasks": [
            {
                "id": task.id,
                "title": task.title,
                "description": task.description,
                "completed": task.completed
            }
            for task in tasks
        ]
    }), 200


# GET SINGLE TASK
@api.route("/tasks/<int:task_id>", methods=["GET"])
@jwt_required()
def get_task(task_id):
    task = get_user_task(task_id)

    if not task:
        return jsonify({"message": "Task not found"}), 404

    return jsonify({
        "task": {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        }
    }), 200


# UPDATE TASK
@api.route("/tasks/<int:task_id>", methods=["PUT"])
@jwt_required()
def update_task(task_id):
    task = get_user_task(task_id)

    if not task:
        return jsonify({"message": "Task not found"}), 404

    data = request.get_json(silent=True)

    if not isinstance(data, dict):
        return jsonify({"message": "Request body must be valid JSON"}), 400

    if not data or not set(data).issubset(
        {"title", "description", "completed"}
    ):
        return jsonify({"message": "Provide valid task fields"}), 400

    if "title" in data:
        if not isinstance(data["title"], str) or not data["title"].strip():
            return jsonify({"message": "Title cannot be empty"}), 400

        if len(data["title"].strip()) > 150:
            return jsonify({"message": "Task title is too long"}), 400

        task.title = data["title"].strip()

    if "description" in data:
        if not isinstance(data["description"], str):
            return jsonify({"message": "Description must be text"}), 400

        task.description = data["description"]

    if "completed" in data:
        if not isinstance(data["completed"], bool):
            return jsonify({"message": "Completed must be true or false"}), 400

        task.completed = data["completed"]

    db.session.commit()

    return jsonify({
        "message": "Task updated successfully",
        "task": {
            "id": task.id,
            "title": task.title,
            "description": task.description,
            "completed": task.completed
        }
    }), 200


# DELETE TASK
@api.route("/tasks/<int:task_id>", methods=["DELETE"])
@jwt_required()
def delete_task(task_id):
    task = get_user_task(task_id)

    if not task:
        return jsonify({"message": "Task not found"}), 404

    db.session.delete(task)
    db.session.commit()

    return jsonify({
        "message": "Task deleted successfully"
    }), 200
