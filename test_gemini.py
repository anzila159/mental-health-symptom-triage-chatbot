import os
import google.generativeai as genai
from dotenv import load_dotenv

def test_gemini():
    load_dotenv()
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key or api_key == "YOUR_GEMINI_API_KEY_HERE":
        print("[ERROR] GEMINI_API_KEY not found in .env file or is still the placeholder.")
        return

    try:
        print(f"[TEST] Testing Gemini API with key starting with: {api_key[:5]}...")
        genai.configure(api_key=api_key)
        # Using gemini-flash-latest for better quota availability
        model = genai.GenerativeModel('gemini-flash-latest')
        
        response = model.generate_content("Hello! Say 'Gemini is active' if you can hear me.")
        print(f"[SUCCESS] Response: {response.text.strip()}")
        
    except Exception as e:
        print(f"[ERROR] Gemini API Error: {str(e)}")

if __name__ == "__main__":
    test_gemini()
