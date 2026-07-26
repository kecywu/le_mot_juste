"""Passage registry: load and validate passages.yaml for a book."""

from __future__ import annotations

from pathlib import Path

import yaml
from pydantic import BaseModel, Field

from .config import PASSAGES


class Passage(BaseModel):
    id: str  # e.g. "horla-03"
    work: str  # e.g. "Le Horla"
    locator: str  # diary date, chapter, or page — however the work is navigated
    french: str  # the source text, verbatim
    reference_en: str = ""  # public-domain human translation of the same passage
    why_selected: str = Field(..., min_length=20)  # in your own words, before any model ran
    selected_on: str  # ISO date — must precede any run, per methodology §2


class Book(BaseModel):
    slug: str
    passages: list[Passage]


def load(book_slug: str) -> Book:
    path = PASSAGES / book_slug / "passages.yaml"
    data = yaml.safe_load(Path(path).read_text(encoding="utf-8"))
    return Book(**data)
