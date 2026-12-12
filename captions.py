import os
import json
from dotenv import load_dotenv
from PIL import Image
from google import genai
from google.genai import types

load_dotenv()

MODEL = "gemini-3.5-flash-lite" # if you get a "model not found" error, change this name

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def build_prompt(style):
    return f"""Look at this image and write 5 short, funny meme captions for it.
The humor style must be: {style}.
Keep each caption under 12 words.
Return ONLY a JSON list of 5 strings."""

def generate_captions(image, style="Relatable"):
    response = client.models.generate_content(
        model=MODEL,
        contents=[image, build_prompt(style)],
        config=types.GenerateContentConfig(response_mime_type="application/json"),
    )
    return json.loads(response.text)
