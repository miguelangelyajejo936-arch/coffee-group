import sys
from PIL import Image, ImageOps
import numpy as np

def make_transparent_and_crop(input_path, output_path):
    print(f"Processing {input_path}...")
    try:
        img = Image.open(input_path).convert("RGBA")
        datas = img.getdata()

        newData = []
        for item in datas:
            # Check if pixel is dark (close to black)
            # You can adjust the threshold if needed
            if item[0] < 30 and item[1] < 30 and item[2] < 30:
                # Make it completely transparent, preserving RGB if we want or just (0,0,0,0)
                newData.append((0, 0, 0, 0))
            else:
                newData.append(item)

        img.putdata(newData)
        
        # Crop the transparent borders
        # Getbbox returns the bounding box of the non-zero regions in the image.
        bbox = img.getbbox()
        if bbox:
            img = img.crop(bbox)
        
        img.save(output_path, "PNG")
        print(f"Saved optimized transparent image to {output_path}")
    except Exception as e:
        print(f"Error processing image: {e}")

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Usage: python process_logo.py <input> <output>")
    else:
        make_transparent_and_crop(sys.argv[1], sys.argv[2])
