# -------------------------------------------------------------------------
# 0. This file is only for testing two images. It does not call Bria API. 
# -------------------------------------------------------------------------

import os
from compare_pixels import compare_pixel_counts

# -------------------------------------------------------------------------
# 1. SETUP - Exact Folder Names
# -------------------------------------------------------------------------
base_name = "Image"
project_dir = os.path.dirname(os.path.abspath(__file__))

# Folder names must match your sidebar exactly
input_folder_name = "images"
output_folder_name = "image_resolution_increased"

images_dir = os.path.join(project_dir, input_folder_name)
output_dir = os.path.join(project_dir, output_folder_name)

# -------------------------------------------------------------------------
# 2. DIRECTORY AUDIT (Troubleshooting)
# -------------------------------------------------------------------------
print(f"--- Directory Audit ---")
print(f"Script Location: {project_dir}")

if not os.path.exists(images_dir):
    print(f"ERROR: Cannot find input folder at: {images_dir}")
else:
    print(f"Found Input Folder. Contains {len(os.listdir(images_dir))} files.")

if not os.path.exists(output_dir):
    print(f"ERROR: Cannot find output folder at: {output_dir}")
else:
    print(f"Found Output Folder. Contains {len(os.listdir(output_dir))} files.")
print(f"-----------------------\n")

# -------------------------------------------------------------------------
# 3. COMPARISON LOOP
# -------------------------------------------------------------------------

start_index = 50
end_index = 1

for i in range(start_index, end_index - 1, -1):
    # Both folders use 'ChipsX.png'
    filename = f"{base_name}{i}.png"
    
    input_path = os.path.join(images_dir, filename)
    output_path = os.path.join(output_dir, filename)

    if os.path.exists(input_path) and os.path.exists(output_path):
        print(f"MATCH FOUND: {filename}")
        compare_pixel_counts(input_path, output_path)
    else:
        # Only print if at least one version of the file exists to avoid spamming 1-50
        if os.path.exists(input_path) or os.path.exists(output_path):
            if not os.path.exists(input_path):
                print(f"[-] Missing from 'images': {filename}")
            if not os.path.exists(output_path):
                print(f"[-] Missing from 'increased': {filename}")

print("Tool finished.")