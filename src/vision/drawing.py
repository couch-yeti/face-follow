import cv2
import config


def draw_overlays(
    *,
    frame,
    faces,
    primary_face,
    servo,
    tracking_enabled: bool,
):
    annotated = frame.copy()

    h, w = annotated.shape[:2]
    cx = w // 2
    cy = h // 2

    if config.SHOW_CENTER_CROSSHAIR:
        cv2.line(annotated, (cx - 15, cy), (cx + 15, cy), (0, 255, 255), 1)
        cv2.line(annotated, (cx, cy - 15), (cx, cy + 15), (0, 255, 255), 1)

    if config.SHOW_DEADZONE:
        cv2.rectangle(
            annotated,
            (cx - config.DEADZONE_X, cy - config.DEADZONE_Y),
            (cx + config.DEADZONE_X, cy + config.DEADZONE_Y),
            (255, 255, 0),
            1,
        )

    for (x, y, w_box, h_box) in faces:
        color = (0, 255, 0)
        thickness = 2

        if primary_face is not None and (x, y, w_box, h_box) == primary_face:
            color = (255, 0, 0)
            thickness = 3

        cv2.rectangle(
            annotated,
            (x, y),
            (x + w_box, y + h_box),
            color,
            thickness,
        )

    if primary_face is not None:
        x, y, w_box, h_box = primary_face
        fx = x + w_box // 2
        fy = y + h_box // 2

        cv2.circle(annotated, (fx, fy), 5, (255, 0, 255), -1)
        cv2.line(annotated, (cx, cy), (fx, fy), (255, 0, 255), 1)

    if config.SHOW_STATUS_TEXT:
        status = "TRACKING ON" if tracking_enabled else "TRACKING OFF"
        servo_status = servo.status()

        cv2.putText(
            annotated,
            status,
            (10, 25),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 0) if tracking_enabled else (0, 0, 255),
            2,
            cv2.LINE_AA,
        )

        cv2.putText(
            annotated,
            f"Pan: {servo_status['pan_angle']}  Tilt: {servo_status['tilt_angle']}",
            (10, 50),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.6,
            (255, 255, 255),
            2,
            cv2.LINE_AA,
        )

    return annotated