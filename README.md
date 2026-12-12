# 😂 AI Meme Generator

Upload an image, let AI suggest funny captions in the humor style you choose, and download the finished meme.

**Live demo:** TODO_add_your_streamlit_link_after_deploying

![App screenshot](screenshot.png)

## How it works

1. Upload an image
2. Pick a humor style (Relatable, Sarcastic, Wholesome, Dark humor, Absurd, Desi-relatable)
3. A multimodal LLM (Google Gemini) analyses the image and returns 5 captions
4. Pick a caption, or write your own
5. Pillow draws the text onto the image
6. Download the meme as a PNG

## Tech stack

- **Python**
- **Streamlit** for the web interface
- **Google Gemini API** (`google-genai`) for image understanding and caption generation
- **Pillow** for rendering text onto images

## Project structure

```
app.py            # Streamlit UI and app flow
captions.py       # Gemini API call, prompt building, retry logic
meme.py           # Text wrapping and drawing on images
requirements.txt  # Dependencies
```

## Run it locally

```bash
git clone https://github.com/YOUR_USERNAME/ai-meme-generator.git
cd ai-meme-generator
python -m venv venv
venv\Scripts\activate        # Windows
pip install -r requirements.txt
```

Create a `.env` file with your free key from Google AI Studio:

```
GEMINI_API_KEY=your_key_here
```

Then run:

```bash
streamlit run app.py
```

## Challenges and what I learned

- **Retired model:** the API returned a 404 because the model I started with was no longer available to new users. I learned to read API errors carefully and keep the model name in one variable.
- **API overload (503):** I added retry with exponential backoff so temporary server spikes don't break the app.
- **Streamlit reruns the whole script on every click:** I used `st.session_state` to keep generated captions between interactions.
- **Text that fits any image:** I wrote a word-wrapping function and scaled the font size with the image width.
- **Secrets:** the API key lives in `.env` locally and in Streamlit secrets when deployed, and never in the repo.

## Future improvements

- Top and bottom text meme format
- Meme templates
- Usage limits per session