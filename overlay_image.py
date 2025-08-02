from PIL import Image

# Load the overlay image (e.g. logo or smaller image)
overlay = Image.open("spoof_cs_bg.jpeg")

# Create a white background image (e.g. 800x800)
background = Image.new("RGB", (1800, 650), "white")

# Coordinates to paste (e.g. center the overlay)
x = (background.width - overlay.width) // 2
y = (background.height - overlay.height) // 2

# Paste the overlay image on the white background
background.paste(overlay, (x, y), overlay if overlay.mode == 'RGBA' else None)

# Save or show the result
background.save("combined.jpeg")
