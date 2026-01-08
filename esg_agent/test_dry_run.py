import sys
import os
from unittest.mock import MagicMock

# Add path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.agent import ESGAgent

def test_run():
    # Mocking the Writer because we might not have an API key in this environment OR to save tokens
    # But for a real "dry run" we want to test everything BUT the LLM call if not necessary.
    
    print("Initializing Agent with Mocked Writer and REAL Researcher...")
    agent = ESGAgent()
    
    # We want to test the REAL researcher now to ensure the fix works
    # agent.researcher = MagicMock() ... REMOVED

    # Mock the writer
    agent.writer = MagicMock()
    agent.writer.generate_article.return_value = "This is a MOCK article about ESG in the Middle East. It is very authentic."
    
    print("Running Agent...")
    article = agent.run()
    
    # We just want to ensure it completes successfully and finds a topic
    if article == "This is a MOCK article about ESG in the Middle East. It is very authentic.":
        print("SUCCESS: Agent flow completed and returned mock article.")
    else:
        print(f"FAILURE: Agent returned unexpected: {article}")

if __name__ == "__main__":
    test_run()
