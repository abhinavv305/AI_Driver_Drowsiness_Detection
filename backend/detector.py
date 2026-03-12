import cv2
import dlib
import time
import subprocess
import csv
from scipy.spatial import distance


class DrowsinessDetector:

    def __init__(self):

        self.detector = dlib.get_frontal_face_detector()
        self.predictor = dlib.shape_predictor(
            "models/shape_predictor_68_face_landmarks.dat"
        )

        self.EAR_FATIGUE = 0.27
        self.EAR_DROWSY = 0.23

        self.FATIGUE_FRAMES = 15
        self.DROWSY_FRAMES = 25

        self.counter = 0
        self.state = "Awake"

        self.blink_counter = 0
        self.total_blinks = 0
        self.start_time = time.time()

        self.alarm_process = None

        # alert tracking
        self.alert_history = []
        self.last_state = "Awake"

        self.latest_metrics = {
            "ear": 0,
            "blink_rate": 0,
            "blinks": 0,
            "score": 0,
            "state": "Initializing",
            "alerts": []
        }

    def calculate_EAR(self, eye):

        A = distance.euclidean(eye[1], eye[5])
        B = distance.euclidean(eye[2], eye[4])
        C = distance.euclidean(eye[0], eye[3])

        return (A + B) / (2.0 * C)

    def log_event(self, timestamp, state, score):

        with open("logs/event_log.csv", "a", newline="") as f:
            writer = csv.writer(f)
            writer.writerow([timestamp, state, int(score)])

    def process_frame(self, frame):

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = self.detector(gray)

        ear = 0

        for face in faces:

            landmarks = self.predictor(gray, face)
            points = [(landmarks.part(i).x, landmarks.part(i).y) for i in range(68)]

            left_eye = points[36:42]
            right_eye = points[42:48]

            ear = (
                self.calculate_EAR(left_eye)
                + self.calculate_EAR(right_eye)
            ) / 2

            # blink detection
            if ear < self.EAR_DROWSY:
                self.blink_counter += 1
            else:
                if self.blink_counter >= 3:
                    self.total_blinks += 1
                self.blink_counter = 0

            # fatigue logic
            if ear < self.EAR_DROWSY:
                self.counter += 1
                if self.counter >= self.DROWSY_FRAMES:
                    self.state = "Critical"

            elif ear < self.EAR_FATIGUE:
                self.counter += 1
                if self.counter >= self.FATIGUE_FRAMES:
                    self.state = "Fatigued"

            else:
                self.counter = 0
                self.state = "Awake"

        elapsed = time.time() - self.start_time
        blink_rate = self.total_blinks / (elapsed / 60 + 0.001)

        score = min(100, (self.counter / self.DROWSY_FRAMES) * 100)

        # ⭐ ALERT CHANGE → LOG
        if self.state != self.last_state:

            timestamp = time.strftime("%H:%M:%S")

            self.alert_history.append({
                "time": timestamp,
                "state": self.state
            })

            if len(self.alert_history) > 20:
                self.alert_history.pop(0)

            self.log_event(timestamp, self.state, score)

            self.last_state = self.state

        # alarm logic
        if self.state == "Critical":
            if self.alarm_process is None:
                self.alarm_process = subprocess.Popen(
                    ["bash", "-c", "while true; do afplay assets/alarm.wav; done"]
                )
        else:
            if self.alarm_process is not None:
                self.alarm_process.terminate()
                self.alarm_process = None

        self.latest_metrics = {
            "ear": ear,
            "blink_rate": blink_rate,
            "blinks": self.total_blinks,
            "score": score,
            "state": self.state,
            "alerts": self.alert_history
        }

        return frame