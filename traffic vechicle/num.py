import cv2
import time
import pytesseract

# OPTIONAL: Path to tesseract executable
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

# Load Haar cascades
car_cascade = cv2.CascadeClassifier('cars.xml')
plate_cascade = cv2.CascadeClassifier('haarcascade_russian_plate_number.xml')

if car_cascade.empty() or plate_cascade.empty():
    print("❌ Error loading cascade files")
    exit()

# Video input
cap = cv2.VideoCapture('video.mp4')
if not cap.isOpened():
    print("❌ Error opening video file")
    exit()

# Tracking data
start_times = {}
positions = {}
PIXELS_PER_METER = 20  # Adjust based on real-world scale

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(gray, 1.1, 2)

    for (x, y, w, h) in cars:
        center_y = y + h // 2
        car_id = center_y

        # Speed Calculation
        if car_id not in start_times:
            start_times[car_id] = time.time()
            positions[car_id] = x
        else:
            time_diff = time.time() - start_times[car_id]
            if time_diff > 0.1:
                pixel_distance = abs(x - positions[car_id])
                distance_meters = pixel_distance / PIXELS_PER_METER
                speed_mps = distance_meters / time_diff
                speed_kmph = speed_mps * 3.6

                cv2.putText(frame, f"Speed: {round(speed_kmph)} km/h", (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Draw car rectangle
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Detect number plate inside car region
        roi_gray = gray[y:y+h, x:x+w]
        roi_color = frame[y:y+h, x:x+w]
        plates = plate_cascade.detectMultiScale(roi_gray, 1.1, 4)

        for (px, py, pw, ph) in plates:
            cv2.rectangle(roi_color, (px, py), (px + pw, py + ph), (255, 0, 0), 2)
            plate_img = roi_color[py:py+ph, px:px+pw]

            # OCR
            plate_text = pytesseract.image_to_string(plate_img, config='--psm 8')
            cv2.putText(frame, plate_text.strip(), (x, y + h + 20),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 0), 2)

    cv2.imshow("Vehicle Detection with Speed & Plate", frame)

    if cv2.waitKey(30) == 27:  # ESC key
        break

cap.release()
cv2.destroyAllWindows()
