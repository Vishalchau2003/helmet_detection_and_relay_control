# 🪖 Helmet Detection and Relay Control

This project combines Machine Learning with embedded hardware to create a simple bike safety system. The goal is to ensure that a rider is wearing a helmet before the bike can move.

A camera connected to a Raspberry Pi captures the rider's image. The trained machine learning model checks whether a helmet is present. Based on the prediction, the Raspberry Pi controls a relay module that either allows or blocks power to the motor.

## 🚀 Features

* Detects whether the rider is wearing a helmet
* Controls the motor using a relay module
* Runs on a Raspberry Pi
* Real-time image processing
* Demonstrates the integration of AI with hardware

## 🛠️ Hardware Used

* Raspberry Pi
* Camera Module / USB Camera
* Relay Module
* DC Motor
* Battery
* Connecting Wires

## 💻 Software & Libraries

* Python
* OpenCV
* TensorFlow / Keras
* NumPy

## ⚙️ How It Works

1. The camera captures the rider's image.
2. The Raspberry Pi processes the image using the trained machine learning model.
3. If a helmet is detected, the Raspberry Pi activates the relay.
4. The relay supplies power from the battery to the motor, allowing it to run.
5. If no helmet is detected, the relay remains OFF, and the motor does not receive power.

## 📂 Project Structure

```text
helmet_detection_and_relay_control/
├── main_code_folder/
├── helmet_detection_model/
└── README.md
```

## 🌱 Future Improvements

* Improve detection accuracy using YOLOv8.
* Add face recognition for rider authentication.
* Send notifications when a rider attempts to start the bike without a helmet.
* Develop a compact PCB for easier deployment.

## 📌 About the Project

I built this project to learn how machine learning can be combined with embedded systems to solve real-world problems. It helped me gain hands-on experience with Raspberry Pi, computer vision, relay control, and hardware integration.
