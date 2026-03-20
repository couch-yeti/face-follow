import cv2
from pathlib import Path
from typing import List, Optional, Tuple
import config

FaceBox = Tuple[int, int, int, int]


class FaceDetector:
    def __init__(self) -> None:
        candidate_paths = [
            "/usr/share/opencv4/haarcascades/haarcascade_frontalface_default.xml",
            "/usr/share/opencv/haarcascades/haarcascade_frontalface_default.xml",
            str(
                Path(__file__).resolve().parents[2]
                / "data"
                / "haarcascades"
                / "haarcascade_frontalface_default.xml"
            ),
        ]

        cascade_path = next((p for p in candidate_paths if Path(p).exists()), None)
        if cascade_path is None:
            raise FileNotFoundError(
                "Could not find haarcascade_frontalface_default.xml"
            )

        self.classifier = cv2.CascadeClassifier(cascade_path)
        if self.classifier.empty():
            raise RuntimeError(f"Failed to load cascade classifier from {cascade_path}")

    def detect_faces(self, frame) -> List[FaceBox]:
        gray = cv2.cvtColor(frame, cv2.COLOR_RGB2GRAY)

        faces = self.classifier.detectMultiScale(
            gray,
            scaleFactor=config.FACE_SCALE_FACTOR,
            minNeighbors=config.FACE_MIN_NEIGHBORS,
            minSize=config.FACE_MIN_SIZE,
        )

        return [tuple(map(int, face)) for face in faces]

    def get_primary_face(self, faces: List[FaceBox]) -> Optional[FaceBox]:
        if not faces:
            return None

        return max(faces, key=lambda f: f[2] * f[3])