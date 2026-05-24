import cv2
import requests
import time
import json
import os
from ultralytics import YOLO

API_URL = "https://core.aimicromind.com/api/v1/prediction/8e8a59f5-431f-4042-87ea-81678681b55c"

CHECK_INTERVAL = 5  # seconds
COOLDOWN_SECONDS = 10

# ------------------------
# Config Handling (Absolute Path)
# ------------------------

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_PATH = os.path.join(BASE_DIR, "config.json")

def read_target():
    with open(CONFIG_PATH, "r") as f:
        return json.load(f)["target_object"].lower()

def write_target(new_target):
    with open(CONFIG_PATH, "w") as f:
        json.dump({"target_object": new_target.lower()}, f)
    print("✅ Detection changed to:", new_target)

# ------------------------
# Call Agent (polling)
# ------------------------

def check_agent_for_updates():
    try:
        response = requests.post(API_URL, json={
            "question": "Check if there is a new detection change command."
        })

        result = response.json()

        text = result["outputs"][0]["outputs"][0]["results"]["message"]["text"]
        data = json.loads(text)

        if data.get("action") == "change_target":
            write_target(data.get("target"))

    except:
        pass

# ------------------------
# YOLO Setup
# ------------------------

model = YOLO("yolov8n.pt")
cap = cv2.VideoCapture(0)

last_trigger = 0
last_check = 0

print("🚀 Detection system running...")

while True:

    # 🔁 Poll agent
    if time.time() - last_check > CHECK_INTERVAL:
        check_agent_for_updates()
        last_check = time.time()

    ret, frame = cap.read()
    if not ret:
        break

    target = read_target()

    # 🔎 Get class ID for target
    target_class_id = None
    for cid, name in model.names.items():
        if name.lower() == target:
            target_class_id = cid
            break

    if target_class_id is not None:
        # 🚀 Detect ONLY target class
        results = model(frame, classes=[target_class_id], verbose=False)

        for result in results:
            for box in result.boxes:

                if time.time() - last_trigger > COOLDOWN_SECONDS:
                    print("🎯 Detected:", target)
                    last_trigger = time.time()

                # Optional: Draw bounding box
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                cv2.putText(frame, target, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX,
                            0.8, (0, 255, 0), 2)

    cv2.imshow("Detection", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
