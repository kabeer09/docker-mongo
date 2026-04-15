from flask import Flask, request, jsonify
from pymongo import MongoClient
from bson.objectid import ObjectId

app = Flask(__name__)

# Connect to MongoDB (running in Docker)
client = MongoClient("mongodb://admin:12345@localhost:27017/")
db = client["mydatabase"]
collection = db["users"]

# Home route
@app.route('/')
def home():
    return "Flask MongoDB CRUD API Running 🚀"

# CREATE
@app.route('/users', methods=['POST'])
def create_user():
    data = request.json
    result = collection.insert_one(data)
    return jsonify({"id": str(result.inserted_id)})

# READ ALL
@app.route('/users', methods=['GET'])
def get_users():
    users = []
    for user in collection.find():
        user["_id"] = str(user["_id"])
        users.append(user)
    return jsonify(users)

# READ ONE
@app.route('/users/<id>', methods=['GET'])
def get_user(id):
    user = collection.find_one({"_id": ObjectId(id)})
    if user:
        user["_id"] = str(user["_id"])
        return jsonify(user)
    return jsonify({"error": "User not found"}), 404

# UPDATE
@app.route('/users/<id>', methods=['PUT'])
def update_user(id):
    data = request.json
    result = collection.update_one(
        {"_id": ObjectId(id)},
        {"$set": data}
    )
    return jsonify({"updated": result.modified_count})

# DELETE
@app.route('/users/<id>', methods=['DELETE'])
def delete_user(id):
    result = collection.delete_one({"_id": ObjectId(id)})
    return jsonify({"deleted": result.deleted_count})

if __name__ == '__main__':
    app.run(debug=True)