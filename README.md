# 🪖 Helmet Detection and Relay Control

This project combines Machine Learning with embedded hardware to create a simple bike safety system. The goal is to ensure that a rider is wearing a helmet before the bike can move.

A camera connected to a Raspberry Pi captures the rider's image. The **YOLOv8** model processes the camera feed in real time to detect whether the rider is wearing a helmet. Based on the prediction, the Raspberry Pi controls a relay module that either allows or blocks power to the motor.

## 🚀 Features

* Real-time helmet detection using **YOLOv8**
* Controls the motor using a relay module
* Runs on a Raspberry Pi
* Camera-based object detection
* Demonstrates the integration of AI with embedded hardware

## 🛠️ Hardware Used

* Raspberry Pi
* Camera Module / USB Camera
* Relay Module
* DC Motor
* Battery
* Connecting Wires

## 💻 Software & Libraries

* Python
* **YOLOv8 (Ultralytics)**
* OpenCV
* NumPy

## ⚙️ How It Works

1. The camera captures the rider's image.
2. The Raspberry Pi processes the image using the **YOLOv8** model.
3. The model detects whether the rider is wearing a helmet.
4. If a helmet is detected, the Raspberry Pi activates the relay.
5. The relay supplies power from the battery to the motor, allowing it to run.
6. If no helmet is detected, the relay remains OFF, preventing the motor from running.

## 📂 Project Structure

```text
helmet_detection_and_relay_control/
├── main_code_folder/
├── helmet_detection_model/
└── README.md
```

## 🌱 Future Improvements

* Improve detection accuracy with a larger custom dataset.
* Detect multiple riders simultaneously.
* Add license plate recognition.
* Send notifications to a mobile application.
* Build a compact PCB for easier deployment.

## 📌 About the Project

I built this project to explore how computer vision and embedded systems can work together to solve a real-world safety problem. Through this project, I gained hands-on experience with **YOLOv8**, Raspberry Pi, OpenCV, relay control, and hardware integration.
