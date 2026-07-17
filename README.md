# AI Smart Attendance System

A simple Python-based smart attendance system that uses a webcam and OpenCV face detection to register people and mark attendance automatically.

## Features
- Register a face with a name
- Detect faces from the webcam in real time
- Match recognized faces against stored profiles
- Save attendance records in a CSV file

## Setup
1. Create and activate a virtual environment:
   - `python3 -m venv .venv`
   - `source .venv/bin/activate`
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Register a person:
   - `python register_face.py`
4. Start attendance tracking:
   - `python attendance.py`

## Notes
- A working webcam is required.
- The system stores face samples in the `data/` folder.
- Attendance logs are written to `attendance.csv`.

## 📸 Screenshots

### Face Recognition & Attendance Detection
<img width="1280" height="832" alt="abhishek" src="https://github.com/user-attachments/assets/4206eca1-94b9-4dcc-ac72-c8cdea666cba" />


### Attendance Already Marked
<img width="1280" height="832" alt="screenshot" src="https://github.com/user-attachments/assets/9ac25212-fbf7-49e3-a706-e2ee66a0250a" />


### Real-time Face Detection
<img width="1140" height="139" alt="output" src="https://github.com/user-attachments/assets/c310a345-6816-4f81-aa6c-f7af9539d986" />


### Conclusion

The AI Smart Attendance System automates attendance using face detection and recognition with Python and OpenCV. It provides a simple, accurate, and efficient way to record attendance, reducing manual effort and improving reliability. The project can be further enhanced with advanced face recognition techniques and cloud-based storage.

