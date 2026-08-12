"""
Sample Image Generator
======================
Generates synthetic sample input digit images into the 'sample_inputs/' folder
so the image recognition system can be tested immediately out of the box.
"""

import os
from PIL import Image, ImageDraw, ImageFont


def create_sample_digit_images(output_dir: str = "sample_inputs"):
    """
    Creates a set of clean sample digit images (0, 3, 5, 7, 8) as PNG files.
    Centering is dynamically computed using font text bbox.
    """
    os.makedirs(output_dir, exist_ok=True)
    
    digits_to_create = [0, 3, 5, 7, 8]
    created_files = []

    for digit in digits_to_create:
        img_size = (128, 128)
        image = Image.new("RGB", img_size, color="white")
        draw = ImageDraw.Draw(image)

        text = str(digit)
        
        try:
            font = ImageFont.truetype("arial.ttf", 72)
        except OSError:
            try:
                font = ImageFont.truetype("DejaVuSans.ttf", 72)
            except OSError:
                font = ImageFont.load_default()

        # Calculate bounding box to dynamically center text
        bbox = draw.textbbox((0, 0), text, font=font)
        text_width = bbox[2] - bbox[0]
        text_height = bbox[3] - bbox[1]

        x = (img_size[0] - text_width) // 2 - bbox[0]
        y = (img_size[1] - text_height) // 2 - bbox[1]

        draw.text((x, y), text, fill="black", font=font)

        file_path = os.path.join(output_dir, f"sample_digit_{digit}.png")
        image.save(file_path)
        created_files.append(file_path)
        print(f"[OK] Created sample image: '{file_path}'")

    return created_files


if __name__ == "__main__":
    print("[+] Generating sample test images...")
    files = create_sample_digit_images()
    print(f"[OK] Successfully generated {len(files)} sample images in 'sample_inputs/'")
