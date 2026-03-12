# 🚗 DriveSafe AI — Driver Drowsiness Detection System

A real-time AI-powered driver monitoring system that detects eye closure, fatigue level, and drowsiness using computer vision and provides live alerts through a web dashboard.

---

## ⭐ Features

- Real-time face & eye landmark detection using dlib
- Eye Aspect Ratio (EAR) based fatigue detection
- Multi-level state detection:
  - Awake
  - Fatigued
  - Critical (Drowsy)
- Live monitoring dashboard (Flask Web UI)
- Real-time EAR trend graph visualization
- Blink rate & total blink analytics
- Alarm alert when driver becomes drowsy
- Alert history timeline panel
- Persistent CSV logging of fatigue events

---

## 🧠 System Architecture

Web Dashboard (Frontend)  
↓  
Flask Server (Backend API)  
↓  
Drowsiness Detection Engine  
↓  
Camera Input + Alert System  

---

## ⚙️ Tech Stack

- Python
- OpenCV
- dlib
- Flask
- Chart.js
- NumPy
- SciPy

---

## 📁 Project Structure
assets/
backend/
detector.py
server.py
templates/
static/
logs/
models/
requirements.txt
.gitignore
README.md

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