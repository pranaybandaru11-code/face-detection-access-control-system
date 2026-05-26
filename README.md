# Face Detection and Access Control System

A cyber security based biometric authentication system developed using Python, Flask, OpenCV, and Machine Learning for secure access control and unauthorized user detection.

---

# Project Overview

The Face Detection and Access Control System is designed to authenticate users using real-time facial recognition instead of traditional passwords or ID cards.

The system captures facial data, trains a machine learning model, and verifies users through webcam-based face recognition. Authorized users are granted access, while unauthorized users trigger an alarm alert and are logged into the security monitoring system.

This project demonstrates the practical implementation of:

- Biometric Authentication
- Access Control
- Intrusion Detection
- Real-Time Face Recognition
- Security Monitoring

---

# Features

- Real-time Face Detection using OpenCV
- Face Registration System
- Machine Learning-based Face Recognition
- Access Granted / Access Denied Detection
- Unauthorized Access Alarm Alert
- Security Logs Monitoring
- Flask-based Web Dashboard
- User Registration and Model Training Interface
- Cyber Security Oriented Authentication Workflow

---

# Technologies Used

## Backend
- Python
- Flask

## Machine Learning
- scikit-learn
- K-Nearest Neighbors (KNN)

## Computer Vision
- OpenCV

## Frontend
- HTML
- CSS

## Additional Libraries
- NumPy
- Pandas
- Joblib
- Playsound

---

# System Workflow

```text
User Registration
        ↓
Dataset Collection
        ↓
Model Training
        ↓
Real-Time Face Recognition
        ↓
Access Granted / Denied
        ↓
Alarm Trigger + Security Logs
```

---

# Project Structure

```text
Face-Access-Control-System/
│
├── app.py
├── requirements.txt
├── README.md
│
├── dataset/
│
├── trained_model/
│
├── logs/
│   └── access_logs.csv
│
├── modules/
│   ├── collect_faces.py
│   ├── train_model.py
│   └── recognize_face.py
│
├── static/
│   ├── css/
│   │   └── style.css
│   │
│   └── alarms/
│       └── alarm.mp3
│
└── templates/
    ├── index.html
    ├── register.html
    ├── logs.html
    └── message.html
```

---

# Installation and Setup

## Step 1: Clone Repository

```bash
git clone https://github.com/pranaybandaru11-code/face-detection-access-control-system.git
```

---

## Step 2: Open Project Folder

```bash
cd face-detection-access-control-system
```

---

## Step 3: Create Virtual Environment

```bash
python -m venv venv
```

Activate virtual environment:

### Windows

```bash
venv\Scripts\activate
```

---

## Step 4: Install Dependencies

```bash
pip install -r requirements.txt
```

---

# Running the Project

Start Flask server:

```bash
python app.py
```

Open browser:

```text
http://127.0.0.1:5000
```

---

# Usage

## Register User
- Open Register User page
- Enter user name
- Webcam captures face images

## Train Model
- Click Train Model
- KNN model gets trained automatically

## Start Recognition
- Webcam detects face in real-time
- Authorized users receive access
- Unauthorized users trigger alarm

## View Logs
- Access history is stored in:

```text
logs/access_logs.csv
```

---

# Security Features

- Biometric User Authentication
- Unauthorized Access Detection
- Alarm-based Intrusion Alert
- Security Log Monitoring
- Real-Time Surveillance
- ML-Based Identity Verification

---

# Future Enhancements

- Intruder Screenshot Capture
- Email Alert System
- Admin Authentication
- SQLite/MySQL Database Integration
- Face Mask Detection
- Anti-Spoofing Detection
- Live Camera Feed on Dashboard
- Cloud Deployment

---

# Cyber Security Relevance

This project demonstrates how biometric authentication can improve system security by replacing traditional password-based access methods.

The system helps prevent unauthorized access through:
- Facial identity verification
- Intrusion detection
- Alarm notification
- Security event logging

---

# Learning Outcomes

- Flask Web Application Development
- OpenCV Face Detection
- Machine Learning Model Training
- Real-Time Computer Vision
- Cyber Security Access Control Concepts
- Security Monitoring and Logging

---

# Author

## Pranay Bandaru

Cyber Security & AI Enthusiast

GitHub:
https://github.com/pranaybandaru11-code
