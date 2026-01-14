import cv2
import mediapipe as mp
from predict_gesture import predict_gesture
from controller import move_cursor, left_click, scroll, swipe_tab
from gesture_utils import get_scroll_direction, get_swipe_direction

mp_hands = mp.solutions.hands
mp_draw = mp.solutions.drawing_utils

hands = mp_hands.Hands(
    max_num_hands=1,
    min_detection_confidence=0.7,
    min_tracking_confidence=0.7
)

cap = cv2.VideoCapture(0)

prev_x, prev_y = None, None

while True:
    ret, frame = cap.read()
    if not ret:
        break

    frame = cv2.flip(frame, 1)
    rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
    results = hands.process(rgb)

    if results.multi_hand_landmarks:
        for hand in results.multi_hand_landmarks:
            landmarks = []
            for lm in hand.landmark:
                landmarks.extend([lm.x, lm.y, lm.z])

            gesture = predict_gesture(landmarks)

            index_x = hand.landmark[8].x
            index_y = hand.landmark[8].y

            # -------- ACTIONS --------
            if gesture == "open_palm":
                move_cursor(index_x, index_y)

            elif gesture == "pinch":
                left_click()

            elif gesture == "scroll":
                direction = get_scroll_direction(index_y, prev_y)
                if direction:
                    scroll(direction)

            elif gesture == "swipe":
                direction = get_swipe_direction(index_x, prev_x)
                if direction:
                    swipe_tab(direction)

            prev_x, prev_y = index_x, index_y

            cv2.putText(frame, gesture, (20, 50),
                        cv2.FONT_HERSHEY_SIMPLEX, 1.2, (0,255,0), 3)

            mp_draw.draw_landmarks(
                frame, hand, mp_hands.HAND_CONNECTIONS
            )

    cv2.imshow("DyNaGO - Gesture Control", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
