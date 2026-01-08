import json
import os
from datetime import datetime
from typing import List, Dict, Optional

class ArticleHistory:
    def __init__(self, data_file: str = "data/history.json"):
        self.data_file = data_file
        self.history: List[Dict] = self._load_history()

    def _load_history(self) -> List[Dict]:
        if not os.path.exists(self.data_file):
            return []
        try:
            with open(self.data_file, 'r') as f:
                return json.load(f)
        except json.JSONDecodeError:
            return []

    def save_history(self):
        os.makedirs(os.path.dirname(self.data_file), exist_ok=True)
        with open(self.data_file, 'w') as f:
            json.dump(self.history, f, indent=2)

    def is_topic_covered(self, topic: str, threshold: float = 0.8) -> bool:
        # Simple string matching for now, could be improved with embeddings later
        topic_lower = topic.lower()
        for article in self.history:
            if topic_lower in article.get('topic', '').lower():
                return True
        return False

    def add_article(self, topic: str, content: str):
        entry = {
            "date": datetime.now().isoformat(),
            "topic": topic,
            "content_snippet": content[:200] + "..."
        }
        self.history.append(entry)
        self.save_history()

    def get_recent_topics(self, limit: int = 5) -> List[str]:
        return [entry['topic'] for entry in self.history[-limit:]]
