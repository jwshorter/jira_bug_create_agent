# gemini_client.py
import google.generativeai as genai
import config

# Configure the API key from our config file
genai.configure(api_key=config.GOOGLE_API_KEY)
model = genai.GenerativeModel('gemini-2.5-flash')

def get_fix_suggestion(error_message: str) -> str:
    """Gets a troubleshooting suggestion from Gemini for a given error message."""
    try:
        prompt = (
            "You are an expert software developer. Provide a concise suggestion to fix the following error. "
            "Focus on the most likely cause and solution.\n\n"
            f"Error:\n```\n{error_message}\n```"
        )
        response = model.generate_content(prompt)
        return response.text.strip()
    except Exception as e:
        return f"Could not get a suggestion from Gemini: {e}"