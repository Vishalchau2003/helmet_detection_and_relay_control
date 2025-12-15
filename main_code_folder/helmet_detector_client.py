# import cv2
# from ultralytics import YOLO
# import socket
# import time
# from datetime import datetime


# MODEL_PATH = "best.pt"
# RASPBERRY_PI_IP = "192.168.29.65"
# PORT = 65432 
# DETECTION_CONFIDENCE = 0.5
# SEND_TIMEOUT = 5
# RETRY_DELAY = 3
# USE_PERSISTENT_CONNECTION = False


# print(f"[🔄] Loading YOLO model from: {MODEL_PATH}")
# model = YOLO(MODEL_PATH)
# print(f"[✅] YOLO model loaded.")

# def timestamp():
#     return datetime.now().strftime("[%H:%M:%S]")

# def get_camera():
#     for index in range(3):
#         cap = cv2.VideoCapture(index)
#         if cap.isOpened():
#             print(f"{timestamp()} [🎥] Using camera index: {index}")
#             return cap
#         cap.release()
#     print(f"{timestamp()} [❌] ERROR: No webcam found.")
#     exit(1)

# def send_to_pi(signal, sock=None):
#     try:
#         if sock:
#             sock.sendall(signal.encode())
#         else:
#             with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
#                 s.settimeout(SEND_TIMEOUT)
#                 print(f"{timestamp()} [🌐] Connecting to Pi at {RASPBERRY_PI_IP}:{PORT}...")
#                 s.connect((RASPBERRY_PI_IP, PORT))
#                 s.sendall(signal.encode())
#         print(f"{timestamp()} [📡] Sent to Pi: '{signal}'")
#     except Exception as e:
#         print(f"{timestamp()} [⚠] ERROR sending '{signal}' to Pi: {e}")
#         time.sleep(RETRY_DELAY)

# # --- Camera Setup ---
# cap = get_camera()
# print(f"{timestamp()} [🟢] Starting helmet detection... Press 'q' to quit.")

# sock = None
# if USE_PERSISTENT_CONNECTION:
#     try:
#         sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
#         sock.settimeout(SEND_TIMEOUT)
#         print(f"{timestamp()} [🌐] Connecting to Pi once at {RASPBERRY_PI_IP}:{PORT}...")
#         sock.connect((RASPBERRY_PI_IP, PORT))
#         print(f"{timestamp()} [🔗] Persistent connection established.")
#     except Exception as e:
#         print(f"{timestamp()} [❌] Could not establish persistent connection: {e}")
#         sock = None

# try:
#     while True:
#         ret, frame = cap.read()
#         if not ret:
#             print(f"{timestamp()} [⚠] Failed to grab frame. Sending '0'.")
#             send_to_pi('0', sock)
#             continue

#         # Run YOLO detection
#         results = model.predict(frame, conf=DETECTION_CONFIDENCE, verbose=False)
#         names = results[0].names
#         boxes = results[0].boxes

#         detected = False
#         if boxes:
#             print(f"{timestamp()} [🔍] {len(boxes)} object(s) detected.")
#             for box in boxes:
#                 cls = int(box.cls[0])
#                 label = names[cls]
#                 print(f"{timestamp()} [📦] Detected: {label}")
#                 coords = box.xyxy[0].cpu().numpy().astype(int)
#                 x1, y1, x2, y2 = coords
#                 color = (0, 255, 0) if "helmet" in label.lower() else (0, 0, 255)
#                 cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
#                 cv2.putText(frame, label, (x1, y1 - 10),
#                             cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

#                 if "helmet" in label.lower():
#                     detected = True

#         else:
#             print(f"{timestamp()} [🔍] No objects detected.")

#         signal = "1" if detected else "0"
#         send_to_pi(signal, sock)

#         # Draw status label at top-left
#         status_text = "Helmet Detected" if detected else "No Helmet"
#         status_color = (0, 255, 0) if detected else (0, 0, 255)
#         cv2.putText(frame, status_text, (10, 30),
#                     cv2.FONT_HERSHEY_SIMPLEX, 1.0, status_color, 3)

#         cv2.imshow("Helmet Detection", frame)
#         if cv2.waitKey(1) & 0xFF == ord("q"):
#             print(f"{timestamp()} [👋] Quitting...")
#             break

# except Exception as e:
#     print(f"{timestamp()} [❗] ERROR in main loop: {e}")

# finally:
#     print(f"{timestamp()} [🔁] Cleaning up...")
#     cap.release()
#     if sock:
#         sock.close()
#     cv2.destroyAllWindows()
#     print(f"{timestamp()} [✅] Shutdown complete.")







import cv2
from ultralytics import YOLO
import socket
import time
from datetime import datetime
from collections import deque

