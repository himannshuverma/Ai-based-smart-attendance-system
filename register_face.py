import cv2

from face_utils import detect_faces, get_face_crop, save_known_face


def register_face() -> None:
    name = input("Enter the person's name: ").strip()
    if not name:
        print("Name cannot be empty.")
        return

    capture = cv2.VideoCapture(0)
    print("Press 's' to save the current face.")
    print("Press 'q' to quit.")

    while True:
        success, frame = capture.read()
        if not success:
            print("Unable to access the webcam.")
            break

        face_rects = detect_faces(frame)
        for face_rect in face_rects:
            x, y, width, height = face_rect
            cv2.rectangle(frame, (x, y), (x + width, y + height), (0, 255, 0), 2)
            cv2.putText(frame, "Face detected", (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

        cv2.putText(frame, "Press 's' to save", (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)
        cv2.imshow("Register Face", frame)

        key = cv2.waitKey(1) & 0xFF
        if key == ord("s"):
            if not face_rects:
                print("No face detected. Try again.")
                continue

            face_crop = get_face_crop(frame, face_rects[0])
            for index in range(3):
                save_known_face(name, face_crop)
            print(f"Registered {name} successfully with 3 quality samples.")
            break
        if key == ord("q"):
            break

    capture.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    register_face()
