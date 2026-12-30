# AmbuRoute
AmbuRoute: Ambulance Route Obstacle Finder

A prototype that detects lane blockages with YOLOv8 and helps an ambulance choose a better route.

Problem

A blocked road can delay an ambulance when every minute matters.

Features
Lane blockage detection using YOLOv8
Route selection based on the detected blockage
Flask backend
Tech Stack
Python
YOLOv8 (Ultralytics)
Flask
Project Files
File	Purpose
main.py	Main script
send.py	Sending script
route.py	Route logic
accuracy.py	Accuracy script
Setup (Windows)
bash
python -m venv venv
venv\Scripts\activate
pip install ultralytics flask
Run

Open the project folder in VS Code and run the script you need:

bash
python main.py
python send.py
python route.py
python accuracy.py
Future Scope
Detection of street carts (thela) and road digging (khudai)
Map view showing the better route
ESP32-based traffic light control
Accuracy measurement and reporting
