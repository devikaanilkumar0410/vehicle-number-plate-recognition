import streamlit as st
import cv2
import numpy as np
import pytesseract
import re
from ultralytics import YOLO
import mysql.connector


st.set_page_config(page_title="Number plate detection", layout="centered")
st.title("🚗 Automatic Number Plate Detection")
if st.button("Clear All"):
    st.rerun()
uploaded_file = st.file_uploader("Upload Image", type=["jpg","png","jpeg"])


if uploaded_file:

    
    file_bytes = np.asarray(bytearray(uploaded_file.read()), dtype=np.uint8)
    img = cv2.imdecode(file_bytes, cv2.IMREAD_COLOR)

    st.image(img, channels="BGR")

    
    model = YOLO("best.pt")
    results = model(img)
    

    plate = None

    
    for r in results:
        for box in r.boxes.xyxy:
            x1, y1, x2, y2 = map(int, box)

            plate = img[y1:y2, x1:x2]
            st.image(plate, caption="Detected Plate", channels="BGR")

    if plate is not None:

        
        pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

        text = pytesseract.image_to_string(plate)

        
        text = re.sub(r'[^A-Z0-9]', '', text.upper())

        st.write("Detected Text:", text)

        
        pattern = r'\b([A-Z]{2}[0-9]{1,2}[A-Z]{1,2}[0-9]{4,5}|[0-9]{2}BH[0-9]{4}[A-Z])\b'
        matches = re.findall(pattern, text)

        if matches:

            vehicle_number = matches[0]
            st.success(f"Vehicle Number: {vehicle_number}")

            
            conn = mysql.connector.connect(
                host="localhost",
                user="root",
                password="root",
                database="vehicle_number"
            )

            cursor = conn.cursor()

            query = """
            SELECT * FROM vehicle_owner
            WHERE registration_number = %s
            """

            cursor.execute(query, (vehicle_number,))
            result = cursor.fetchone()

            if result:
                st.success("✅ Vehicle Found")
                st.write("Vehicle Number :", result[1])
                st.write("Owner Name :", result[2])
                st.write("House Name :", result[3])
                st.write("Place :", result[4])
                st.write("Phone Number :", result[5])
            else:
                st.warning("Vehicle not found")

            conn.close()

        else:
            st.warning("Number plate not detected")  