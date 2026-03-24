import numpy as np
import matplotlib.pyplot as plt

class EmotionTracker:
    def __init__(self):
        self.emotions = []
        self.timestamps = []

    def log_emotion(self, emotion, timestamp):
        self.emotions.append(emotion)
        self.timestamps.append(timestamp)

    def analyze_emotions(self):
        emotion_counts = {}
        for emotion in self.emotions:
            if emotion in emotion_counts:
                emotion_counts[emotion] += 1
            else:
                emotion_counts[emotion] = 1

        return emotion_counts

    def visualize_emotions(self):
        emotion_counts = self.analyze_emotions()
        emotions = list(emotion_counts.keys())
        counts = list(emotion_counts.values())

        plt.figure(figsize=(10, 6))
        plt.bar(emotions, counts)
        plt.xlabel('Emotion')
        plt.ylabel('Count')
        plt.title('Emotion Tracking')
        plt.xticks(rotation=90)
        plt.show()

# Example usage
tracker = EmotionTracker()
tracker.log_emotion('happy', '2023-04-01 10:00:00')
tracker.log_emotion('sad', '2023-04-02 14:30:00')
tracker.log_emotion('happy', '2023-04-03 09:15:00')
tracker.log_emotion('angry', '2023-04-04 16:45:00')
tracker.visualize_emotions()