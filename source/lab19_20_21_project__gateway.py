import os
import requests
from flask import Flask, request, Response
app = Flask(__name__)
SERVICE_URL = os.environ.get("SERVICE_URL", "http://localhost:5000")
@app.route("/tasks", defaults={"path": ""}, methods=["GET", "POST"])
@app.route("/tasks/<path:path>", methods=["GET", "PUT", "DELETE"])
def proxy(path):
    try:
        response = requests.request(request.method, f"{SERVICE_URL}/tasks" + (f"/{path}" if path else ""), json=request.get_json(silent=True), timeout=3)
        return Response(response.content, response.status_code, content_type=response.headers.get("Content-Type", "application/json"))
    except requests.RequestException:
        return {"error": "Сервис задач недоступен"}, 503
@app.get("/health")
def health():
    return {"status": "ok"}
if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5001)
