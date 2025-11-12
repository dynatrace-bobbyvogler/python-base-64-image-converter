import base64
from PIL import Image

# Input and output file paths
input_file = "image.png"
output_file = input_file.rsplit('.', 1)[0] + "_base64.txt"

# Open image and strip metadata
img = Image.open(input_file)
data = img.tobytes()  # Raw pixel data (keeps quality)
img.save(input_file, format=img.format)  # Re-save without extra metadata

# Read the cleaned image in binary mode
with open(input_file, "rb") as img_file:
    img_data = img_file.read()

# Encode to Base64
base64_str = base64.b64encode(img_data).decode('utf-8')

# Prepare Markdown format
markdown_format = f"![](data:image/{img.format.lower()};base64,{base64_str})"

# Write to output file
with open(output_file, "w") as out_file:
    out_file.write(markdown_format)

