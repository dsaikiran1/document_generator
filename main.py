import os
from dotenv import load_dotenv
from google import genai

# 1. Load the hidden .env file
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    print("❌ Error: GEMINI_API_KEY not found in .env file!")
    exit()

# 2. Initialize the Gemini Client
client = genai.Client(api_key=api_key)

def verify_connection():
    print("🛰️ Connecting to Gemini 2.5 Flash...")
    try:
        # Simple test prompt
        response = client.models.generate_content(
            model="gemini-2.5-flash",
            contents="Say 'System Online' if you can read this."
        )
        print(f"✅ Response: {response.text}")
    except Exception as e:
        print(f"❌ Connection Failed: {e}")

if __name__ == "__main__":
    verify_connection()