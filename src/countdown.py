import cv2
import time

def show_countdown(frame, seconds=3):
    h, w, _ = frame.shape
    for i in range(seconds, 0, -1):
        temp = frame.copy()
        cv2.putText(
            temp,
            str(i),
            (w // 2 - 30, h // 2),
            cv2.FONT_HERSHEY_SIMPLEX,
            3,
            (0, 255, 255),
            6,
        )
        cv2.imshow("Auto Body Measurement", temp)
        cv2.waitKey(1000)
