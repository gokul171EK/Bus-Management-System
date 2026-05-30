import streamlit as st
import cv2
import easyocr
from datetime import datetime
from utils import detect_number_plate

st.title("Smart Bus Entry System 🚍")

reader = easyocr.Reader(['en'])

video = st.file_uploader("Upload Bus Video")

if video:
    file_bytes = video.read()
    
    with open("temp.mp4", "wb") as f:
        f.write(file_bytes)

    cap = cv2.VideoCapture("temp.mp4")

    frame_placeholder = st.empty()
    log_placeholder = st.empty()

    logs = []

    while cap.isOpened():
        ret, frame = cap.read()
        if not ret:
            break

        # Resize
        frame = cv2.resize(frame, (640, 360))

        # 🔥 Detect number plate
        plate = detect_number_plate(frame)

        if plate is not None:
            results = reader.readtext(plate)

            for (bbox, text, prob) in results:
                if prob > 0.6:
                    time_now = datetime.now().strftime("%H:%M:%S")
                    logs.append(f"{text} | ENTRY | {time_now}")

            frame_placeholder.image(plate, channels="BGR")

        else:
            frame_placeholder.image(frame, channels="BGR")

        # Show last 5 logs
        if logs:
            log_placeholder.write(logs[-5:])

    cap.release()