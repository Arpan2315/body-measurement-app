import cv2
import time
from src.detector import LivePoseDetector
from src.smoother import SkeletonSmoother
from src.utils import draw_skeleton
from src.pose_validator import is_standing_straight
from src.measurement import calculate_measurements

detector = LivePoseDetector()
smoother = SkeletonSmoother(alpha=0.6)

cap = cv2.VideoCapture(0)

stable_frames = 0
REQUIRED_FRAMES = 60  # ~2 seconds

print("Stand straight in front of camera...")

while True:
    ret, frame = cap.read()
    if not ret:
        break

    result = detector.detect(frame)

    if result:
        raw_kps = result.keypoints.xy.cpu().numpy()[0]
        kps = smoother.smooth(raw_kps)

        draw_skeleton(frame, kps)

        if is_standing_straight(kps):
            stable_frames += 1
            cv2.putText(frame, "POSE OK", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 255, 0), 2)
        else:
            stable_frames = 0
            cv2.putText(frame, "STAND STRAIGHT", (20, 40),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.9, (0, 0, 255), 2)

        if stable_frames >= REQUIRED_FRAMES:
            print("\n📏 BODY MEASUREMENTS (pixels)")
            measurements = calculate_measurements(kps)

            for k, v in measurements.items():
                print(f"{k}: {v}")

            break

    cv2.imshow("Body Measurement App", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
print("\nCamera closed.")
