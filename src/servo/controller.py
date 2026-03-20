from adafruit_servokit import ServoKit
import config


class ServoController:
    def __init__(self) -> None:
        self.kit = ServoKit(channels=16)

        self.pan_angle = config.PAN_CENTER
        self.tilt_angle = config.TILT_CENTER

        self.center()

    @staticmethod
    def _clamp(value: int, low: int, high: int) -> int:
        return max(low, min(high, value))

    def set_pan(self, angle: int) -> None:
        self.pan_angle = self._clamp(angle, config.PAN_MIN, config.PAN_MAX)
        self.kit.servo[config.PAN_CHANNEL].angle = self.pan_angle

    def set_tilt(self, angle: int) -> None:
        self.tilt_angle = self._clamp(angle, config.TILT_MIN, config.TILT_MAX)
        self.kit.servo[config.TILT_CHANNEL].angle = self.tilt_angle

    def move_pan(self, delta: int) -> None:
        self.set_pan(self.pan_angle + delta)

    def move_tilt(self, delta: int) -> None:
        self.set_tilt(self.tilt_angle + delta)

    def center(self) -> None:
        self.set_pan(config.PAN_CENTER)
        self.set_tilt(config.TILT_CENTER)

    def status(self) -> dict:
        return {
            "pan_angle": self.pan_angle,
            "tilt_angle": self.tilt_angle,
        }