import cv2
import os

# Path to the Haar Cascade file
haar_file = 'haarcascade_frontalface_default.xml'

# Dataset and user subfolder
datasets = 'datasets'
sub_data = 'nageswari'
path = os.path.join(datasets, sub_data)

# Create directory if it doesn't exist
if not os.path.isdir(path):
    os.makedirs(path)

# Size of the output face images
(width, height) = (130, 100)

# Load the Haar cascade for face detection
face_cascade = cv2.CascadeClassifier(haar_file)

# Initialize webcam
webcam = cv2.VideoCapture(0)

# Count of captured images
count = 1

while count <= 50:
    # Read frame from webcam
    ret, frame = webcam.read()
    if not ret:
        continue

    # Convert to grayscale for detection
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    # Detect faces in the image
    faces = face_cascade.detectMultiScale(gray, 1.3, 4)

    for (x, y, w, h) in faces:
        # Draw rectangle around face
        cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # Crop and resize face
        face = gray[y:y + h, x:x + w]
        face_resized = cv2.resize(face, (width, height))

        # Save the face image
        cv2.imwrite(f'{path}/{count}.png', face_resized)
        count += 1

    # Show the image
    cv2.imshow('Face Capture', frame)

    # Exit if 'Esc' key is pressed or 50 images are collected
    if cv2.waitKey(10) == 27 or count > 50:
        break

# Cleanup
webcam.release()
cv2.destroyAllWindows()
