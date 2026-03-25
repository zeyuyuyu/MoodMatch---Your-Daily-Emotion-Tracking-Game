import numpy as np
import tensorflow as tf
from tensorflow.keras.models import load_model

class MoodMatchGame:
    def __init__(self):
        self.emotion_model = load_model('emotion_model.h5')
        self.user_mood_history = []

    def analyze_emotion(self, image):
        """
        Analyze the emotion in a given image using a pre-trained deep learning model.
        """
        image = preprocess_image(image)
        emotion_probs = self.emotion_model.predict(image)[0]
        emotion_labels = ['angry', 'disgust', 'fear', 'happy', 'sad', 'surprise', 'neutral']
        emotion = emotion_labels[np.argmax(emotion_probs)]
        return emotion

    def track_mood(self, emotion):
        """
        Track the user's mood history and provide personalized recommendations.
        """
        self.user_mood_history.append(emotion)
        mood_frequency = {e: self.user_mood_history.count(e) for e in set(self.user_mood_history)}
        most_common_mood = max(mood_frequency, key=mood_frequency.get)
        recommendation = get_mood_recommendation(most_common_mood)
        return recommendation

    def play(self, image):
        """
        Analyze the emotion in an image and provide a personalized mood recommendation.
        """
        emotion = self.analyze_emotion(image)
        recommendation = self.track_mood(emotion)
        return emotion, recommendation

def preprocess_image(image):
    """
    Preprocess the input image for emotion analysis.
    """
    image = tf.image.resize(image, (48, 48))
    image = tf.keras.applications.mobilenet_v2.preprocess_input(image)
    return image

def get_mood_recommendation(mood):
    """
    Provide a personalized recommendation based on the user's most common mood.
    """
    recommendations = {
        'angry': 'Take a deep breath and try a calming activity like meditation.',
        'disgust': 'Reflect on what is causing this feeling and consider how to address it.',
        'fear': 'Talk to a friend or write down your thoughts to help process the emotion.',
        'happy': 'Savor this positive mood and find ways to spread more joy in your day.',
        'sad': 'Be kind to yourself and engage in activities that lift your spirits.',
        'surprise': 'Embrace the unexpected and use this as an opportunity for growth.',
        'neutral': 'Check in with yourself and see if there are any emotions you'd like to explore further.'
    }
    return recommendations[mood]
