"""Sample API implementing the resources documented in the repo.

Routes (see README.md and the v1/*.md descriptors):
    GET  /api/v1/fruits/
    GET  /api/v1/vegetables/
    POST /api/v1/vegetables/
    GET  /api/v1/nuts/
    POST /api/v1/nuts/
"""
import os

from flask import Flask, jsonify, request

app = Flask(__name__)

# In-memory data stores seeded with a few sample items.
DATA = {
    "fruits": ["apple", "banana", "orange"],
    "vegetables": ["carrot", "potato"],
    "nuts": ["almond", "cashew"],
}


@app.get("/health")
def health():
    return jsonify(status="ok")


@app.get("/api/v1/")
def index():
    return jsonify(
        resource="v1",
        routes=["/api/v1/fruits/", "/api/v1/vegetables/", "/api/v1/nuts/"],
    )


@app.get("/api/v1/fruits/")
def list_fruits():
    return jsonify(fruits=DATA["fruits"])


@app.get("/api/v1/vegetables/")
def list_vegetables():
    return jsonify(vegetables=DATA["vegetables"])


@app.post("/api/v1/vegetables/")
def create_vegetable():
    return _create("vegetables")


@app.get("/api/v1/nuts/")
def list_nuts():
    return jsonify(nuts=DATA["nuts"])


@app.post("/api/v1/nuts/")
def create_nut():
    return _create("nuts")


def _create(resource):
    payload = request.get_json(silent=True) or {}
    name = payload.get("name")
    if not name:
        return jsonify(error="'name' is required"), 400
    DATA[resource].append(name)
    return jsonify({resource[:-1]: name}), 201


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "8000"))
    app.run(host="0.0.0.0", port=port)
