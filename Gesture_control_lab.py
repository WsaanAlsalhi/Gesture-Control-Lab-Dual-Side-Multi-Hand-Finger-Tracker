# -------------------------------------------------
# 🧠 Gesture Control Lab - Dual-Side Finger Tracker (Front/Back)
# -------------------------------------------------
# ✅ Counts fingers correctly whether palm or back of hand faces camera
# ✅ Works for both Left/Right hands
# ✅ Full HD + full-screen display
# -------------------------------------------------

import cv2
import mediapipe as mp
import math

# 🎥 Camera setup
cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1920)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 1080)
cap.set(cv2.CAP_PROP_FPS, 60)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=10,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)
mp_draw = mp.solutions.drawing_utils
tips_ids = [4, 8, 12, 16, 20]

cv2.namedWindow("Gesture Control Lab - Dual-Side Tracker", cv2.WND_PROP_FULLSCREEN)
cv2.setWindowProperty("Gesture Control Lab - Dual-Side Tracker",
                      cv2.WND_PROP_FULLSCREEN, cv2.WINDOW_FULLSCREEN)

def distance(a, b):
    return math.hypot(a[0] - b[0], a[1] - b[1])

while True:
    success, frame = cap.read()
    if not success:
        continue

    frame = cv2.flip(frame, 1)
    h, w, _ = frame.shape
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    total_fingers_all_hands = 0

    if results.multi_hand_landmarks:
        for hand_landmarks, hand_label in zip(results.multi_hand_landmarks, results.multi_handedness):
            label = hand_label.classification[0].label  # "Left" or "Right"

            lm = []
            for point in hand_landmarks.landmark:
                lm.append((int(point.x * w), int(point.y * h), point.z))

            # 🔄 Check palm orientation (front/back)
            # if middle of palm (point 9) z < wrist z => palm facing camera
            palm_facing_camera = lm[9][2] < lm[0][2]

            fingers_up = 0

            # 🖖 Count fingers (index to pinky)
            for i in range(1, 5):
                tip_y = lm[tips_ids[i]][1]
                pip_y = lm[tips_ids[i] - 2][1]

                if palm_facing_camera:
                    # palm facing camera (front)
                    if tip_y < pip_y - 15:
                        fingers_up += 1
                else:
                    # back of hand
                    if tip_y > pip_y + 15:
                        fingers_up += 1

            # 👍 Thumb logic (depends on hand side)
            if label == "Right":
                if palm_facing_camera:
                    if lm[4][0] > lm[3][0] + 25:
                        fingers_up += 1
                else:
                    if lm[4][0] < lm[3][0] - 25:
                        fingers_up += 1
            else:  # Left hand
                if palm_facing_camera:
                    if lm[4][0] < lm[3][0] - 25:
                        fingers_up += 1
                else:
                    if lm[4][0] > lm[3][0] + 25:
                        fingers_up += 1

            total_fingers_all_hands += fingers_up

            # 📦 Draw box & label
            x_coords = [p[0] for p in lm]
            y_coords = [p[1] for p in lm]
            x_min, x_max = min(x_coords), max(x_coords)
            y_min, y_max = min(y_coords), max(y_coords)

            color = (0, 255, 255) if label == "Right" else (255, 100, 255)
            cv2.rectangle(frame, (x_min - 20, y_min - 20),
                          (x_max + 20, y_max + 20), color, 3)
            face_text = "Palm" if palm_facing_camera else "Back"
            cv2.putText(frame, f"{label} ({face_text}): {fingers_up}",
                        (x_min, y_min - 30), cv2.FONT_HERSHEY_SIMPLEX, 1.2, color, 3)

            mp_draw.draw_landmarks(frame, hand_landmarks, mp_hands.HAND_CONNECTIONS)

    # 🔢 Total
    cv2.putText(frame, f"Total Fingers: {total_fingers_all_hands}",
                (w // 2 - 300, 100), cv2.FONT_HERSHEY_SIMPLEX, 2, (0, 255, 0), 5)

    cv2.imshow("Gesture Control Lab - Dual-Side Tracker", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
