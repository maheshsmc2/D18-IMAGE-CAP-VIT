import torch
from transformers import VisionEncoderDecoderModel, ViTImageProcessor, AutoTokenizer

# Load pretrained model
model = VisionEncoderDecoderModel.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
feature_extractor = ViTImageProcessor.from_pretrained("nlpconnect/vit-gpt2-image-captioning")
tokenizer = AutoTokenizer.from_pretrained("nlpconnect/vit-gpt2-image-captioning")

device = "cuda" if torch.cuda.is_available() else "cpu"
model.to(device)

def generate_caption(image):
    # 1. Preprocess
    pixel_values = feature_extractor(images=image, return_tensors="pt").pixel_values.to(device)

    # 2. Generate tokens
    output_ids = model.generate(pixel_values, max_length=16, num_beams=4)

    # 3. Decode
    caption = tokenizer.decode(output_ids[0], skip_special_tokens=True)
    return caption
