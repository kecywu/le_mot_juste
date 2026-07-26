"""Paths and pinned model configuration.

The model IDs below are PLACEHOLDERS. Before the first real run, check each provider's
current model list, pin exact versioned IDs here, and record the date in
docs/methodology.md section 4. Never use floating aliases (`-latest`, `-preview`):
they change underneath the study and silently break cross-book comparability.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
TEXTS = ROOT / "texts"
PASSAGES = ROOT / "passages"
ANALYSIS = ROOT / "analysis"
DOCS = ROOT / "docs"


@dataclass(frozen=True)
class ModelSpec:
    key: str  # short name used in filenames and tables
    provider: str  # "anthropic" | "openai" | "google"
    model_id: str  # exact, versioned
    pinned_on: str | None  # ISO date the ID was verified against provider docs


# TBD: verify and pin. `pinned_on=None` means "not yet verified — do not run".
MODELS: dict[str, ModelSpec] = {
    "claude": ModelSpec("claude", "anthropic", "TBD", None),
    "gpt": ModelSpec("gpt", "openai", "TBD", None),
    "gemini": ModelSpec("gemini", "google", "TBD", None),
}

TEMPERATURE = 0.0  # TBD — see methodology §4
MAX_OUTPUT_TOKENS = 2048


def require_pinned(spec: ModelSpec) -> ModelSpec:
    if spec.pinned_on is None or spec.model_id == "TBD":
        raise RuntimeError(
            f"Model '{spec.key}' is not pinned. Set an exact model_id and pinned_on date "
            f"in config.py, and record it in docs/methodology.md §4, before running."
        )
    return spec
