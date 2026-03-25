import numpy as np
import matplotlib.pyplot as plt

class MoodTrackingGame:
    def __init__(self):
        self.mood_history = []
        self.mood_scores = []

    def record_mood(self, mood_score):
        self.mood_history.append(len(self.mood_history) + 1)
        self.mood_scores.append(mood_score)

    def analyze_moods(self):
        mood_mean = np.mean(self.mood_scores)
        mood_std = np.std(self.mood_scores)
        mood_range = max(self.mood_scores) - min(self.mood_scores)
        return mood_mean, mood_std, mood_range

    def visualize_moods(self):
        plt.figure(figsize=(12, 6))
        plt.plot(self.mood_history, self.mood_scores, 'b-')
        plt.xlabel('Day')
        plt.ylabel('Mood Score')
        plt.title('Your Daily Mood Tracking')
        plt.grid(True)
        plt.show()
