import io
import streamlit as st
from PIL import Image, ImageOps

from captions import generate_captions
from meme import add_caption

st.set_page_config(page_title="AI Meme Generator", page_icon="😂")
st.title("😂 AI Meme Generator")

# 1. Upload
uploaded = st.file_uploader("Upload an image", type=["jpg", "jpeg", "png", "webp"])

if uploaded:
    image = ImageOps.exif_transpose(Image.open(uploaded))  # fixes phone photo rotation
    st.image(image, caption="Your image", use_container_width=True)

    # 2-3. AI analyses image and generates captions
    style = st.selectbox(
        "Humor style",
        ["Relatable", "Sarcastic", "Wholesome", "Dark humor", "Absurd", "Desi-relatable","Engineering-student-relatable"],
    )

    if st.button("Generate captions"):
        with st.spinner("Thinking of something funny..."):
            try:
                st.session_state["captions"] = generate_captions(image, style)
            except Exception as e:
                st.error(f"Caption generation failed: {e}")

    # 4. Pick a caption
    if "captions" in st.session_state:
        choice = st.radio("Pick your favourite caption:", st.session_state["captions"])
        custom = st.text_input("...or write your own (optional)")
        position = st.selectbox("Text position", ["bottom", "top"])
        final_caption = custom if custom.strip() else choice

        # 5. Python adds text to image
        if st.button("Generate meme"):
            meme = add_caption(image, final_caption, position)
            st.image(meme, use_container_width=True)

            # 6. Download
            buf = io.BytesIO()
            meme.save(buf, format="PNG")
            st.download_button("Download meme", buf.getvalue(),
                               file_name="meme.png", mime="image/png")