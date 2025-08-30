from flask import Blueprint, request, jsonify
from services.user_service import (
    create_user,
    get_all_users,
    update_user,
    delete_user
)

user_bp = Blueprint("user", __name__)

# Create
@user_bp.route("/add_user", methods=["POST"])
def add_user():
    data = request.get_json()
    result, status = create_user(data)
    return jsonify(result), status

# Read
@user_bp.route("/", methods=["GET"])
def list_users():
    result, status = get_all_users()
    return jsonify(result), status

# Update
@user_bp.route("/<id>", methods=["PUT"])
def edit_user(id):
    data = request.get_json()
    result, status = update_user(id, data)
    return jsonify(result), status

# Delete
@user_bp.route("/<id>", methods=["DELETE"])
def remove_user(id):
    result, status = delete_user(id)
    return jsonify(result), status
