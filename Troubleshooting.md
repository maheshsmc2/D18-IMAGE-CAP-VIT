# Troubleshooting

- **CUDA out of memory** → Reduce `max_length` or run on CPU.
- **Tokenizer mismatch** → Ensure encoder and decoder use the same checkpoint.
- **Slow inference** → Reduce `num_beams` or image size.
