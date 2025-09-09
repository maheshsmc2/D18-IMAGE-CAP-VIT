---
title: Image Caption Generator (Day 18)
emoji: 🖼️
colorFrom: indigo
colorTo: blue
sdk: streamlit
sdk_version: "1.35.0"
app_file: app.py
pinned: false
---

# 🖼️ Image Caption Generator (Day 18)

[![Hugging Face Spaces](https://img.shields.io/badge/🤗-Live%20Demo-blue)](https://huggingface.co/spaces/USERNAME/SPACE_NAME)


[![Hugging Face](https://img.shields.io/badge/🤗-HuggingFace-yellow)](https://huggingface.co/spaces/USERNAME/D18-IMAGE-CAP-VIT)
[![Python](https://img.shields.io/badge/python-3.9%2B-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.35+-brightgreen)](https://streamlit.io/)

This project generates captions for images using a **Vision Transformer (ViT) + GPT2** model.

## 🚀 How it works
1. Upload an image in the Streamlit app.
2. The ViT encoder extracts image features.
3. GPT2 decoder generates a caption.
4. The app displays the caption.

## 🛠️ Setup
```bash
pip install -r requirements.txt
streamlit run app.py
```

## 📂 Files
- `app.py` → UI with Streamlit
- `model.py` → Model + inference logic
- `requirements.txt` → Dependencies
- `eval.py` → Evaluation harness
- `bench.py` → Benchmark script
- `docs/` → Screenshots, notes

## Example
Input: 🐱 (cat image)  
Output: "a cat sitting on a sofa"

## 📌 Notes
- Uses Hugging Face model: `nlpconnect/vit-gpt2-image-captioning`
- Suitable for accessibility, alt-text automation, and media tagging.

---
