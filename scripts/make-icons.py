from PIL import Image, ImageFile
from pathlib import Path

ImageFile.LOAD_TRUNCATED_IMAGES = True
source = Image.open("assets/eirs-treningslogg.jpg").convert("RGB")

# The supplied reference is a screenshot of the chosen illustration.
# Crop out the phone's volume/share overlays on the right, keeping the same
# woman-and-Eir artwork and visible title. No replacement artwork is used.
source = source.crop((0, 35, 560, 595))
icon = source.resize((512, 512), Image.Resampling.LANCZOS)

Path("icons").mkdir(exist_ok=True)
icon.save("icons/eir-512.png", format="PNG", optimize=True)
icon.resize((192, 192), Image.Resampling.LANCZOS).save(
    "icons/eir-192.png", format="PNG", optimize=True
)
