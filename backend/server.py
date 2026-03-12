from flask import Flask, Response, render_template, jsonify
import cv2

from detector import DrowsinessDetector

app = Flask(__name__)

camera = cv2.VideoCapture(0)
detector = DrowsinessDetector()

def generate_frames():

    while True:

        success, frame = camera.read()

        if not success:
            break

        frame = detector.process_frame(frame)

        ret, buffer = cv2.imencode('.jpg', frame)
        frame = buffer.tobytes()

        yield (b'--frame\r\n'
               b'Content-Type: image/jpeg\r\n\r\n' + frame + b'\r\n')


@app.route('/video')
def video():
    return Response(generate_frames(),
                    mimetype='multipart/x-mixed-replace; boundary=frame')


@app.route('/metrics')
def metrics():
    return jsonify(detector.latest_metrics)


@app.route('/')
def index():
    return render_template("index.html")


if __name__ == "__main__":
    app.run(debug=True)