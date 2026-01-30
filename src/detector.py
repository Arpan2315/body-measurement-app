from ultralytics import YOLO

class LivePoseDetector:
    def __init__(self, model_path="yolov8n-pose.pt"):
        self.model = YOLO(model_path)

    def detect(self, frame):
        results = self.model(frame, conf=0.5, verbose=False)
        if not results or results[0].keypoints is None:
            return None
        return results[0]
