import numpy as np

class SkeletonSmoother:
    def __init__(self, alpha=0.6):
        self.alpha = alpha
        self.prev_keypoints = None

    def smooth(self, keypoints):
        keypoints = np.array(keypoints)

        if self.prev_keypoints is None:
            self.prev_keypoints = keypoints
            return keypoints

        smoothed = (
            self.alpha * keypoints +
            (1 - self.alpha) * self.prev_keypoints
        )

        self.prev_keypoints = smoothed
        return smoothed
