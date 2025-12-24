from PIL import Image
import os

def compare_pixel_counts(input_path, output_path):
    if not os.path.exists(input_path) or not os.path.exists(output_path):
        print("Error: One of the image paths does not exist.")
        return

    # Open both images
    with Image.open(input_path) as img_in, Image.open(output_path) as img_out:
        # Get Dimensions (Width, Height)
        w_in, h_in = img_in.size
        w_out, h_out = img_out.size

        # Calculate Total Pixels
        total_in = w_in * h_in
        total_out = w_out * h_out
        
        # Calculate Multiplier
        pixel_multiplier = total_out / total_in
        linear_multiplier = w_out / w_in

        print(f"\n--- Pixel Comparison Report ---")
        print(f"Original: {w_in}x{h_in} ({total_in:,} total pixels)")
        print(f"Upscaled: {w_out}x{h_out} ({total_out:,} total pixels)")
        print(f"Linear Scale: {linear_multiplier:.1f}x")
        print(f"Total Pixel Increase: {pixel_multiplier:.1f}x more pixels")
        print(f"-------------------------------\n")

    return {
        "original_pixels": total_in,
        "upscaled_pixels": total_out,
        "multiplier": pixel_multiplier
    }