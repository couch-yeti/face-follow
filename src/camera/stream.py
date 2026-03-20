import cv2
import traceback
import config
from src.vision.drawing import draw_overlays
from src.vision.tracker import maybe_track_face


def generate_mjpeg_stream(state):
    while True:
        try:
            frame = state.camera.get_frame()
            if frame is None:
                continue

            state.frame_count += 1

            # Run detection every few frames to reduce CPU load
            if state.frame_count % 3 == 0:
                faces = state.detector.detect_faces(frame)
                primary_face = state.detector.get_primary_face(faces)
                state.last_faces = faces
                state.last_primary_face = primary_face
            else:
                faces = state.last_faces
                primary_face = state.last_primary_face

            if state.tracking_enabled and primary_face is not None:
                maybe_track_face(
                    face=primary_face,
                    frame=frame,
                    servo=state.servo,
                    state=state,
                )

            annotated = draw_overlays(
                frame=frame,
                faces=faces,
                primary_face=primary_face,
                servo=state.servo,
                tracking_enabled=state.tracking_enabled,
            )

            ok, buffer = cv2.imencode(
                ".jpg",
                annotated,
                [int(cv2.IMWRITE_JPEG_QUALITY), config.JPEG_QUALITY],
            )
            if not ok:
                continue

            jpg = buffer.tobytes()

            yield (
                b"--frame\r\n"
                b"Content-Type: image/jpeg\r\n\r\n" + jpg + b"\r\n"
            )

        except Exception as exc:
            print("Stream loop error:", exc)
            traceback.print_exc()