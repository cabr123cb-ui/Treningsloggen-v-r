from PIL import Image, ImageOps, ImageFile
from pathlib import Path

ImageFile.LOAD_TRUNCATED_IMAGES = True
source = Image.open("assets/eirs-treningslogg.jpg").convert("RGB")

# The source file is a 256x256 crop of the user's chosen illustration.
# Remove the right-side Android volume/share overlay before making the icon.
source = source.crop((0, 0, 205, 256))
icon = ImageOps.fit(source, (512, 512), method=Image.Resampling.LANCZOS, centering=(0.5, 0.5))

Path("icons").mkdir(exist_ok=True)
icon.save("icons/eir-512.png", format="PNG", optimize=True)
icon.resize((192, 192), Image.Resampling.LANCZOS).save(
    "icons/eir-192.png", format="PNG", optimize=True
)
