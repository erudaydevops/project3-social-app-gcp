from flask import Flask, jsonify, request
import datetime

app = Flask(__name__)

notifications = []

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "notification-service"})

@app.route('/notifications/<user_id>', methods=['GET'])
def get_notifications(user_id):
    user_notifs = [n for n in notifications if n["user_id"] == user_id]
    return jsonify({"notifications": user_notifs})

@app.route('/notify', methods=['POST'])
def notify():
    data = request.json
    new_notif = {
        "id": str(len(notifications) + 1),
        "user_id": data.get("user_id"),
        "type": data.get("type"), # like, comment, follow
        "message": data.get("message"),
        "timestamp": datetime.datetime.utcnow().isoformat()
    }
    notifications.insert(0, new_notif)
    return jsonify(new_notif), 201

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5003)
