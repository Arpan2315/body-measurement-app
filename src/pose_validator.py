import numpy as np

def is_standing_straight(kps, tolerance=25):
    """
    Checks if head, hip, ankle are vertically aligned
    """
    head_x = kps[0][0]
    hip_x = (kps[11][0] + kps[12][0]) / 2
    ankle_x = (kps[15][0] + kps[16][0]) / 2

    return abs(head_x - hip_x) < tolerance and abs(hip_x - ankle_x) < tolerance
