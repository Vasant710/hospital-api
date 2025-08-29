from flask import Flask, jsonify

app = Flask(__name__)

@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"}), 200

@app.route("/doctors", methods=["GET"])
def doctors():
    return jsonify([
        {"id": 1, "name": "Dr. Smith"},
        {"id": 2, "name": "Dr. Alice"}
    ])

@app.route("/patients", methods=["GET"])
def patients():
    return jsonify([
        {"id": 1, "name": "John Doe"},
        {"id": 2, "name": "Jane Roe"}
    ])
@app.route("/", methods=["GET"])
def home():
    return {"message": "Welcome to Hospital API. Try /health, /doctors, /patients"}, 200
if __name__ == "__main__":
    # Render sets its own PORT env variable, but locally you can still use 5000
    import os
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
