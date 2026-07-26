# Le Mot Juste

Does the English reader feel what the French reader feels?

An evaluation study of how large language models render **psychological experience** in French
literary prose — emotion, narrative voice, irony, fear, interiority, memory — rather than
whether they are semantically accurate. Four works, a fixed prompt, three pinned models, a
public-domain human translation as reference point, and close reading of a small number of
passages. Output is a series of public essays.

Full plan: [`docs/scope.md`](docs/scope.md). Frozen decisions: [`docs/methodology.md`](docs/methodology.md).

**Out of scope, deliberately:** fine-tuning, LoRA/QLoRA, preference data, DPO/GRPO/RLHF,
pretraining, embeddings work not required by the analysis, large dataset construction, training
infrastructure, deployment, a translation app. The contribution is problem definition,
evaluation judgment, methodological discipline, and writing.

---

## Setup

Requires [uv](https://docs.astral.sh/uv/). Install it if needed:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Then, from the repo root:

```bash
uv sync                      # creates .venv, installs deps, writes uv.lock
cp .env.example .env         # then paste in your three API keys
uv run lmj --help            # smoke test
```

`uv sync` reads `.python-version` and will fetch Python 3.12 itself if you don't have it.
Commit `uv.lock` — it is what makes the environment reproducible a year from now.

Day-to-day: prefix commands with `uv run` (`uv run lmj render 01-le-horla`, `uv run pytest`,
`uv run ruff check .`). No need to activate the venv manually.

---

## Layout

```
docs/
  scope.md                 the plan: reading sequence, timeline, reading list
  methodology.md           FROZEN DECISIONS — prompt, passage criteria, model pins, failure vocabulary
  paper-notes/             one note per paper read
texts/
  fr/  en/                 public-domain sources, plain text
  SOURCES.md               provenance: Gutenberg ID, translator, year, download date
passages/
  01-le-horla/
    passages.yaml          the passage registry — filled BEFORE any model runs
    runs/                  one JSON per (passage x model x prompt version), raw response kept
analysis/
  01-le-horla/             comparisons.md (generated) + your written analysis
  _templates/              passage-analysis.md
essays/
  01-.../ 02-.../ 03-.../  the actual deliverables
src/lemotjuste/            small runner: config, prompts, providers, registry, cli
scripts/                   one-off utilities (Gutenberg fetch, etc.)
```

## Workflow, per book

1. Download the French text and a public-domain English translation; record provenance in
   `texts/SOURCES.md`.
2. Read the book. Mark passages where the psychological rendering is doing the work.
3. Add marked passages to `passages/<book>/passages.yaml` with `why_selected` written **before**
   any model sees them.
4. `uv run lmj run <book>` — every model, every passage, one fixed prompt.
5. `uv run lmj render <book>` — builds the side-by-side comparison file.
6. Analyze with `analysis/_templates/passage-analysis.md`, blind to model identity where practical.
7. Write the essay when there is something worth saying — not on a schedule.

## Before the first run

Three things are unset by design and must be settled once, in `docs/methodology.md`:

- the standardized prompt (§3) → paste into `src/lemotjuste/prompts.py`, freeze
- the exact pinned model IDs and temperature (§4) → paste into `src/lemotjuste/config.py`
- the passage selection criteria (§2)

The code raises rather than running against placeholders.
