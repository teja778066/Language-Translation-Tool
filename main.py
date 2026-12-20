import os
from dotenv import load_dotenv
from sarvamai import SarvamAI

load_dotenv()

api_key = os.getenv("SARVAM_API_KEY")

if not api_key:
    print("API key not found. Check your .env file.")
else:
    client = SarvamAI(api_subscription_key=api_key)

    print("ENGLISH TO TELUGU TRANSLATOR")

    text = input("Enter English text: ")

    try:
        response = client.text.translate(
            input=text,
            source_language_code="en-IN",
            target_language_code="te-IN",
            model="sarvam-translate:v1"
        )

        print("Telugu Translation:", response.translated_text)
    except Exception as error:
        print("Error type:", type(error).__name__)
        print("Status code:", getattr(error, "status_code", "Not available"))
        print("Error details:", getattr(error, "body", str(error)))