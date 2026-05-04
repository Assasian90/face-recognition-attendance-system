# Face Recognition Attendance System

A real-time face recognition-based attendance system built using Python, OpenCV, and Tkinter. This system automates attendance marking by detecting and recognizing faces through a webcam.

---

## Features

- Real-time face detection using Haar Cascade  
- Face recognition using LBPH algorithm  
- Automatic attendance marking  
- Attendance stored in CSV and MySQL database  
- Student management system (Add, Update, Delete)  
- Dataset collection (multiple images per user)  
- Graphical user interface using Tkinter  

---

## Tech Stack

- Language: Python  
- Libraries: OpenCV, NumPy, Pillow  
- GUI: Tkinter  
- Database: MySQL  
- Storage: CSV  

---

## Project Structure
face-recognition-attendance/
│
├── data/ # Dataset images
├── images/ # UI images
├── student_window.py # Student management module
├── train.py # Model training module
├── face_recognizere.py # Face recognition module
├── attendance.py # Attendance management
├── home_window.py # Main dashboard
├── classifier.xml # Trained model file
├── haarcascade_frontalface_default.xml
└── attendance.csv


---

## Installation and Setup

1. Clone the repository:
git clone https://github.com/Assasian90/face-recognition-attendance.git

cd face-recognition-attendance


2. Install dependencies:


3. Run the application:

## python home_window.py

---

## How It Works

1. Add student details  
2. Capture face dataset using webcam  
3. Train the model using the LBPH algorithm  
4. Start face recognition  
5. System detects and recognizes faces in real time  
6. Attendance is marked automatically  

---

## Sample Output


---

## Requirements

- Python 3.x  
- Webcam  
- MySQL installed and configured  

---

## Future Improvements

- Improve accuracy using advanced machine learning models  
- Add cloud database integration  
- Deploy as a web-based application  
- Develop mobile application support  

---

## Author

Uday Sharma  

---

## Acknowledgment

This project was developed as part of industrial training to apply concepts of computer vision, machine learning, and software development.
