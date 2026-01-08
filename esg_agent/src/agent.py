import os
from typing import Optional
from dotenv import load_dotenv

from .history import ArticleHistory
from .researcher import Researcher
from .writer import Writer

class ESGAgent:
    def __init__(self, history_file: str = "data/history.json"):
        load_dotenv()
        self.history = ArticleHistory(history_file)
        self.researcher = Researcher(region="Middle East")
        
        try:
            self.writer = Writer()
        except ValueError as e:
            print(f"Warning: Writer could not be initialized. Environment variable missing? {e}")
            self.writer = None

    def run(self) -> Optional[str]:
        print("Starting ESG Agent...")
        
        # 1. Get recent topics to avoid repetition
        recent_topics = self.history.get_recent_topics()
        print(f"Avoiding recent topics: {recent_topics}")

        # 2. Research latest news
        print("Researching latest ESG news in Middle East...")
        news_results = self.researcher.search_news(max_results=5)
        if not news_results:
            print("No news found.")
            return None

        # 3. Select a topic (simple heuristic: first result that isn't repeated)
        selected_topic = None
        selected_news_summary = ""
        
        for news in news_results:
            title = news.get("title", "No Title")
            if not self.history.is_topic_covered(title):
                selected_topic = title
                selected_news_summary = self.researcher.format_research([news])
                break
        
        if not selected_topic:
            print("All found topics seem to be covered recently or no valid topics found.")
            # Fallback: just use the top news item anyway if we are desperate, 
            # or maybe the second one. For now let's stop.
            print("Fallback: Using the first article to generate content update.")
            if news_results:
                selected_topic = news_results[0].get("title")
                selected_news_summary = self.researcher.format_research([news_results[0]])
            else:
                return None

        print(f"Selected Topic: {selected_topic}")

        # 4. Write Article
        if self.writer:
            print("Drafting article...")
            article_content = self.writer.generate_article(selected_topic, selected_news_summary)
            
            # 5. Save to history
            if article_content and "Error" not in article_content:
                self.history.add_article(selected_topic, article_content)
                print("Article saved to history.")
                return article_content
            else:
                print(f"Failed to generate article. Reason: {article_content}")
                return None
        else:
            print("Writer not initialized. Cannot generate article.")
            return None
