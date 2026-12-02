from ultralytics import YOLO
import cv2

model = YOLO("yolov8n.pt")
video_path = "/home/parthwadia/Downloads/5921059-uhd_3840_2160_30fps.mp4"

fps = cv2.VideoCapture(video_path).get(cv2.CAP_PROP_FPS)

results = model(video_path, stream=True)

frame_index = 0
for result in results:
    timestamp = frame_index / fps
    for box in result.boxes:
        class_index = int(box.cls[0])
        confidence = float(box.conf[0])
        class_name = model.names[class_index]
        print(f"{timestamp:.2f} {class_name} {confidence:.2f}")
    frame_index += 1