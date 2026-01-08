import os
import google.generativeai as genai
from typing import Optional

class Writer:
    def __init__(self, api_key: Optional[str] = None, model_name: str = "gemini-2.0-flash"):
        key = api_key or os.getenv("GEMINI_API_KEY")
        if not key:
            raise ValueError("GEMINI_API_KEY not found in environment variables.")
        genai.configure(api_key=key)
        self.model = genai.GenerativeModel(model_name)

    def generate_article(self, topic: str, research_summary: str) -> str:
        prompt = f"""
        You are an expert ESG consultant for the Middle East region.
        Write a short, authentic LinkedIn article about the following topic: "{topic}".
        
        Use the following research to inform your writing (but do not just summarize it, add insight):
        {research_summary}

        Constraints:
        1. Keep it under 200 words.
        2. Tone: Professional, authentic, engaging, human-like.
        3. Target Audience: Business leaders in the Middle East.
        4. Focus: ESG (Environmental, Social, Governance) trends and impact.
        5. No hashtags in the output (I will add them manually if needed).
        
        Article:
        """
        try:
            response = self.model.generate_content(prompt)
            return response.text.strip()
        except Exception as e:
            return f"Error generating article: {e}"
