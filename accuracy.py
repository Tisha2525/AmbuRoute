import cv2
from ultralytics import YOLO

model = YOLO("yolov8n.pt")

# yahan apni gini hui gaadiyan likho: photo number: ginti
actual = {1: 5, 2: 8, 3: 12, 4: 3, 5: 7, 6: 10, 7: 4, 8: 15, 9: 6, 10: 9}

scores = []
for n, real in actual.items():
    frame = cv2.imread(f"test/{n}.jpg")
    if frame is None:
        print(n, "photo nahi mili")
        continue
    result = model(frame, imgsz=1280, conf=0.25, classes=[2, 3, 5, 7], verbose=False)
    found = len(result[0].boxes)
    score = max(0, 1 - abs(found - real) / real) * 100
    scores.append(score)
    print(f"Photo {n}: asli {real}, model {found}, {score:.0f}%")

if scores:
    print(f"Average counting accuracy: {sum(scores) / len(scores):.1f}%")