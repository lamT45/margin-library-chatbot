"""Embed the trained model in a standalone browser demo."""
from pathlib import Path

root = Path(__file__).resolve().parent
template = (root / "template.html").read_text(encoding="utf-8")
model = (root / "model.json").read_text(encoding="utf-8").replace("<", "\\u003c")
(root / "demo.html").write_text(template.replace("MODEL_PLACEHOLDER", model), encoding="utf-8")
