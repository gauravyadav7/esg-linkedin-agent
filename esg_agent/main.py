import sys
import os

# Add the current directory to python path so we can import 'src'
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.agent import ESGAgent

def main():
    agent = ESGAgent()
    article = agent.run()
    
    if article:
        print("\n=== Generated Article ===\n")
        print(article)
        print("\n=========================\n")
    else:
        print("\nNo article generated.\n")

if __name__ == "__main__":
    main()
