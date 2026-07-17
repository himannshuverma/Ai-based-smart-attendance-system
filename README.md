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
![Face Recognition](<img width="1280" height="832" alt="abhishek" src="https://github.com/user-attachments/assets/4a31d508-f1b7-4177-aae7-a6009809dbc5" />
)

### Attendance Already Marked
![Attendance Already Marked](<img width="1140" height="139" alt="output" src="https://github.com/user-attachments/assets/274d54f0-cc27-49b7-bb79-005010bbb0b1" />
)

### Real-time Face Detection
![Real-time Detection](<img width="1280" height="832" alt="screenshot" src="https://github.com/user-attachments/assets/89cb2389-0581-4e40-8c88-eb835e675930" />
)
