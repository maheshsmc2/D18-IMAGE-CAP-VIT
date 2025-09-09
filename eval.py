# eval.py - Evaluation harness for Image Caption Generator

from PIL import Image
from model import generate_caption

def evaluate_sample(image_path, expected_keywords):
    image = Image.open(image_path)
    caption = generate_caption(image)
    score = sum(1 for kw in expected_keywords if kw.lower() in caption.lower())
    return caption, score, len(expected_keywords)

if __name__ == "__main__":
    # Example usage
    sample = "docs/screenshot.png"  # placeholder example
    expected = ["image", "caption"]
    caption, score, total = evaluate_sample(sample, expected)
    print(f"Caption: {caption}")
    print(f"Score: {score}/{total}")
