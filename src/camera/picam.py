from picamera2 import Picamera2
import config


class PiCameraService:
    def __init__(self) -> None:
        self._camera = Picamera2()
        self._started = False

    def start(self) -> None:
        if self._started:
            return

        cfg = self._camera.create_video_configuration(
            main={
                "size": (config.FRAME_WIDTH, config.FRAME_HEIGHT),
                "format": "RGB888",
            }
        )
        self._camera.configure(cfg)
        self._camera.start()
        self._started = True

    def stop(self) -> None:
        if not self._started:
            return

        self._camera.stop()
        self._started = False

    def get_frame(self):
        return self._camera.capture_array()