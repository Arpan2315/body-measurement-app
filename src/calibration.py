import cv2

def detect_reference_height(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(gray, (5, 5), 0)
    edged = cv2.Canny(blur, 50, 150)

    contours, _ = cv2.findContours(
        edged, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE
    )

    for cnt in contours:
        x, y, w, h = cv2.boundingRect(cnt)

        # A4 paper approx ratio 1:1.414
        ratio = h / float(w) if w > 0 else 0

        if 1.3 < ratio < 1.5 and h > 100:
            return h  # pixel height of reference

    return None
