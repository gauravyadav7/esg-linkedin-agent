from duckduckgo_search import DDGS
from typing import List, Dict

class Researcher:
    def __init__(self, region: str = "Middle East"):
        self.region = region
        self.ddgs = DDGS()

    def search_news(self, custom_query: str = None, max_results: int = 5) -> List[Dict]:
        query = custom_query or f"ESG news {self.region} sustainability"
        print(f"Searching for: {query}")
        
        max_retries = 3
        for attempt in range(max_retries):
            try:
                # Use news search as it is more reliable for this use case
                results = self.ddgs.news(query, max_results=max_results)
                return list(results)
            except Exception as e:
                print(f"Error during search (attempt {attempt+1}/{max_retries}): {e}")
                if "Ratelimit" in str(e):
                    import time
                    wait_time = 5 * (attempt + 1)
                    print(f"Rate limit hit. Waiting {wait_time} seconds...")
                    time.sleep(wait_time)
                else:
                    # If it's not a rate limit, it might be something else we can't fix by waiting, but let's try once more just in case
                    if attempt < max_retries - 1:
                        time.sleep(2)
                    else:
                        return []
        return []

    def format_research(self, results: List[Dict]) -> str:
        formatted_text = "Here are the latest news findings:\n\n"
        for i, res in enumerate(results, 1):
            formatted_text += f"{i}. Title: {res.get('title')}\n"
            # News results use 'url', text results used 'href'
            link = res.get('url', res.get('href', 'N/A'))
            formatted_text += f"   Link: {link}\n"
            formatted_text += f"   Snippet: {res.get('body')}\n"
            formatted_text += f"   Source: {res.get('source', 'Unknown')}\n\n"
        return formatted_text
