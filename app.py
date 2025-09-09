import streamlit as st
from PIL import Image
from model import generate_caption

st.title("🖼️ Image Caption Generator (ViT + GPT2)")

img_file = st.file_uploader("Upload an image", type=["jpg","png"])

if img_file:
    image = Image.open(img_file)
    st.image(image, caption="Uploaded Image", use_column_width=True)

    with st.spinner("Generating caption..."):
        caption = generate_caption(image)

    st.success(f"**Caption:** {caption}")
