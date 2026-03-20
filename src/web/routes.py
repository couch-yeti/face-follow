from flask import Response, redirect, render_template, url_for
import config
from src.camera.stream import generate_mjpeg_stream


def register_routes(*, app, state) -> None:
    @app.route("/")
    def index():
        return render_template(
            "index.html",
            tracking_enabled=state.tracking_enabled,
            pan_angle=state.servo.pan_angle,
            tilt_angle=state.servo.tilt_angle,
        )

    @app.route("/stream.mjpg")
    def stream():
        return Response(
            generate_mjpeg_stream(state),
            mimetype="multipart/x-mixed-replace; boundary=frame",
        )

    @app.route("/move/<direction>")
    def move(direction: str):
        if direction == "left":
            state.servo.move_pan(-config.MANUAL_STEP)
        elif direction == "right":
            state.servo.move_pan(+config.MANUAL_STEP)
        elif direction == "up":
            state.servo.move_tilt(+config.MANUAL_STEP)
        elif direction == "down":
            state.servo.move_tilt(-config.MANUAL_STEP)
        elif direction == "center":
            state.servo.center()

        return redirect(url_for("index"))

    @app.route("/tracking/on")
    def tracking_on():
        state.tracking_enabled = True
        return redirect(url_for("index"))

    @app.route("/tracking/off")
    def tracking_off():
        state.tracking_enabled = False
        return redirect(url_for("index"))