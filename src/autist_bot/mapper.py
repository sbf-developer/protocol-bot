"""Neural intent mapper scaffold (Phase B — llm-viz integration).

When a trained checkpoint is available, load it here and map text → intent JSON.
Until then, this module is a no-op stub.
"""

from __future__ import annotations

from pathlib import Path

from autist_bot.protocol import ParsedMessage

CHECKPOINT_DIR = Path(__file__).resolve().parents[2] / "checkpoints"
DEFAULT_CHECKPOINT = CHECKPOINT_DIR / "intent_mapper.pt"

_model = None


def mapper_available() -> bool:
    return DEFAULT_CHECKPOINT.exists()


def _load_model() -> None:
    global _model
    if _model is not None:
        return
    if not DEFAULT_CHECKPOINT.exists():
        return
    # Phase B: load llm-viz TransformerLM + intent head
    # from llm_viz.model import TransformerLM
    # _model = torch.load(DEFAULT_CHECKPOINT, ...)
    _model = "placeholder"


def neural_parse(text: str) -> ParsedMessage | None:
    """Map text via trained model. Returns None if unavailable or low confidence."""
    if not mapper_available():
        return None
    _load_model()
    if _model is None:
        return None
    # Phase B: encode text → generate intent string → parse JSON
    return None
