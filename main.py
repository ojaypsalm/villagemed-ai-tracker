import cv2
import mediapipe as mp
import os
import time
import math
import random

# Initialize mediapipe FaceMesh
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(max_num_faces=1, refine_landmarks=True)
mp_drawing = mp.solutions.drawing_utils
mp_styles = mp.solutions.drawing_styles

# Create screenshots folder if not exists
if not os.path.exists("screenshots"):
    os.makedirs("screenshots")

cap = cv2.VideoCapture(0)

screenshot_count = 0
prev_time = 0
blink_count = 0
last_blink_time = time.time()

def euclidean(p1, p2, frame_shape):
    """Helper function: compute distance between two landmarks."""
    h, w, _ = frame_shape
    x1, y1 = int(p1.x * w), int(p1.y * h)
    x2, y2 = int(p2.x * w), int(p2.y * h)
    return math.dist([x1, y1], [x2, y2])

while cap.isOpened():
    success, frame = cap.read()
    if not success:
        continue

    rgb_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = face_mesh.process(rgb_frame)

    expression = "neutral"

    if results.multi_face_landmarks:
        for face_landmarks in results.multi_face_landmarks:
            # Draw mesh
            mp_drawing.draw_landmarks(
                image=frame,
                landmark_list=face_landmarks,
                connections=mp_face_mesh.FACEMESH_TESSELATION,
                landmark_drawing_spec=None,
                connection_drawing_spec=mp_styles.get_default_face_mesh_tesselation_style()
            )

            # Get key points (eyes + mouth)
            landmarks = face_landmarks.landmark
            left_eye = euclidean(landmarks[159], landmarks[145], frame.shape)
            right_eye = euclidean(landmarks[386], landmarks[374], frame.shape)
            eye_avg = (left_eye + right_eye) / 2

            mouth_open = euclidean(landmarks[13], landmarks[14], frame.shape)

            # Simple expression rules
            if mouth_open > 20:
                expression = "happy"
            elif eye_avg < 5:
                expression = "stressed"
            else:
                expression = "neutral"

            # Blink detection (rough)
            if eye_avg < 3.5:  # eyes closed
                if time.time() - last_blink_time > 0.2:
                    blink_count += 1
                    last_blink_time = time.time()

    # --- FPS ---
    curr_time = time.time()
    fps = 1 / (curr_time - prev_time) if prev_time else 0
    prev_time = curr_time

    # --- Vital Signs (simulated) ---
    heart_rate = 75 + random.randint(-5, 15) if expression == "neutral" else 90 + random.randint(-10, 15)
    respiratory_rate = 16 + random.randint(-2, 4) if expression == "neutral" else 22 + random.randint(-2, 6)
    temperature = 36.5 + random.uniform(-0.3, 0.5)

    # Overlay info
    cv2.putText(frame, f"FPS: {int(fps)}", (20, 40),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv2.putText(frame, f"Expression: {expression}", (20, 80),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 0), 2)
    cv2.putText(frame, f"HR: {int(heart_rate)} bpm", (20, 120),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 255), 2)
    cv2.putText(frame, f"Resp: {int(respiratory_rate)} /min", (20, 160),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 0, 255), 2)
    cv2.putText(frame, f"Temp: {temperature:.1f} C", (20, 200),
                cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 165, 255), 2)

    # Show
    cv2.imshow("VillageMed Prototype", frame)

    key = cv2.waitKey(1) & 0xFF
    if key == ord('q'):
        break
    elif key == ord('s'):
        screenshot_name = f"screenshots/face_{int(time.time())}.png"
        cv2.imwrite(screenshot_name, frame)
        screenshot_count += 1
        print(f"Screenshot saved: {screenshot_name} | Expression: {expression} | HR: {heart_rate}")
        if screenshot_count >= 5:
            print("5 screenshots captured. Task complete!")
            break

cap.release()
cv2.destroyAllWindows()
