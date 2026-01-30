import numpy as np

def euclidean(p1, p2):
    return np.linalg.norm(p1 - p2)

def calculate_measurements(kps):
    height = euclidean(kps[0], (kps[15] + kps[16]) / 2)

    shoulder_width = euclidean(kps[5], kps[6])
    left_arm = euclidean(kps[5], kps[7]) + euclidean(kps[7], kps[9])
    right_arm = euclidean(kps[6], kps[8]) + euclidean(kps[8], kps[10])
    face_length = euclidean(kps[0], kps[1])

    return {
        "height_px": round(height, 2),
        "shoulder_width_px": round(shoulder_width, 2),
        "left_arm_px": round(left_arm, 2),
        "right_arm_px": round(right_arm, 2),
        "face_length_px": round(face_length, 2),
    }
