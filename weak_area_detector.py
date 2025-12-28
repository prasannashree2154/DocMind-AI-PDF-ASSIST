from collections import defaultdict
from datetime import datetime

class WeakAreaDetector:
    def __init__(self):
        # Store topic-wise data
        self.topic_data = defaultdict(lambda: {
            "question_count": 0,
            "low_confidence_count": 0,
            "time_spent": 0,
            "last_accessed": None
        })

    def log_interaction(self, topic, confidence_score, time_spent_seconds):
        """
        Call this function every time user asks a question
        """
        self.topic_data[topic]["question_count"] += 1
        self.topic_data[topic]["time_spent"] += time_spent_seconds
        self.topic_data[topic]["last_accessed"] = datetime.now()

        if confidence_score < 60:
            self.topic_data[topic]["low_confidence_count"] += 1

    def detect_weak_areas(self):
        """
        Detect weak topics based on rules
        """
        weak_areas = []

        for topic, data in self.topic_data.items():
            if (
                data["question_count"] >= 3 and
                data["low_confidence_count"] >= 2
            ):
                weakness_score = self.calculate_weakness_score(data)
                weak_areas.append({
                    "topic": topic,
                    "weakness_score": weakness_score,
                    "suggestion": f"Revise {topic} with examples"
                })

        return weak_areas

    def calculate_weakness_score(self, data):
        """
        Calculate weakness score (0–100)
        """
        score = 100
        score -= data["low_confidence_count"] * 20
        score -= min(data["question_count"] * 5, 30)
        score -= min(data["time_spent"] / 60, 20)
        return max(int(score), 0)
