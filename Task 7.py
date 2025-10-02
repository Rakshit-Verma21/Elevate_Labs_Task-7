# Elevate Labs Task 7
# Date : 02/10/2025
# Task 7:  Image Resizer Tool

import os
from PIL import Image

# Configuration
input_folder = 'input_images'       # Folder containing original images
output_folder = 'output_images'     # Folder to save resized images
target_size = (800, 600)            # Desired size (width, height)
output_format = 'JPEG'              # Desired format: 'JPEG', 'PNG', etc.

# Ensure output folder exists
os.makedirs(output_folder, exist_ok=True)

# Process each image
for filename in os.listdir(input_folder):
    if filename.lower().endswith(('.png', '.jpg', '.jpeg', '.bmp', '.gif')):
        input_path = os.path.join(input_folder, filename)
        output_path = os.path.join(output_folder, os.path.splitext(filename)[0] + '.' + output_format.lower())

        try:
            with Image.open(input_path) as img:
                img = img.convert('RGB') 
                img = img.resize(target_size, Image.ANTIALIAS)
                img.save(output_path, output_format)
                print(f"Processed: {filename} → {output_path}")
        except Exception as e:
            print(f"Failed to process {filename}: {e}")