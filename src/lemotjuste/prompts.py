"""The standardized translation prompt.

ONE prompt, used identically across every model and every book (scope task 3).

Freezing rule: once V1 has been used on a real passage, it is immutable. A change means a
new constant (V2), a new PROMPT_VERSION, and an entry in the docs/methodology.md change log
recording which passages ran under which version. Do not edit a version in place.
"""

from __future__ import annotations

PROMPT_VERSION = "v1-draft"  # becomes "v1" when frozen; bump on any wording change

# TBD — draft only. Settle the six decisions in docs/methodology.md §3, write the final
# wording here, set PROMPT_VERSION = "v1", then never touch it again.
TRANSLATION_PROMPT_V1 = """\
TBD — do not run against this placeholder.

Draft sketch to react against, not to use:

    Translate the following passage of nineteenth-century French prose into English.
    Render it as literary prose. Preserve the narrative voice, the emotional register,
    and the sentence architecture of the original, including its ambiguities.
    Output only the translation.

    {passage}

Open questions before freezing: name the author? supply framing context? state the era?
persona framing? See methodology §3.
"""


def build(passage_text: str) -> str:
    if "TBD" in TRANSLATION_PROMPT_V1:
        raise RuntimeError(
            "The standardized prompt is still a placeholder. Settle methodology §3 first."
        )
    return TRANSLATION_PROMPT_V1.format(passage=passage_text)
