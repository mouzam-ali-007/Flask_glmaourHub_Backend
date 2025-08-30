from bson.objectid import ObjectId
from config.db import mongo
from utilities.response import success_response, error_response

def create_user(data):
    name = data.get("name")
    email = data.get("email")

    if not name or not email:
        return error_response("Name and Email are required", 400)

    user_id = mongo.db.users.insert_one({"name": name, "email": email}).inserted_id
    return success_response(
        {"id": str(user_id), "name": name, "email": email},
        "User created successfully",
        201
    )

def get_all_users():
    users = mongo.db.users.find()
    user_list = [{"id": str(u["_id"]), "name": u["name"], "email": u["email"]} for u in users]
    return success_response(user_list)

def update_user(user_id, data):
    if not ObjectId.is_valid(user_id):
        return error_response("Invalid ID", 400)

    result = mongo.db.users.update_one(
        {"_id": ObjectId(user_id)},
        {"$set": {"name": data.get("name"), "email": data.get("email")}}
    )

    if result.matched_count == 0:
        return error_response("User not found", 404)

    return success_response({}, "User updated successfully")

def delete_user(user_id):
    if not ObjectId.is_valid(user_id):
        return error_response("Invalid ID", 400)

    result = mongo.db.users.delete_one({"_id": ObjectId(user_id)})

    if result.deleted_count == 0:
        return error_response("User not found", 404)

    return success_response({}, "User deleted successfully")
