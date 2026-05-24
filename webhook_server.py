from flask import Flask, request, jsonify
import json
import os

app = Flask(__name__)

# 🔥 Get absolute path of this script's directory
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

@app.route("/update-detection", methods=["POST"])
def update_detection():
    data = request.json

    print("📩 Received webhook:", data)
    print("📂 Writing to:", CONFIG_PATH)

    target = data.get("target")

    if not target:
        return jsonify({"status": "error", "message": "No target provided"}), 400

    # ✅ Always write to the correct config.json
    with open(CONFIG_PATH, "w") as f:
        json.dump({"target_object": target}, f)

    print("✅ Detection target updated to:", target)

    return jsonify({"status": "success"})

if __name__ == "__main__":
    print("🚀 Starting webhook server...")
    print("📂 Working directory:", os.getcwd())
    print("📄 Config path:", CONFIG_PATH)
    app.run(host="0.0.0.0", port=5000)
