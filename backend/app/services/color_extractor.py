"""
Dominant colour extraction. Pure PIL — no extra ML dependency — since colour
palettes don't need a learned model, just quantisation.
"""


def dominant_colors(image_path: str, k: int = 5) -> list[str]:
    from PIL import Image

    img = Image.open(image_path).convert("RGB")
    img.thumbnail((200, 200))
    quantized = img.quantize(colors=k, method=Image.Quantize.MEDIANCUT)
    palette = quantized.getpalette() or []

    counts = sorted(quantized.getcolors() or [], reverse=True)
    hexes = []
    for _, idx in counts[:k]:
        r, g, b = palette[idx * 3 : idx * 3 + 3]
        hexes.append(f"#{r:02X}{g:02X}{b:02X}")
    return hexes
