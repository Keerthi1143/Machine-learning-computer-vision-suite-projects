import cv2

# Load Haar cascade for face detection
alg = "haarcascade_frontalface_default.xml"
haar_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + alg)

# Start video capture from webcam
cam = cv2.VideoCapture(0)

while True:
    ret, img = cam.read()
    if not ret:
        break

    # Convert image to grayscale
    gray_img = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Detect faces
    faces = haar_cascade.detectMultiScale(gray_img, scaleFactor=1.3, minNeighbors=4)

    for (x, y, w, h) in faces:
        # Draw a circle around the face
        center = (x + w // 2, y + h // 2)
        radius = int((w + h) // 4)
        cv2.circle(img, center, radius, (0, 255, 0), 2)

    # Show the frame
    cv2.imshow("Face Detection", img)

    # Exit when ESC key is pressed (key 27)
    key = cv2.waitKey(10)
    if key == 27:
        break

# Release the camera and close all windows
cam.release()
cv2.destroyAllWindows()
