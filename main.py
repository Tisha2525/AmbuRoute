import threading
import cv2
import numpy as np
from flask import Flask, request
from geopy.distance import geodesic
from ultralytics import YOLO

print("Program shuru hua...")

app = Flask(__name__)
ambulance = {"lat": 26.4550, "lon": 80.3319}


@app.route("/update_gps", methods=["POST"])
def update_gps():
    ambulance.update(request.json)
    return {"status": "ok"}


model = YOLO("yolov8n.pt")
vehicles = [2, 3, 5, 7]  # car, motorcycle, bus, truck

frame = cv2.imread("traffic.jpg")
if frame is None:
    raise SystemExit("traffic.jpg nahi mili, naam aur folder check karo")

h, w = frame.shape[:2]
lane = np.array([[int(w * 0.45), int(h * 0.55)], [int(w * 0.60), int(h * 0.55)],
                 [int(w * 0.70), h - 1], [int(w * 0.35), h - 1]])

results = model(frame, imgsz=1280, conf=0.25)
count = 0
blocked = 0

for box in results[0].boxes:
    if int(box.cls[0]) in vehicles:
        count += 1
        x1, y1, x2, y2 = map(int, box.xyxy[0])
        color = (255, 0, 0)
        if cv2.pointPolygonTest(lane, ((x1 + x2) // 2, y2), False) >= 0:
            blocked += 1
            color = (0, 0, 255)
        cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)

cv2.polylines(frame, [lane], True, (0, 255, 255), 2)
print("Total vehicles:", count)
print("Lane mein gaadiyan:", blocked)
print("Rasta:", "BLOCKED, doosra rasta lo" if blocked >= 3 else "CLEAR")

scale = 700 / h
frame = cv2.resize(frame, None, fx=scale, fy=scale)

signal = (26.4499, 80.3319)
threading.Thread(target=app.run, kwargs={"port": 5000}, daemon=True).start()
print("Photo window khul rahi hai. Band karne ke liye us par click karke q dabao.")

while True:
    distance = geodesic((ambulance["lat"], ambulance["lon"]), signal).meters
    light = (0, 255, 0) if distance < 200 else (0, 0, 255)
    cv2.circle(frame, (30, 30), 20, light, -1)
    cv2.imshow("AmbuRoute", frame)
    if cv2.waitKey(500) & 0xFF == ord("q"):
        break

cv2.destroyAllWindows()