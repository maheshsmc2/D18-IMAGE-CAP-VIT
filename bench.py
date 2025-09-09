# bench.py - Benchmarking for Image Caption Generator

import time
from PIL import Image
from model import generate_caption

def benchmark(image_path, runs=3):
    image = Image.open(image_path)
    times = []
    for _ in range(runs):
        start = time.time()
        _ = generate_caption(image)
        times.append(time.time() - start)
    avg_time = sum(times) / len(times)
    return avg_time, times

if __name__ == "__main__":
    sample = "docs/screenshot.png"  # placeholder example
    avg, times = benchmark(sample)
    print(f"Average inference time over {len(times)} runs: {avg:.3f}s")
    print("All runs:", times)
