import numpy as np
from tensorflow.keras.models import load_model

GESTURES = ["open_palm", "scroll", "swipe", "fist", "pinch"]

model = load_model("model/gesture_model.h5")

def predict_gesture(landmarks):
    data = np.array(landmarks).reshape(1, -1)
    probs = model.predict(data, verbose=0)
    return GESTURES[np.argmax(probs)]
