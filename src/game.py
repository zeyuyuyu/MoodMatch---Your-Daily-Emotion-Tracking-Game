import os
import cv2
import numpy as np
from tensorflow.keras.models import load_model

class MoodMatchGame:
    def __init__(self):
        self.emotion_model = load_model('models/emotion_recognition.h5')
        self.mood_history = []

    def capture_mood(self):
        cap = cv2.VideoCapture(0)
        ret, frame = cap.read()
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        face = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
        faces = face.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))

        if len(faces) > 0:
            x, y, w, h = faces[0]
            roi_gray = gray[y:y+h, x:x+w]
            roi_gray = cv2.resize(roi_gray, (48, 48), interpolation=cv2.INTER_AREA)
            roi_gray = roi_gray / 255.0
            roi_gray = np.expand_dims(roi_gray, axis=0)
            roi_gray = np.expand_dims(roi_gray, axis=3)
            emotion_label = self.emotion_model.predict(roi_gray)[0]
            emotion = ['Angry', 'Disgust', 'Fear', 'Happy', 'Neutral', 'Sad', 'Surprise'][np.argmax(emotion_label)]
            self.mood_history.append(emotion)
            print(f'Your current mood is: {emotion}')
        else:
            print('No face detected. Please try again.')
        cap.release()

    def view_mood_history(self):
        print('Your mood history:')
        for mood in self.mood_history:
            print(f'- {mood}')