# ========================
# CONFIGURATION
# ========================
MODEL_PATH = "best.pt"
# RASPBERRY_PI_IP = "192.168.29.65"//wifi(4g)
# RASPBERRY_PI_IP = "10.143.234.174"
RASPBERRY_PI_IP = "raspberry.local"


PORT = 65432 
DETECTION_CONFIDENCE = 0.5
SEND_TIMEOUT = 5
RETRY_DELAY = 3
USE_PERSISTENT_CONNECTION = False

SMOOTHING_FRAMES = 10   # 👈 Change this (e.g., 5 = faster, 20 = more stable)

# ========================
print(f"[🔄] Loading YOLO model from: {MODEL_PATH}")
model = YOLO(MODEL_PATH)
print(f"[✅] YOLO model loaded.")

def timestamp():
    return datetime.now().strftime("[%H:%M:%S]")

def get_camera():
    for index in range(3):
        cap = cv2.VideoCapture(index)
        if cap.isOpened():
            print(f"{timestamp()} [🎥] Using camera index: {index}")
            return cap
        cap.release()
    print(f"{timestamp()} [❌] ERROR: No webcam found.")
    exit(1)

def send_to_pi(signal, sock=None):
    try:
        if sock:
            sock.sendall(signal.encode())
        else:
            with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
                s.settimeout(SEND_TIMEOUT)
                print(f"{timestamp()} [🌐] Connecting to Pi at {RASPBERRY_PI_IP}:{PORT}...")
                s.connect((RASPBERRY_PI_IP, PORT))
                s.sendall(signal.encode())
        print(f"{timestamp()} [📡] Sent to Pi: '{signal}'")
    except Exception as e:
        print(f"{timestamp()} [⚠] ERROR sending '{signal}' to Pi: {e}")
        time.sleep(RETRY_DELAY)

# --- Camera Setup ---
cap = get_camera()
print(f"{timestamp()} [🟢] Starting helmet detection... Press 'q' to quit.")

sock = None
if USE_PERSISTENT_CONNECTION:
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(SEND_TIMEOUT)
        print(f"{timestamp()} [🌐] Connecting to Pi once at {RASPBERRY_PI_IP}:{PORT}...")
        sock.connect((RASPBERRY_PI_IP, PORT))
        print(f"{timestamp()} [🔗] Persistent connection established.")
    except Exception as e:
        print(f"{timestamp()} [❌] Could not establish persistent connection: {e}")
        sock = None

# --- Decision Smoothing ---
decision_history = deque(maxlen=SMOOTHING_FRAMES)
last_signal = None

try:
    while True:
        ret, frame = cap.read()
        if not ret:
            print(f"{timestamp()} [⚠] Failed to grab frame. Sending '0'.")
            send_to_pi('0', sock)
            continue

        # Run YOLO detection
        results = model.predict(frame, conf=DETECTION_CONFIDENCE, verbose=False)
        names = results[0].names
        boxes = results[0].boxes

        detected = False
        if boxes:
            print(f"{timestamp()} [🔍] {len(boxes)} object(s) detected.")
            for box in boxes:
                cls = int(box.cls[0])
                label = names[cls]
                print(f"{timestamp()} [📦] Detected: {label}")
                coords = box.xyxy[0].cpu().numpy().astype(int)
                x1, y1, x2, y2 = coords
                color = (0, 255, 0) if "helmet" in label.lower() else (0, 0, 255)
                cv2.rectangle(frame, (x1, y1), (x2, y2), color, 2)
                cv2.putText(frame, label, (x1, y1 - 10),
                            cv2.FONT_HERSHEY_SIMPLEX, 0.7, color, 2)

                if "helmet" in label.lower():
                    detected = True

        else:
            print(f"{timestamp()} [🔍] No objects detected.")

        # --- Smoothing logic ---
        decision_history.append("1" if detected else "0")
        if decision_history.count("1") > decision_history.count("0"):
            final_signal = "1"
        else:
            final_signal = "0"

        # Send only if decision changed
        if final_signal != last_signal:
            send_to_pi(final_signal, sock)
            last_signal = final_signal

        # Draw status label at top-left
        status_text = "Helmet Detected" if final_signal == "1" else "No Helmet"
        status_color = (0, 255, 0) if final_signal == "1" else (0, 0, 255)
        cv2.putText(frame, status_text, (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1.0, status_color, 3)

        cv2.imshow("Helmet Detection", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            print(f"{timestamp()} [👋] Quitting...")
            break

except Exception as e:
    print(f"{timestamp()} [❗] ERROR in main loop: {e}")

finally:
    print(f"{timestamp()} [🔁] Cleaning up...")
    cap.release()
    if sock:
        sock.close()
    cv2.destroyAllWindows()
    print(f"{timestamp()} [✅] Shutdown complete.")
