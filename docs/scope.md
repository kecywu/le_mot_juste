# Le Mot Juste — Plan (v3)

## Focus Statement

The project's evaluative lens is **psychological description**: does the translation correctly capture the emotions and tone of the original? Not "is this translation accurate?" but "does the English reader feel what the French reader feels?"

---

## Reading Sequence

1. **Maupassant — *Le Horla* + *L'Auberge*** (~70 pages). Isolation-driven madness told twice: first-person diary vs. third-person observation. One post covering both — how do models translate fear in each narrative mode?
2. **Flaubert — *Madame Bovary*** (~350 pages). Free indirect discourse and irony.
3. **Stendhal — *Le Rouge et le Noir*** (~500 pages). Analytical psychological voice; Julien's interior monologues.
4. **Proust — *Du côté de chez Swann*** (~450 pages, Combray section in scope; rest is upside). Sentence architecture and layered memory.

---

## Task Sequence (repeat per book)

1. **Download the texts** — French original and public domain English translation from Project Gutenberg, plain text.
2. **Read the 3 starred papers** (once, before the first book) — Zhang, Zhao & Eger (NAACL 2025); Karpinska & Iyyer (WMT 2023); Thai et al. (EMNLP 2022). They define the landscape the blog enters and prevent reinventing published taxonomies.
3. **Come up with a standardized prompt** — one fixed translation prompt used identically across Claude, ChatGPT, and Gemini for every passage, so comparisons are apples-to-apples across models and across books. Decide once: how much context to include (the passage alone vs. a sentence of framing), whether to name the author, output constraints. Document the final prompt in the notes file and don't change it mid-project without noting the change.
4. **Run passages through the LLMs** — read the book, mark passages where the psychological rendering is doing heavy lifting, run each marked passage through all three models with the standardized prompt, and record everything in the running notes document: French / Gutenberg translation / three LLM translations / observations.

Then write the post when there's something worth saying.

---

## Timeline

| Month | Reading | Deliverable |
|---|---|---|
| **Aug 2026** | *Le Horla* + *L'Auberge* (~70 pages) | Setup (tasks 1–3) + Post #1 (Terror: madness in first vs. third person) end of Aug |
| **Sep–Oct 2026** | *Madame Bovary* (~350 pages) | Post #2 (free indirect discourse & Flaubert's irony) early Nov |
| **Nov–Dec 2026** | *Le Rouge et le Noir* (~500 pages) | Post #3 (Stendhal's analytical voice) early Jan |
| **Jan 2027** | *Du côté de chez Swann* — Combray section | Proust material collected; Posts #4–5 optional, Feb–Mar 2027 |

**Minimum goal (3 posts) locks in by early January 2027.** Proust is upside; posts landing Feb–Mar 2027 coincide with interview season as fresh artifacts.

---

## Reading List: LLM Evaluation for (Literary) Translation, 2020–2025

Starred items are the closest neighbors to this project — read those first (task 2 above).

### Directly on literary MT evaluation

1. ★ **Zhang, Zhao & Eger (2025). "How Good Are LLMs for Literary Translation, Really? Literary Translation Evaluation with Humans and LLMs."** NAACL 2025. Builds LITEVAL-CORPUS with expert annotations; shows standard evaluation schemes and non-expert judges systematically misjudge literary translation quality. The closest published work to this project — position the blog relative to it.

2. ★ **Karpinska & Iyyer (2023). "Large Language Models Effectively Leverage Document-Level Context for Literary Translation, but Critical Errors Persist."** WMT 2023. Paragraph-level translation beats sentence-level, but critical errors (tone, register, discourse) persist. The failure taxonomy is a direct model for blog post structure.

3. ★ **Thai et al. (2022). "Exploring Document-Level Literary Machine Translation with Parallel Paragraphs from World Literature."** EMNLP 2022. The Par3 dataset — paragraph-aligned public domain novels with multiple human translations. The academic twin of the three-column template.

4. **Zhang et al. (2025). "LiTransProQA: An LLM-based Literary Translation Evaluation Metric with Professional Question Answering."** EMNLP 2025. QA-based metric built on professional translators' criteria — targets tone, style, cultural nuance that semantic-equivalence metrics miss. Useful for the capstone framework post.

5. **Wang et al. (2023, 2024). "Findings of the WMT Shared Task on Discourse-Level Literary Translation."** WMT 2023/2024. Community benchmark for novel translation; the human evaluation criteria (general quality vs. discourse-aware quality) are a useful template for structuring judgments.

6. **Guerberof-Arenas & Toral (2022). "Creativity in Translation: Machine Translation as a Constraint for Literary Texts."** Translation Spaces. Professional translators produce more creative output than post-edited MT; defines "creative shifts" — useful vocabulary for describing what LLM translations lack.

### General MT evaluation — the metric landscape

7. **Rei et al. (2020). "COMET: A Neural Framework for MT Evaluation."** EMNLP 2020. The learned-metric standard. Know what it measures and why literary quality escapes it.

8. **Freitag et al. (2021). "Experts, Errors, and Context: A Large-Scale Study of Human Evaluation for Machine Translation."** TACL. Establishes MQM with expert annotators; shows crowd judgments diverge from experts. The MQM error taxonomy is a vocabulary worth borrowing.

9. **Kocmi & Federmann (2023). "Large Language Models Are State-of-the-Art Evaluators of Translation Quality."** EAMT 2023 (GEMBA). GPT-4 as zero-shot translation judge. The blog uses LLMs as translators; this work uses them as judges — the tension between the two roles is worth a paragraph.

10. **Guerreiro et al. (2024). "xCOMET: Transparent Machine Translation Evaluation through Fine-grained Error Detection."** TACL. Error spans, not just scores — where automatic evaluation is heading, still limited for literary registers.

### LLM-as-judge — broader context

11. **Zheng et al. (2023). "Judging LLM-as-a-Judge with MT-Bench and Chatbot Arena."** NeurIPS 2023. The canonical LLM-as-judge paper: position bias, verbosity bias, self-enhancement bias. Knowing when automated judgment fails is exactly the evaluation-mindset signal for hiring managers.

### How to use this list

- Task 2 = the three starred papers, once, before Post #1.
- Cite selectively — one or two references per post signals scholarly awareness without turning posts into lit reviews.
- The optional capstone post (Feb–Mar 2027) is where the metric papers (COMET, MQM, GEMBA, xCOMET) earn their place: what automatic evaluation measures, what it misses, what six months of close reading found.
