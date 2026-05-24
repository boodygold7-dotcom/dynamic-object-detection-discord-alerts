# Dynamic Object Detection with Discord Alerts

A computer vision project that uses YOLO to detect selected objects from a live camera feed.  
The system can dynamically change the target object, such as switching detection from `person` to `mobile phone`, and sends Discord alerts when the selected object is detected.

## Features

- Real-time object detection using YOLO
- Dynamic target switching through a config file or API command
- Camera-based detection
- Discord alert notification when the target object is detected
- API-based communication for detection commands
- Useful for monitoring and automation scenarios

## Technologies Used

- Python
- YOLO / Ultralytics
- OpenCV
- Discord Webhook / API
- Requests
- JSON configuration

## Project Structure

```text
computer-vision/
│
├── detect.py
├── webhook_server.py
├── config.json
├── yolov8n.pt
├── requirements.txt
├── .gitignore
└── README.md