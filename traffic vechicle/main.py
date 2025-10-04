import cv2
import numpy as np
from time import sleep

# === CONFIGURATIONS ===
largura_min = 80   # Minimum rectangle width
altura_min = 80    # Minimum rectangle height
offset = 6         # Pixel error allowed
pos_linha = 550    # Line position for counting
delay = 60         # Delay (based on FPS)

detec = []
carros = 0

def pega_centro(x, y, w, h):
    """Calculates the center of a rectangle"""
    x1 = int(w / 2)
    y1 = int(h / 2)
    return x + x1, y + y1

# === VIDEO SETUP ===
video_path = r"C:\Users\KEERTHIKA\OneDrive\photos\OneDrive\Desktop\desktop\taraus_internship\traffic vechicle\video.mp4"
cap = cv2.VideoCapture(video_path)

# Check if the video is loaded
if not cap.isOpened():
    print("❌ Error: Couldn't open the video file.")
    exit()

# === BACKGROUND SUBTRACTOR ===
subtracao = cv2.bgsegm.createBackgroundSubtractorMOG()

while True:
    ret, frame1 = cap.read()
    
    if not ret:
        print("⚠️ End of video or failed to read frame.")
        break

    tempo = float(1/delay)
    sleep(tempo)

    grey = cv2.cvtColor(frame1, cv2.COLOR_BGR2GRAY)
    blur = cv2.GaussianBlur(grey, (3, 3), 5)
    img_sub = subtracao.apply(blur)
    dilat = cv2.dilate(img_sub, np.ones((5, 5)))
    kernel = cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (5, 5))
    dilatada = cv2.morphologyEx(dilat, cv2.MORPH_CLOSE, kernel)
    dilatada = cv2.morphologyEx(dilatada, cv2.MORPH_CLOSE, kernel)
    contorno, _ = cv2.findContours(dilatada, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

    # Draw counting line
    cv2.line(frame1, (25, pos_linha), (1200, pos_linha), (255, 127, 0), 3)

    for (i, c) in enumerate(contorno):
        (x, y, w, h) = cv2.boundingRect(c)
        validar_contorno = (w >= largura_min) and (h >= altura_min)
        if not validar_contorno:
            continue

        cv2.rectangle(frame1, (x, y), (x + w, y + h), (0, 255, 0), 2)
        centro = pega_centro(x, y, w, h)
        detec.append(centro)
        cv2.circle(frame1, centro, 4, (0, 0, 255), -1)

        for (cx, cy) in detec:
            if (cy < pos_linha + offset) and (cy > pos_linha - offset):
                carros += 1
                cv2.line(frame1, (25, pos_linha), (1200, pos_linha), (0, 127, 255), 3)
                detec.remove((cx, cy))
                print("🚗 Vehicle detected: " + str(carros))

    # Display count
    cv2.putText(frame1, "VEHICLE COUNT : " + str(carros), (450, 70),
                cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 0, 255), 5)

    # Show video and mask
    cv2.imshow("Video Original", frame1)
    cv2.imshow("Detection", dilatada)

    if cv2.waitKey(1) == 27:  # Press ESC to exit
        break

# Cleanup
cap.release()
cv2.destroyAllWindows()
