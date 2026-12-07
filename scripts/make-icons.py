from PIL import Image, ImageDraw, ImageFont, ImageOps
from pathlib import Path

# Build the launcher icon from the existing photo of Eir and her handler.
source = Image.open("assets/eir-with-handler.jpg").convert("RGB")
w, h = source.size
side = min(w, h)
left = max(0, min(w - side, (w - side) // 2))
top = max(0, min(h - side, (h - side) // 2))
photo = source.crop((left, top, left + side, top + side))
photo = ImageOps.fit(photo, (512, 512), method=Image.Resampling.LANCZOS)

# Warm forest-green frame and rounded icon silhouette.
canvas = Image.new("RGBA", (512, 512), (31, 59, 49, 255))
mask = Image.new("L", (512, 512), 0)
ImageDraw.Draw(mask).rounded_rectangle((8, 8, 504, 504), radius=112, fill=255)
canvas.alpha_composite(photo.convert("RGBA"), (0, 0))

# Dark translucent footer keeps the app name readable at launcher size.
footer = Image.new("RGBA", (512, 180), (24, 48, 41, 0))
pixels = footer.load()
for y in range(180):
    alpha = int(205 * (y / 179) ** 0.72)
    for x in range(512):
        pixels[x, y] = (24, 48, 41, alpha)
canvas.alpha_composite(footer, (0, 332))

draw = ImageDraw.Draw(canvas)
font_path = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
font_main = ImageFont.truetype(font_path, 43)
font_sub = ImageFont.truetype(font_path, 28)
main = "Eirs"
sub = "treningslogg"
for text, font, y in ((main, font_main, 365), (sub, font_sub, 423)):
    box = draw.textbbox((0, 0), text, font=font, stroke_width=0)
    x = (512 - (box[2] - box[0])) // 2
    draw.text((x, y), text, font=font, fill=(255, 245, 218, 255))

# A fine warm border gives the icon a finished edge.
draw.rounded_rectangle((8, 8, 504, 504), radius=112, outline=(239, 210, 155, 255), width=8)
canvas.putalpha(mask)

Path("icons").mkdir(exist_ok=True)
canvas.convert("RGB").save("icons/eir-512.png", format="PNG", optimize=True)
canvas.resize((192, 192), Image.Resampling.LANCZOS).save(
    "icons/eir-192.png", format="PNG", optimize=True
)
