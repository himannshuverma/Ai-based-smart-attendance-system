import csv
import json
import re
from datetime import datetime
from pathlib import Path

import cv2
import numpy as np

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
LABELS_FILE = DATA_DIR / "labels.json"
ATTENDANCE_FILE = BASE_DIR / "attendance.csv"
FACE_CASCADE = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")


def ensure_data_dir() -> None:
    DATA_DIR.mkdir(exist_ok=True)


def slugify(name: str) -> str:
    return re.sub(r"[^a-z0-9]+", "_", name.lower()).strip("_")


def detect_faces(frame: np.ndarray) -> list[tuple[int, int, int, int]]:
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    detections = FACE_CASCADE.detectMultiScale(
        gray,
        scaleFactor=1.08,
        minNeighbors=6,
        minSize=(80, 80),
    )
    return [tuple(rect) for rect in detections]


def get_face_crop(frame: np.ndarray, face_rect: tuple[int, int, int, int]) -> np.ndarray:
    x, y, width, height = face_rect
    return frame[y:y + height, x:x + width]


def _prepare_image(image: np.ndarray) -> np.ndarray:
    if len(image.shape) == 3:
        gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    else:
        gray = image

    gray = cv2.equalizeHist(gray)
    gray = cv2.GaussianBlur(gray, (5, 5), 0)
    return cv2.resize(gray, (200, 200))


def save_known_face(name: str, image: np.ndarray) -> int:
    ensure_data_dir()
    person_dir = DATA_DIR / slugify(name)
    person_dir.mkdir(exist_ok=True)
    sample_count = len(list(person_dir.glob("*.jpg")))
    sample_path = person_dir / f"sample_{sample_count + 1:02d}.jpg"

    prepared = _prepare_image(image)
    cv2.imwrite(str(sample_path), prepared, [cv2.IMWRITE_JPEG_QUALITY, 95])
    save_labels()
    return sample_count + 1


def save_labels() -> None:
    ensure_data_dir()
    person_dirs = sorted([path for path in DATA_DIR.iterdir() if path.is_dir() and not path.name.startswith(".")])
    label_names = {}
    for label_id, person_dir in enumerate(person_dirs, start=1):
        label_names[str(label_id)] = person_dir.name.replace("_", " ").title()

    with LABELS_FILE.open("w", encoding="utf-8") as handle:
        json.dump(label_names, handle, indent=2)


def load_known_faces() -> list[str]:
    ensure_data_dir()
    if not LABELS_FILE.exists():
        return []

    with LABELS_FILE.open("r", encoding="utf-8") as handle:
        label_names = json.load(handle)

    return [name for _, name in sorted(label_names.items(), key=lambda item: item[0])]


def _train_recognizer() -> tuple[cv2.face_LBPHFaceRecognizer | None, dict[str, str]]:
    ensure_data_dir()
    if not LABELS_FILE.exists():
        return None, {}

    with LABELS_FILE.open("r", encoding="utf-8") as handle:
        label_names = json.load(handle)

    person_dirs = sorted([path for path in DATA_DIR.iterdir() if path.is_dir() and not path.name.startswith(".")])
    if not person_dirs:
        return None, {}

    faces: list[np.ndarray] = []
    labels: list[int] = []

    for label_id, person_dir in enumerate(person_dirs, start=1):
        for image_path in sorted(person_dir.glob("*.jpg")):
            sample = cv2.imread(str(image_path), cv2.IMREAD_GRAYSCALE)
            if sample is None:
                continue
            prepared = _prepare_image(sample)
            faces.append(prepared)
            labels.append(label_id)

    if not faces:
        return None, {}

    recognizer = cv2.face.LBPHFaceRecognizer_create()
    recognizer.train(faces, np.array(labels))
    return recognizer, label_names


def predict_face(image: np.ndarray) -> tuple[str | None, int]:
    ensure_data_dir()
    recognizer, label_names = _train_recognizer()
    if recognizer is None or not label_names:
        return None, 0

    prepared = _prepare_image(image)
    label_id, confidence = recognizer.predict(prepared)
    name = label_names.get(str(label_id), None)

    if confidence > 90:
        return None, int(confidence)

    return name, int(confidence)


def mark_attendance(name: str, csv_path: str | None = None) -> bool:
    if csv_path is None:
        csv_path = str(ATTENDANCE_FILE)

    today = datetime.now().strftime("%Y-%m-%d")
    file_exists = Path(csv_path).exists()

    rows: list[dict] = []
    if file_exists:
        with open(csv_path, "r", newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))

    for row in rows:
        if row.get("name") == name and row.get("date") == today:
            return False

    with open(csv_path, "a", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=["name", "date", "time"])
        if not file_exists:
            writer.writeheader()
        writer.writerow({
            "name": name,
            "date": today,
            "time": datetime.now().strftime("%H:%M:%S"),
        })

    return True
