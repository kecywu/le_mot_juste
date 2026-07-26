"""Command line entry point: `lmj run <book>` and `lmj render <book>`."""

from __future__ import annotations

import json
from datetime import UTC, datetime
from pathlib import Path

import typer
from dotenv import load_dotenv
from rich.console import Console

from . import prompts
from .config import ANALYSIS, MODELS, PASSAGES, TEMPERATURE
from .providers import complete
from .registry import load

app = typer.Typer(add_completion=False, help="Le Mot Juste")
console = Console()


@app.command()
def run(book: str, passage: str = typer.Option("", help="Run one passage id only")) -> None:
    """Translate registry passages with every pinned model; write one JSON record per run."""
    load_dotenv()
    b = load(book)
    out_dir = PASSAGES / book / "runs"
    out_dir.mkdir(parents=True, exist_ok=True)

    for p in b.passages:
        if passage and p.id != passage:
            continue
        for spec in MODELS.values():
            stamp = datetime.now(UTC).strftime("%Y%m%dT%H%M%SZ")
            dest = out_dir / f"{p.id}.{spec.key}.{prompts.PROMPT_VERSION}.{stamp}.json"
            if any(out_dir.glob(f"{p.id}.{spec.key}.{prompts.PROMPT_VERSION}.*.json")):
                console.print(f"[dim]skip {p.id} / {spec.key} (already run)[/dim]")
                continue
            c = complete(spec, prompts.build(p.french))
            dest.write_text(
                json.dumps(
                    {
                        "passage_id": p.id,
                        "work": p.work,
                        "model_key": spec.key,
                        "model_requested": spec.model_id,
                        "model_reported": c.reported_model,
                        "prompt_version": prompts.PROMPT_VERSION,
                        "temperature": TEMPERATURE,
                        "run_at": stamp,
                        "translation": c.text,
                        "raw": c.raw,
                    },
                    indent=2,
                    ensure_ascii=False,
                    default=str,
                ),
                encoding="utf-8",
            )
            console.print(f"[green]ok[/green] {p.id} / {spec.key}")


@app.command()
def render(book: str) -> None:
    """Build the side-by-side comparison markdown from the registry and run records."""
    b = load(book)
    runs: dict[tuple[str, str], dict] = {}
    for f in sorted((PASSAGES / book / "runs").glob("*.json")):
        d = json.loads(f.read_text(encoding="utf-8"))
        runs[(d["passage_id"], d["model_key"])] = d

    lines: list[str] = [f"# {book} — passage comparisons", ""]
    for p in b.passages:
        lines += [f"## {p.id} — {p.locator}", "", f"*Why selected:* {p.why_selected}", ""]
        lines += ["### French", "", p.french, ""]
        if p.reference_en:
            lines += ["### Public-domain translation", "", p.reference_en, ""]
        for key in MODELS:
            d = runs.get((p.id, key))
            body = d["translation"] if d else "_not yet run_"
            label = f"{key} ({d['model_reported']})" if d else key
            lines += [f"### {label}", "", body, ""]
        lines += ["### Observations", "", "_TBD_", "", "---", ""]

    dest: Path = ANALYSIS / book / "comparisons.md"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dest.write_text("\n".join(lines), encoding="utf-8")
    console.print(f"[green]wrote[/green] {dest}")


if __name__ == "__main__":
    app()
