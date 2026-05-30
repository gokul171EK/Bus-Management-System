import cv2

def detect_number_plate(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    
    # Reduce noise
    blur = cv2.bilateralFilter(gray, 11, 17, 17)
    
    # Edge detect
    edged = cv2.Canny(blur, 30, 200)
    
    # Find contours
    contours, _ = cv2.findContours(edged, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)
    
    contours = sorted(contours, key=cv2.contourArea, reverse=True)[:10]

    plate = None

    for cnt in contours:
        approx = cv2.approxPolyDP(cnt, 0.018 * cv2.arcLength(cnt, True), True)
        
        # Number plate usually rectangle (4 points)
        if len(approx) == 4:
            x, y, w, h = cv2.boundingRect(cnt)
            plate = frame[y:y+h, x:x+w]
            break

    return plate