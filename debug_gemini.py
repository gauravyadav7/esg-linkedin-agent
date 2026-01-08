import os
import google.generativeai as genai

def test_gemini():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("ERROR: GEMINI_API_KEY not found in environment.")
        # Try to load from .env manually just in case
        try:
            from dotenv import load_dotenv
            load_dotenv()
            api_key = os.getenv("GEMINI_API_KEY")
            if api_key:
                print("Found API KEY in .env file.")
            else:
                print("Still no API KEY found after loading .env.")
                return
        except ImportError:
            pass

    try:
        genai.configure(api_key=api_key)
        print("Listing available models...")
        for m in genai.list_models():
            if 'generateContent' in m.supported_generation_methods:
                print(m.name)
        
        print("\nTesting generation with 'gemini-1.5-flash'...")
        model = genai.GenerativeModel('gemini-1.5-flash')
        response = model.generate_content("Hello, can you hear me?")
        print(f"Response: {response.text}")
        
    except Exception as e:
        print(f"\nFATAL ERROR:\n{e}")

if __name__ == "__main__":
    test_gemini()
