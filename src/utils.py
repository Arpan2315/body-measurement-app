import cv2

# YOLOv8 skeleton connections
SKELETON = [
    (5, 6),   # shoulders
    (5, 11), (6, 12),  # torso
    (11, 12),
    (11, 15), (12, 16),  # legs
    (5, 7), (7, 9),  # left arm
    (6, 8), (8, 10)  # right arm
]

def draw_skeleton(frame, keypoints):
    for x, y in keypoints:
        cv2.circle(frame, (int(x), int(y)), 4, (0, 0, 255), -1)

    for i, j in SKELETON:
        x1, y1 = keypoints[i]
        x2, y2 = keypoints[j]
        cv2.line(
            frame,
            (int(x1), int(y1)),
            (int(x2), int(y2)),
            (255, 0, 0),
            2
        )
