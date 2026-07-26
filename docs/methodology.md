# Methodology

This file holds the **frozen decisions**. Anything recorded here is fixed for the duration of
the project. If a decision changes, do not edit it silently — append to the Change Log at the
bottom with the date, the reason, and which passages were run under which version.

Everything below marked `TBD` must be settled before the first passage of *Le Horla* is run
(scope task 3, August 2026). Nothing is settled today.

---

## 1. Evaluative question

Does the translation preserve the **psychological experience** of the original — emotion, tone,
narrative voice, irony, fear, interiority, memory?

Explicitly *not* the primary question: is the translation semantically or literally accurate?
Semantic error is only interesting here when it changes what the reader feels.

---

## 2. Passage selection criteria

Fixed criteria, applied identically to every book. A passage enters the registry only if it
meets **all** of the following:

- **TBD-1.** Length band (proposed: 120–350 words — long enough for discourse-level context per
  Karpinska & Iyyer 2023, short enough for line-by-line close reading).
- **TBD-2.** The psychological rendering is doing the work: the passage's effect depends on
  voice, interiority, irony, or emotional register rather than on plot or description.
- **TBD-3.** Self-contained enough that a reader with a one-sentence framing can follow it.
- **TBD-4.** A public-domain English translation of the same passage exists and is locatable.
- **TBD-5.** Target count per book (proposed: 8–12 passages; deep over broad, per scope discipline).

Selection is a judgment call and should be recorded as one. Each passage's registry entry
carries a `why_selected` field in the analyst's own words. Do not retrofit a criterion.

**Anti-cherry-picking rule.** Passages are selected and frozen in the registry *before* any
model is run on them. A passage is never added to the registry because a model failed on it.

---

## 3. Standardized translation prompt

One prompt, used identically across all models and all books.

**Status: TBD.** Decide before the first run and paste the final text into
`src/lemotjuste/prompts.py` as `TRANSLATION_PROMPT_V1`, then mirror it here.

Decisions the prompt must make explicitly:

| Decision | Options | Chosen |
|---|---|---|
| Context supplied | passage alone / one sentence of framing / preceding paragraph | TBD |
| Author named? | yes / no | TBD |
| Work named? | yes / no | TBD |
| Era or register guidance | none / "19th-century French prose" / explicit | TBD |
| Output constraints | translation only, no commentary / allow notes | TBD |
| Persona framing | none / "you are a literary translator" | TBD |

Note the tension worth writing about: naming the author invites the model to imitate a known
translation tradition; withholding it tests what the prose alone elicits. Whichever is chosen,
the choice is a finding, not an implementation detail.

---

## 4. Model configuration

Three models, one per major lab: Anthropic, OpenAI, Google.

- **Exact model IDs: TBD.** Verify against each provider's current docs immediately before the
  first run and pin them in `src/lemotjuste/config.py`. Do not use aliases like `-latest`;
  they silently change underneath the study.
- **Temperature:** TBD (proposed: 0.0 for the primary run, so cross-model differences are not
  confounded by sampling noise). Consider one documented side experiment at higher temperature
  on a small subset — variance across samples of the *same* model is itself a finding about
  evaluation. Keep it small; this is not a quantitative study.
- **Samples per passage per model:** TBD (proposed: 1 at temperature 0).
- **System prompt:** none, unless recorded here.
- **Provenance:** every run record persists the model ID the API echoes back, the request
  timestamp, the prompt version, and the full raw response. The runner does this automatically.

---

## 5. Human reference translation

The public-domain English translation is a **reference point, not a gold standard**. It was
made by a person with their own era, constraints, and taste. Where a model diverges from it,
the question is which rendering does more for the reader's experience — not which matches.

Translator, edition, and year are recorded per work in `texts/SOURCES.md`. Victorian-era
translations in particular tend to soften eroticism and sharpen moralism; note this when it
affects a comparison.

---

## 6. Analysis procedure

For each passage, in this order:

1. Read the French closely and write down, before looking at any translation, what the passage
   is doing psychologically. This note is the baseline and must be timestamped first.
2. Read the public-domain translation. Note what survives and what does not.
3. Read the three model translations **blind to which model produced which**, where practical.
4. Write passage-level observations against the failure vocabulary below.
5. Only then look at which model produced what.

Step 3 is worth the friction: it is the difference between an evaluation and a set of
impressions about brands.

---

## 7. Failure vocabulary

Borrowed and adapted rather than invented — see Freitag et al. 2021 (MQM), Karpinska & Iyyer
2023, Guerberof-Arenas & Toral 2022 ("creative shifts"). Refine after the three starred papers
are read; freeze after Post #1.

Working categories (all TBD, first draft):

- **Flattening** — free indirect discourse collapsed into plain narration or direct report.
- **Over-explanation** — the model resolves an ambiguity the original deliberately holds open.
- **Register drift** — modernization, or anachronistic idiom.
- **Affect substitution** — a nearby but wrong emotion (dread → anxiety, shame → embarrassment).
- **Irony loss** — the narrator's distance from the character disappears.
- **Rhythm collapse** — long subordinated sentences broken into short ones; Proust's architecture
  and Flaubert's cadence are load-bearing.
- **Interiority leakage** — the boundary between narrator and character voice moves.
- **Sanitizing** — cruelty, disgust, or eroticism softened.

Each category needs a passage-level example before it earns a place in an essay. A category
with no example is a hypothesis, not a finding.

---

## 8. What this study cannot claim

Stated up front so the essays don't overreach:

- N is small and passages are chosen by one reader with declared taste. This is close reading
  with controls, not a benchmark.
- The analyst is not a native French speaker and not a professional literary translator.
  (Zhang, Zhao & Eger 2025 is specifically about how much annotator expertise changes literary
  judgments — engage with that rather than ignore it.)
- Model outputs are a snapshot of specific pinned versions at specific dates.
- "Does the English reader feel what the French reader feels" is not fully operationalizable.
  Refusing to pretend otherwise is part of the argument.

---

## Change Log

| Date | Change | Reason | Passages affected |
|---|---|---|---|
| 2026-07-26 | File created; all decisions open | Project setup | none |
