import time
import config


def _step_for_error(error: int) -> int:
    abs_error = abs(error)

    if abs_error > 100:
        return config.TRACKING_STEP_LARGE
    if abs_error > 60:
        return config.TRACKING_STEP_MEDIUM
    return config.TRACKING_STEP_SMALL


def maybe_track_face(*, face, frame, servo, state) -> None:
    now = time.monotonic()
    if now - state.last_tracking_move_ts < config.TRACKING_MOVE_COOLDOWN_SEC:
        return

    x, y, w_box, h_box = face

    frame_h, frame_w = frame.shape[:2]
    frame_cx = frame_w // 2
    frame_cy = frame_h // 2

    face_cx = x + w_box // 2
    face_cy = y + h_box // 2

    error_x = face_cx - frame_cx
    error_y = face_cy - frame_cy

    moved = False

    # Pan:
    # If face is left of center, camera should move left.
    # If this feels backward on your hardware, swap the signs below.
    if error_x < -config.DEADZONE_X:
        servo.move_pan(+_step_for_error(error_x))
        moved = True
    elif error_x > config.DEADZONE_X:
        servo.move_pan(-_step_for_error(error_x))
        moved = True

    # Tilt:
    # If face is above center, camera should tilt up.
    # If this feels backward, swap the signs below.
    if error_y < -config.DEADZONE_Y:
        servo.move_tilt(+_step_for_error(error_y))
        moved = True
    elif error_y > config.DEADZONE_Y:
        servo.move_tilt(-_step_for_error(error_y))
        moved = True

    if moved:
        state.last_tracking_move_ts = now