# 🖼️ Image Caption Generator (Day 18)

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
- `docs/` → Screenshots, notes

## Example
Input: 🐱 (cat image)  
Output: "a cat sitting on a sofa"
