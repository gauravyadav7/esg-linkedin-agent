from duckduckgo_search import DDGS

def test_search():
    print("Testing DDGS NEWS search...")
    try:
        ddgs = DDGS()
        query = "ESG news Middle East"
        print(f"Querying: {query}")
        results = ddgs.news(query, max_results=5)
        
        results_list = list(results)
        print(f"Found {len(results_list)} results.")
        for r in results_list:
            print(r)
            
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    test_search()
