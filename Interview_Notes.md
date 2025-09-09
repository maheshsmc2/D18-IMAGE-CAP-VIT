# Interview Notes (Day 18 - Image Caption Generator)

- **Architecture**: Vision Transformer (ViT) as encoder + GPT2 as decoder.
- **Wrapper**: Hugging Face `VisionEncoderDecoderModel` integrates both.
- **Beam Search**: Provides better captions vs greedy decoding.
- **Applications**: Accessibility (alt text), social media automation, surveillance.
- **Challenges**: Bias in captions, hallucinations, compute cost.
