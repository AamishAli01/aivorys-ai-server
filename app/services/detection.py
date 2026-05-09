from ultralytics import YOLO

# ⚡ Nano model = faster
model = YOLO("yolov8n.pt")


def detect_objects(frame):

    results = model(
        frame,
        imgsz=320,      # ⚡ lower size = faster
        conf=0.4,
        verbose=False
    )

    objects = []
    boxes = []

    for r in results:

        for box in r.boxes:

            cls = int(box.cls[0])
            label = model.names[cls]

            x1, y1, x2, y2 = map(int, box.xyxy[0])

            objects.append(label)

            boxes.append({
                "label": label,
                "box": [x1, y1, x2, y2]
            })

    return list(set(objects)), boxes