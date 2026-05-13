from flask import (
    Flask,
    Response,
    render_template,
    jsonify,
    send_from_directory
)

import cv2
import os

from detector import DrowsinessDetector

app = Flask(__name__)

camera = cv2.VideoCapture(0)

detector = DrowsinessDetector()


# VIDEO STREAM
def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break

        frame = detector.process_frame(frame)

        ret, buffer = cv2.imencode('.jpg', frame)

        frame = buffer.tobytes()

        yield (
            b'--frame\r\n'
            b'Content-Type: image/jpeg\r\n\r\n'
            + frame +
            b'\r\n'
        )


# VIDEO ROUTE
@app.route('/video')
def video():

    return Response(
        generate_frames(),
        mimetype='multipart/x-mixed-replace; boundary=frame'
    )


# METRICS API
@app.route('/metrics')
def metrics():

    return jsonify(detector.latest_metrics)


# LATEST SCREENSHOT API
@app.route('/latest_screenshot')
def latest_screenshot():

    folder = "screenshots"

    files = [

        os.path.join(folder, f)

        for f in os.listdir(folder)

        if f.endswith(".jpg")
    ]

    if not files:

        return jsonify({
            "image": None
        })

    latest_file = max(
        files,
        key=os.path.getctime
    )

    return jsonify({
        "image": "/" + latest_file
    })


# SERVE SCREENSHOTS
@app.route('/screenshots/<filename>')
def screenshots(filename):

    return send_from_directory(
        '../screenshots',
        filename
    )


# HOME PAGE
@app.route('/')
def index():

    return render_template("index.html")


# RUN SERVER
if __name__ == "__main__":

    app.run(debug=True)