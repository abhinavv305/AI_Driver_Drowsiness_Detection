# 🚗 DriveSafe AI — Driver Drowsiness Detection System

A real-time AI-powered driver monitoring system that detects driver fatigue, drowsiness, eye closure, and yawning using computer vision techniques. The system provides live monitoring, alert generation, fatigue analytics, and critical event capture through an interactive web dashboard.

---

# ⭐ Features

- Real-time face landmark detection using dlib
- Eye Aspect Ratio (EAR) based eye fatigue detection
- Mouth Aspect Ratio (MAR) based yawn detection
- Multi-level driver state monitoring:
  - Awake
  - Fatigued
  - Critical (Drowsy)
- Real-time web dashboard using Flask
- Live camera streaming
- Blink rate and total blink analytics
- Total yawn count tracking
- Drowsiness score visualization
- Alert history timeline
- CSV logging system for fatigue events
- Automatic alarm triggering during critical state
- Automatic screenshot capture during critical drowsiness
- Latest critical screenshot preview in dashboard
- Responsive modern UI for monitoring

---

# 🧠 System Architecture

Camera Input  
↓  
Face & Landmark Detection  
↓  
EAR + MAR Calculation  
↓  
Fatigue Analysis Engine  
↓  
Alert System + Screenshot Capture  
↓  
Flask Backend API  
↓  
Live Web Dashboard  

---

# ⚙️ Tech Stack

- Python
- OpenCV
- dlib
- Flask
- NumPy
- SciPy
- HTML
- CSS
- JavaScript

---

# 📁 Project Structure

AI_Driver_Drowsiness_Detection/

│── backend/  
│   │── detector.py  
│   │── server.py  
│   │  
│   ├── templates/  
│   │   └── index.html  
│   │  
│   └── static/  
│       ├── css/  
│       │   └── style.css  
│       │  
│       └── js/  
│           └── main.js  
│
│── assets/  
│   └── alarm.wav  
│
│── logs/  
│   └── event_log.csv  
│
│── screenshots/  
│
│── models/  
│   └── shape_predictor_68_face_landmarks.dat  
│
│── requirements.txt  
│── .gitignore  
│── README.md  

---


## 🚀 How To Run

### 1️⃣ Clone Repository
git clone or download

### 2️⃣ Create Virtual Environment
python -m venv venv
source venv/bin/activate

### 3️⃣ Install Dependencies
pip install -r requirements.txt

### 4️⃣ Download Landmark Model

Download from:
http://dlib.net/files/shape_predictor_68_face_landmarks.dat.bz2

Extract and place inside:
models/


---

### 5️⃣ Run Server

python backend/server.py
Open browser:   http://127.0.0.1:5000


---

## 📄 Logging System

Fatigue events are saved in:
logs/event_log.csv

Format:
time,state,score


---

## 🎯 Future Improvements

- Head pose estimation
- Yawn detection
- WebSocket real-time streaming
- Mobile dashboard version
- Driver identity recognition

---

## 👨‍💻 Author

AI Driver Monitoring System — BTech CSE Project