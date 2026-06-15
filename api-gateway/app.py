from flask import Flask, request, jsonify
import requests
import os

app = Flask(__name__)

USER_SERVICE_URL = os.getenv('USER_SERVICE_URL', 'http://localhost:5001')
POST_SERVICE_URL = os.getenv('POST_SERVICE_URL', 'http://localhost:5002')
NOTIF_SERVICE_URL = os.getenv('NOTIF_SERVICE_URL', 'http://localhost:5003')

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "service": "api-gateway"})

@app.route('/api/users/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def proxy_users(path):
    resp = requests.request(
        method=request.method,
        url=f"{USER_SERVICE_URL}/users/{path}",
        headers={key: value for (key, value) in request.headers if key != 'Host'},
        data=request.get_data(),
        cookies=request.cookies,
        allow_redirects=False)
    excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
    headers = [(name, value) for (name, value) in resp.raw.headers.items()
               if name.lower() not in excluded_headers]
    return (resp.content, resp.status_code, headers)

@app.route('/api/posts', defaults={'path': ''}, methods=['GET', 'POST', 'PUT', 'DELETE'])
@app.route('/api/posts/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def proxy_posts(path):
    url = f"{POST_SERVICE_URL}/posts/{path}" if path else f"{POST_SERVICE_URL}/posts"
    resp = requests.request(
        method=request.method,
        url=url,
        headers={key: value for (key, value) in request.headers if key != 'Host'},
        data=request.get_data(),
        cookies=request.cookies,
        allow_redirects=False)
    excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
    headers = [(name, value) for (name, value) in resp.raw.headers.items()
               if name.lower() not in excluded_headers]
    return (resp.content, resp.status_code, headers)

@app.route('/api/notifications/<path:path>', methods=['GET', 'POST', 'PUT', 'DELETE'])
def proxy_notifications(path):
    resp = requests.request(
        method=request.method,
        url=f"{NOTIF_SERVICE_URL}/notifications/{path}",
        headers={key: value for (key, value) in request.headers if key != 'Host'},
        data=request.get_data(),
        cookies=request.cookies,
        allow_redirects=False)
    excluded_headers = ['content-encoding', 'content-length', 'transfer-encoding', 'connection']
    headers = [(name, value) for (name, value) in resp.raw.headers.items()
               if name.lower() not in excluded_headers]
    return (resp.content, resp.status_code, headers)

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
