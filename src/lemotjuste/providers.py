"""Thin, uniform wrappers over the three provider SDKs.

Deliberately minimal: send a prompt, get text back, report the model ID the API echoes.
No retry frameworks, no caching layers, no abstraction beyond what three calls need.

These call signatures are written from the current SDK surfaces and should be smoke-tested
once against each provider before the first real run.
"""

from __future__ import annotations

from dataclasses import dataclass

from .config import MAX_OUTPUT_TOKENS, TEMPERATURE, ModelSpec, require_pinned


@dataclass
class Completion:
    text: str
    reported_model: str  # what the API says it used — may differ from what was requested
    raw: dict


def _anthropic(spec: ModelSpec, prompt: str) -> Completion:
    import anthropic

    client = anthropic.Anthropic()
    resp = client.messages.create(
        model=spec.model_id,
        max_tokens=MAX_OUTPUT_TOKENS,
        temperature=TEMPERATURE,
        messages=[{"role": "user", "content": prompt}],
    )
    text = "".join(b.text for b in resp.content if b.type == "text")
    return Completion(text, resp.model, resp.model_dump())


def _openai(spec: ModelSpec, prompt: str) -> Completion:
    from openai import OpenAI

    client = OpenAI()
    resp = client.chat.completions.create(
        model=spec.model_id,
        temperature=TEMPERATURE,
        max_tokens=MAX_OUTPUT_TOKENS,
        messages=[{"role": "user", "content": prompt}],
    )
    return Completion(resp.choices[0].message.content or "", resp.model, resp.model_dump())


def _google(spec: ModelSpec, prompt: str) -> Completion:
    from google import genai
    from google.genai import types

    client = genai.Client()
    resp = client.models.generate_content(
        model=spec.model_id,
        contents=prompt,
        config=types.GenerateContentConfig(
            temperature=TEMPERATURE,
            max_output_tokens=MAX_OUTPUT_TOKENS,
        ),
    )
    raw = resp.model_dump()
    return Completion(resp.text or "", raw.get("model_version", spec.model_id), raw)


_DISPATCH = {"anthropic": _anthropic, "openai": _openai, "google": _google}


def complete(spec: ModelSpec, prompt: str) -> Completion:
    require_pinned(spec)
    return _DISPATCH[spec.provider](spec, prompt)
