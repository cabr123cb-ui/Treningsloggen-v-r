from PIL import Image, ImageOps, ImageDraw, ImageFile
ImageFile.LOAD_TRUNCATED_IMAGES = True
from pathlib import Path

source = Image.open("assets/eirs-treningslogg.jpg").convert("RGB")
# Keep the real photo of the handler and Eir together; do not substitute artwork.
photo = ImageOps.fit(source, (512, 384), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))
canvas = Image.new("RGB", (512, 512), "#f4e6e9")
canvas.paste(photo, (0, 64))
draw = ImageDraw.Draw(canvas)
draw.rounded_rectangle((5, 5, 506, 506), radius=54, outline="#9acfc2", width=10)
Path("icons").mkdir(exist_ok=True)
canvas.save("icons/eir-512.png", format="PNG", optimize=True)
canvas.resize((192, 192), Image.Resampling.LANCZOS).save("icons/eir-192.png", format="PNG", optimize=True)
