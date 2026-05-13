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

        # EAR thresholds
        self.EAR_FATIGUE = 0.27
        self.EAR_DROWSY = 0.23

        # MAR threshold
        self.MAR_THRESHOLD = 0.6

        # frame thresholds
        self.FATIGUE_FRAMES = 15
        self.DROWSY_FRAMES = 25

        self.counter = 0
        self.state = "Awake"

        # blink tracking
        self.blink_counter = 0
        self.total_blinks = 0

        # yawn tracking
        self.yawn_counter = 0
        self.total_yawns = 0

        self.start_time = time.time()

        # alarm process
        self.alarm_process = None

        # alert tracking
        self.alert_history = []
        self.last_state = "Awake"

        # screenshot cooldown
        self.last_capture_time = 0

        # metrics for frontend
        self.latest_metrics = {
            "ear": 0,
            "blink_rate": 0,
            "blinks": 0,
            "yawns": 0,
            "score": 0,
            "state": "Initializing",
            "alerts": []
        }

    # EAR CALCULATION

    def calculate_EAR(self, eye):

        A = distance.euclidean(eye[1], eye[5])
        B = distance.euclidean(eye[2], eye[4])
        C = distance.euclidean(eye[0], eye[3])

        return (A + B) / (2.0 * C)

    # MAR CALCULATION

    def calculate_MAR(self, mouth):

        A = distance.euclidean(mouth[13], mouth[19])
        B = distance.euclidean(mouth[14], mouth[18])
        C = distance.euclidean(mouth[15], mouth[17])
        D = distance.euclidean(mouth[12], mouth[16])

        return (A + B + C) / (2.0 * D)

    # EVENT LOGGING

    def log_event(self, timestamp, state, score):

        with open("logs/event_log.csv", "a", newline="") as f:

            writer = csv.writer(f)

            writer.writerow([
                timestamp,
                state,
                int(score)
            ])

    # MAIN PROCESSING FUNCTION
    def process_frame(self, frame):

        gray = cv2.cvtColor(
            frame,
            cv2.COLOR_BGR2GRAY
        )

        faces = self.detector(gray)

        ear = 0
        mar = 0

        for face in faces:

            landmarks = self.predictor(
                gray,
                face
            )

            points = [
                (landmarks.part(i).x,
                 landmarks.part(i).y)
                for i in range(68)
            ]

            # eyes
            left_eye = points[36:42]
            right_eye = points[42:48]

            # mouth
            mouth = points[48:68]

            # EAR
            ear = (
                self.calculate_EAR(left_eye)
                + self.calculate_EAR(right_eye)
            ) / 2

            # MAR
            mar = self.calculate_MAR(mouth)

            # BLINK DETECTION
    
            if ear < self.EAR_DROWSY:

                self.blink_counter += 1

            else:

                if self.blink_counter >= 3:

                    self.total_blinks += 1

                self.blink_counter = 0

            # YAWN DETECTION
    
            if mar > self.MAR_THRESHOLD:

                self.yawn_counter += 1

            else:

                if self.yawn_counter >= 10:

                    self.total_yawns += 1

                self.yawn_counter = 0

    
            # FATIGUE LOGIC
    
            if ear < self.EAR_DROWSY:

                self.counter += 1

                if self.counter >= self.DROWSY_FRAMES:

                    self.state = "Critical"

            elif (
                ear < self.EAR_FATIGUE
                or mar > self.MAR_THRESHOLD
            ):

                self.counter += 1

                if self.counter >= self.FATIGUE_FRAMES:

                    self.state = "Fatigued"

            else:

                self.counter = 0
                self.state = "Awake"


        # BLINK RATE

        elapsed = time.time() - self.start_time

        blink_rate = (
            self.total_blinks
            / (elapsed / 60 + 0.001)
        )


        # FATIGUE SCORE

        score = min(
            100,
            (self.counter / self.DROWSY_FRAMES) * 100
        )


        # ALERT LOGGING

        if self.state != self.last_state:

            timestamp = time.strftime("%H:%M:%S")

            self.alert_history.append({
                "time": timestamp,
                "state": self.state
            })

            if len(self.alert_history) > 20:

                self.alert_history.pop(0)

            self.log_event(
                timestamp,
                self.state,
                score
            )

            self.last_state = self.state


        # CRITICAL SCREENSHOT + ALARM

        if self.state == "Critical":

            current_time = time.time()

            # save screenshot every 5 sec
            if current_time - self.last_capture_time > 5:

                filename = time.strftime(
                    "screenshots/critical_%H_%M_%S.jpg"
                )

                cv2.imwrite(
                    filename,
                    frame
                )

                self.last_capture_time = current_time

            # start alarm
            if self.alarm_process is None:

                self.alarm_process = subprocess.Popen(
                    [
                        "bash",
                        "-c",
                        "while true; do afplay assets/alarm.wav; done"
                    ]
                )

        else:

            # stop alarm
            if self.alarm_process is not None:

                self.alarm_process.terminate()

                self.alarm_process = None


        # SEND METRICS TO FRONTEND

        self.latest_metrics = {

            "ear": ear,

            "blink_rate": blink_rate,

            "blinks": self.total_blinks,

            "yawns": self.total_yawns,

            "score": score,

            "state": self.state,

            "alerts": self.alert_history
        }

        return frame