from flask import Flask, jsonify, request
import os

app = Flask(__name__)

users = {
    "1": {"id": "1", "name": "Uday", "email": "uday@example.com"},
    "2": {"id": "2", "name": "Alice", "email": "alice@example.com"}
}

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "user-service"})

@app.route('/users', methods=['GET'])
def get_users():
    return jsonify({"users": list(users.values())})

@app.route('/users/<user_id>', methods=['GET'])
def get_user(user_id):
    if user_id in users:
        return jsonify(users[user_id])
    return jsonify({"error": "User not found"}), 404

@app.route('/users/register', methods=['POST'])
def register():
    data = request.json
    new_id = str(len(users) + 1)
    users[new_id] = {"id": new_id, "name": data.get("name"), "email": data.get("email")}
    return jsonify(users[new_id]), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001)
