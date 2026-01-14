import cv2
import mediapipe as mp
import numpy as np
import os

# ---------------- CONFIG ----------------
GESTURE_NAME = "fist"   # CHANGE THIS FOR EACH GESTURE
SAMPLES_REQUIRED = 250
DATASET_PATH = f"dataset/{GESTURE_NAME}"
# ----------------------------------------

os.makedirs(DATASET_PATH, exist_ok=True)

mp_hands = mp.solutions.hands
hands = mp_hands.Hands(
    static_image_mode=False,
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)
sample_count = len(os.listdir(DATASET_PATH))

print(f"Collecting samples for: {GESTURE_NAME}")

while sample_count < SAMPLES_REQUIRED:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    result = hands.process(rgb)

    if result.multi_hand_landmarks:
        for hand_landmarks in result.multi_hand_landmarks:
            landmarks = []
            for lm in hand_landmarks.landmark:
                landmarks.extend([lm.x, lm.y, lm.z])

            np.save(
                f"{DATASET_PATH}/{sample_count}.npy",
                np.array(landmarks)
            )
            sample_count += 1

            mp.solutions.drawing_utils.draw_landmarks(
                frame,
                hand_landmarks,
                mp_hands.HAND_CONNECTIONS
            )

    cv2.putText(
        frame,
        f"{GESTURE_NAME} : {sample_count}/{SAMPLES_REQUIRED}",
        (10, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        1,
        (0, 255, 0),
        2
    )

    cv2.imshow("DyNaGO - Dataset Collection", frame)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
