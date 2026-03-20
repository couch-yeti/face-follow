from flask import Flask
from src.camera.picam import PiCameraService
from src.servo.controller import ServoController
from src.vision.detector import FaceDetector
from src.web.state import AppState
from src.web.routes import register_routes


def create_app() -> Flask:
    app = Flask(__name__)

    camera = PiCameraService()
    camera.start()

    servo = ServoController()
    detector = FaceDetector()

    state = AppState(
        camera=camera,
        servo=servo,
        detector=detector,
    )

    register_routes(app=app, state=state)
    return app


app = create_app()

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, threaded=True)