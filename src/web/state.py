import config
import time


class AppState:
    def __init__(self, *, camera, servo, detector) -> None:
        self.camera = camera
        self.servo = servo
        self.detector = detector
        self.tracking_enabled = config.TRACKING_ENABLED_DEFAULT

        self.frame_count = 0
        self.last_faces = []
        self.last_primary_face = None

        self.last_tracking_move_ts = 0.0