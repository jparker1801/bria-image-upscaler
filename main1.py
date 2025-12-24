# -------------------------------------------------------------------------
# 0. This file calls the Bria API for increase resolution. 
# -------------------------------------------------------------------------

from dotenv import load_dotenv
import os
from image_to_base64 import image_to_base64
from increase_resolution_folder import increase_resolution_function
from compare_pixels import compare_pixel_counts

# --------------------------------------------------------------------------------------------------
# Start Main Script
# --------------------------------------------------------------------------------------------------

load_dotenv()
api_key = os.getenv("BRIA_API_KEY")

# Base name for your files: milka1.png, milka2.png, ...
base_name = "Image"

# Directory where your input images are stored, e.g. ./images/milka10.png
project_dir = os.path.dirname(os.path.abspath(__file__))
images_dir = os.path.join(project_dir, "images")

# --------------------------------------------------------------------------------------------------
# Process multiple images (descending from start_index to end_index)
# --------------------------------------------------------------------------------------------------

start_index = 2   # example: start from milka10.png
end_index = 1      # go down to milka1.png

for i in range(start_index, end_index - 1, -1):
    input_path = os.path.join(images_dir, f"{base_name}{i}.png")

    if not os.path.exists(input_path):
        next_i = i - 1
        print(f"{base_name}{i}.png was not found, moving to {base_name}{next_i}.png")
        continue

    base64_string = image_to_base64(input_path)

    # Output file must always be "Milka+i.png" (capital M), using same index as input
    output_filename = f"{base_name.capitalize()}{i}.png"
    result = increase_resolution_function(base64_string, output_filename)

    if result and "save_path_resolution" in result: 
        output_path = result["save_path_resolution"]

        if os.path.exists(output_path):
            compare_pixel_counts(input_path, output_path)
        else:
            print(f"Error: {output_filename} was not found.")

