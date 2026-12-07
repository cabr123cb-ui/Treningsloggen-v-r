from PIL import Image
from pathlib import Path

# Use the exact approved app-icon artwork supplied by the user.
source = Image.open("assets/eirs-app-icon.jpg").convert("RGB")
Path("icons").mkdir(exist_ok=True)
source.resize((512, 512), Image.Resampling.LANCZOS).save("icons/eir-512.png", format="PNG", optimize=True)
source.resize((192, 192), Image.Resampling.LANCZOS).save("icons/eir-192.png", format="PNG", optimize=True)
