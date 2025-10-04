import cv2
import time

# Load Haar cascade for car detection
car_cascade = cv2.CascadeClassifier('cars.xml')
if car_cascade.empty():
    print("Error loading cascade file")
    exit()

# Open the video
cap = cv2.VideoCapture('video.mp4')
if not cap.isOpened():
    print("Error opening video file")
    exit()

# Tracking dictionaries
start_times = {}
positions = {}

# Adjust this based on known real-world reference (e.g. lane width in meters)
PIXELS_PER_METER = 20  # Adjust this based on your video

while True:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    cars = car_cascade.detectMultiScale(gray, 1.1, 2)

    for (x, y, w, h) in cars:
        center_x = x + w // 2
        center_y = y + h // 2
        car_id = center_y  # Simplified unique ID

        # First appearance
        if car_id not in start_times:
            start_times[car_id] = time.time()
            positions[car_id] = x
        else:
            time_diff = time.time() - start_times[car_id]
            if time_diff > 0.1:  # Avoid divide by zero
                pixel_distance = abs(x - positions[car_id])
                distance_meters = pixel_distance / PIXELS_PER_METER
                speed_mps = distance_meters / time_diff
                speed_kmph = speed_mps * 3.6

                cv2.putText(frame, f"Speed: {round(speed_kmph)} km/h", (x, y - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, (0, 0, 255), 2)

        # Draw rectangle around car
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

    cv2.imshow("Vehicle Speed Detection", frame)

    if cv2.waitKey(30) == 27:  # Press Esc to quit
        break

cap.release()
cv2.destroyAllWindows()
