import os
import cv2
import numpy as np
from sklearn.neighbors import KNeighborsClassifier
import joblib

dataset_path = "dataset"

faces = []
labels = []

label_map = {}
current_id = 0

# Read dataset folders
for person_name in os.listdir(dataset_path):

    person_folder = os.path.join(dataset_path, person_name)

    if os.path.isdir(person_folder):

        label_map[current_id] = person_name

        for image_name in os.listdir(person_folder):

            image_path = os.path.join(person_folder, image_name)

            image = cv2.imread(image_path, cv2.IMREAD_GRAYSCALE)

            image = cv2.resize(image, (100, 100))

            faces.append(image.flatten())

            labels.append(current_id)

        current_id += 1

# Convert to numpy arrays
faces = np.array(faces)
labels = np.array(labels)

# Train KNN model
model = KNeighborsClassifier(n_neighbors=3)

model.fit(faces, labels)

# Create trained_model folder
if not os.path.exists("trained_model"):
    os.makedirs("trained_model")

# Save model
joblib.dump(model, "trained_model/face_model.pkl")

# Save labels
joblib.dump(label_map, "trained_model/label_map.pkl")

print("Model Trained Successfully")