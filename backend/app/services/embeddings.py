"""
CLIP embedding + zero-shot classification wrapper.

Uses the pretrained openai/clip-vit-base-patch32 checkpoint via Hugging Face
`transformers` — no training required. The model is lazy-loaded on first use
so the API still boots fine even if the ML dependencies aren't installed yet
(see `is_available()` and the fallbacks in `ml_service.py`).

First run downloads the model weights from Hugging Face, so the machine
running this needs normal internet access at that point.
"""

import functools

_MODEL_NAME = "openai/clip-vit-base-patch32"

AESTHETIC_LABELS = ["dark feminine", "minimalist", "y2k", "vintage", "streetwear"]
SILHOUETTE_LABELS = [
    "fitted blazer with sharp shoulders",
    "bias-cut slip dress",
    "wide-leg trouser",
    "cropped cardigan",
    "oversized denim jacket",
    "pleated midi skirt",
]
MATERIAL_LABELS = ["silk", "brushed wool", "leather", "ribbed knit", "denim", "satin"]


@functools.lru_cache(maxsize=1)
def is_available() -> bool:
    try:
        import torch  # noqa: F401
        import transformers  # noqa: F401
        return True
    except ImportError:
        return False


@functools.lru_cache(maxsize=1)
def _load_model():
    from transformers import CLIPModel, CLIPProcessor

    model = CLIPModel.from_pretrained(_MODEL_NAME)
    processor = CLIPProcessor.from_pretrained(_MODEL_NAME)
    model.eval()
    return model, processor


def encode_image(image_path: str):
    """Returns a unit-normalised embedding vector (numpy array) for one image."""
    import torch
    import numpy as np
    from PIL import Image

    model, processor = _load_model()
    image = Image.open(image_path).convert("RGB")
    inputs = processor(images=image, return_tensors="pt")

    with torch.no_grad():
        features = model.get_image_features(**inputs)
    features = features / features.norm(dim=-1, keepdim=True)
    return features.squeeze(0).numpy().astype(np.float32)


def zero_shot_classify(image_embedding, labels: list[str], top_k: int = 2):
    """Ranks `labels` against a pre-computed image embedding using CLIP text features."""
    import torch
    import numpy as np

    model, processor = _load_model()
    text_inputs = processor(text=labels, return_tensors="pt", padding=True)

    with torch.no_grad():
        text_features = model.get_text_features(**text_inputs)
    text_features = text_features / text_features.norm(dim=-1, keepdim=True)

    sims = text_features.numpy() @ np.asarray(image_embedding)
    order = np.argsort(-sims)[:top_k]
    return [(labels[i], float(sims[i])) for i in order]
