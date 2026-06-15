from flask import Flask, jsonify, request
import datetime

app = Flask(__name__)

posts = [
    {"id": "1", "user_id": "1", "content": "Hello World! My first post on this new app.", "timestamp": datetime.datetime.utcnow().isoformat()},
    {"id": "2", "user_id": "2", "content": "This app looks amazing! Love the design.", "timestamp": datetime.datetime.utcnow().isoformat()}
]

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "post-service"})

@app.route('/posts', methods=['GET'])
def get_posts():
    return jsonify({"posts": posts})

@app.route('/posts', methods=['POST'])
def create_post():
    data = request.json
    new_post = {
        "id": str(len(posts) + 1),
        "user_id": data.get("user_id"),
        "content": data.get("content"),
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    posts.insert(0, new_post)
    return jsonify(new_post), 201

@app.route('/posts/<post_id>', methods=['GET'])
def get_post(post_id):
    post = next((p for p in posts if p["id"] == post_id), None)
    if post:
        return jsonify(post)
    return jsonify({"error": "Post not found"}), 404

@app.route('/posts/user/<user_id>', methods=['GET'])
def get_user_posts(user_id):
    user_posts = [p for p in posts if p["user_id"] == user_id]
    return jsonify({"posts": user_posts})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5002)
