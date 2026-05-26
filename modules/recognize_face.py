import cv2
import joblib
import csv
import os
from datetime import datetime
from playsound import playsound

# Load trained model
model = joblib.load("trained_model/face_model.pkl")
label_map = joblib.load("trained_model/label_map.pkl")

# Create logs folder
if not os.path.exists("logs"):
    os.makedirs("logs")

# Create log file
log_file = "logs/access_logs.csv"

if not os.path.exists(log_file):
    with open(log_file, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["Name", "Status", "Date", "Time"])

# Load face detector
face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

# Start camera
camera = cv2.VideoCapture(0)

while True:
    ret, frame = camera.read()

    if not ret:
        print("Camera Error")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:

        face = gray[y:y+h, x:x+w]

        face = cv2.resize(face, (100, 100))

        face = face.flatten().reshape(1, -1)

        prediction = model.predict(face)[0]

        distance = model.kneighbors(face)[0][0][0]

        # AUTHORIZED USER
        if distance < 3500:

            name = label_map[prediction]

            status = "ACCESS GRANTED"

            color = (0, 255, 0)

        # UNAUTHORIZED USER
        else:

            name = "Unknown"

            status = "ACCESS DENIED"

            color = (0, 0, 255)

            # Play alarm
            playsound("static/alarms/alarm.mp3")

        # Draw rectangle
        cv2.rectangle(frame, (x, y), (x+w, y+h), color, 2)

        # Display text
        cv2.putText(
            frame,
            f"{name} - {status}",
            (x, y-10),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            color,
            2
        )

        # Save Logs
        now = datetime.now()

        date = now.strftime("%d-%m-%Y")

        time = now.strftime("%I:%M:%S %p")

        with open(log_file, "a", newline="") as file:
            writer = csv.writer(file)
            writer.writerow([name, status, date, time])

    cv2.imshow("Face Detection Access Control System", frame)

    # Press q to exit
    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

print("System Closed")