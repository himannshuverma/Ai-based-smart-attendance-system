import os
import subprocess
import sys

import cv2

from face_utils import detect_faces, get_face_crop, load_known_faces, mark_attendance, predict_face


def show_alert(title: str, message: str) -> None:
    print(f"[ALERT] {title}: {message}")

    # On macOS prefer using AppleScript (osascript) to avoid optional
    # dependencies like `pyobjus` that `plyer` may require.
    try:
        import importlib

        if sys.platform == "darwin":
            try:
                subprocess.run([
                    "osascript",
                    "-e",
                    f'display notification "{message}" with title "{title}"'
                ], check=False)
                return
            except Exception:
                pass

        # If plyer is installed and usable, use it on other platforms
        if importlib.util.find_spec("plyer") is not None:
            try:
                from plyer import notification

                notification.notify(
                    title=title,
                    message=message,
                    app_name="Smart Attendance",
                    timeout=3,
                )
                return
            except Exception:
                pass
    except Exception:
        pass

    # Last-resort fallback: no-op (we already printed the alert above)


def run_attendance() -> None:
    known_faces = load_known_faces()
    if not known_faces:
        print("No known faces registered yet. Please run register_face.py first.")
        return

    notified_names: set[str] = set()
    capture = cv2.VideoCapture(0)
    print("Press 'q' to quit.")

    while True:
        success, frame = capture.read()
        if not success:
            print("Unable to access the webcam.")
            break

        for face_rect in detect_faces(frame):
            x, y, width, height = face_rect
            face_crop = get_face_crop(frame, face_rect)
            predicted_name, confidence = predict_face(face_crop)
            label = "Unknown"
            status_message = ""
            if predicted_name:
                if predicted_name not in notified_names:
                    if mark_attendance(predicted_name):
                        status_message = f"Attendance marked for {predicted_name}"
                        label = f"{predicted_name} ({confidence})"
                        show_alert("Attendance Marked", f"Attendance marked for {predicted_name}")
                    else:
                        status_message = f"Attendance already marked for {predicted_name}"
                        label = f"{predicted_name} ({confidence})"
                        show_alert("Attendance Already Marked", f"Attendance already marked for {predicted_name}")
                    notified_names.add(predicted_name)
            else:
                label = f"Unknown ({confidence})"

            cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), 2)
            if status_message:
                display_text = f"{predicted_name}: {status_message}" if predicted_name else status_message
                cv2.putText(frame, display_text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
            else:
                display_text = predicted_name if predicted_name else label
                cv2.putText(frame, display_text, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.imshow("Smart Attendance", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    run_attendance()
