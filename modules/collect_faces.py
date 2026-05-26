import cv2
import os
import sys

if len(sys.argv) < 2:
    print("User name not provided")
    sys.exit()

user_name = sys.argv[1]

dataset_path = f"dataset/{user_name}"

if not os.path.exists(dataset_path):
    os.makedirs(dataset_path)

camera = cv2.VideoCapture(0)

face_detector = cv2.CascadeClassifier(
    cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
)

count = 0

while True:
    ret, frame = camera.read()

    if not ret:
        print("Camera not working")
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

    faces = face_detector.detectMultiScale(gray, 1.3, 5)

    for (x, y, w, h) in faces:
        count += 1

        face = gray[y:y+h, x:x+w]
        face = cv2.resize(face, (100, 100))

        file_name = f"{dataset_path}/{count}.jpg"
        cv2.imwrite(file_name, face)

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

        cv2.putText(
            frame,
            f"Capturing {user_name}: {count}/50",
            (10, 30),
            cv2.FONT_HERSHEY_SIMPLEX,
            1,
            (0, 255, 0),
            2
        )

    cv2.imshow("Register Face", frame)

    if count >= 50:
        break

    if cv2.waitKey(1) == ord("q"):
        break

camera.release()
cv2.destroyAllWindows()

print(f"Face dataset created for {user_name}")