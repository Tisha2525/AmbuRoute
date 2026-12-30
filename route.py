import cv2
import numpy as np
from ultralytics import YOLO

model = YOLO("yolov8n.pt")
vehicles = [2, 3, 5, 7]

def check_road(path):
    frame = cv2.imread(path)
    if frame is None:
        raise SystemExit(path + " nahi mili")

    h, w = frame.shape[:2]
    lane = np.array([[int(w*0.45), int(h*0.55)], [int(w*0.60), int(h*0.55)],
                     [int(w*0.70), h-1], [int(w*0.35), h-1]])
    cv2.polylines(frame, [lane], True, (0, 255, 255), 4)
    blocked = 0

    for box in model(frame, imgsz=1280)[0].boxes:
        if int(box.cls[0]) in vehicles:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            if cv2.pointPolygonTest(lane, ((x1 + x2) // 2, y2), False) >= 0:
                blocked += 1
                cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 0, 255), 4)

    cv2.imshow(path, cv2.resize(frame, None, fx=600/h, fy=600/h))
    return blocked

distance_km = {"road1.jpg": 1.5, "road2.jpg": 3.0}   # test ke liye maani hui doori
times = {}

for name, km in distance_km.items():
    blocked = check_road(name)
    times[name] = km * 2 + blocked * 1               # minute mein
    print(f"{name}: {km} km, {blocked} rukawat, {times[name]:.1f} min")

best = min(times, key=times.get)
print("Ambulance ke liye behtar rasta:", best)

cv2.waitKey(0)
cv2.destroyAllWindows()