"""Google Gemini API wrapper using the official `google-genai` SDK."""

from dataclasses import dataclass
import os
from typing import Any

from google import genai
from google.genai import types

DEFAULT_MODEL = "gemini-3-flash-preview"

RECOMMENDED_MODELS: tuple[str, ...] = (
    "gemini-3-flash-preview",
    "gemini-3.8-flash",
    "gemini-3-pro-preview",
)


class GeminiClientError(RuntimeError):
    """Raised when configuration or API generation fails with a user-friendly message."""


@dataclass(frozen=True)
class GenerationResult:
    """Structured response returned after a Gemini content generation call."""

    text: str
    model: str
    temperature: float
    prompt_tokens: int | None = None
    output_tokens: int | None = None
    total_tokens: int | None = None


def resolve_api_key(explicit_key: str | None = None) -> str:
    """Return a non-empty Gemini API key from the UI override or environment."""
    candidate = (explicit_key or "").strip() or os.getenv("GEMINI_API_KEY", "").strip()
    if not candidate:
        raise GeminiClientError(
            "Missing Gemini API key. Add GEMINI_API_KEY to a `.env` file or paste it in the sidebar."
        )
    return candidate


def _extract_usage(response: Any) -> tuple[int | None, int | None, int | None]:
    """Safely extract token counts if the SDK response includes `usage_metadata`."""
    usage = getattr(response, "usage_metadata", None)
    if usage is None:
        return None, None, None
    return (
        getattr(usage, "prompt_token_count", None),
        getattr(usage, "candidates_token_count", None),
        getattr(usage, "total_token_count", None),
    )


def generate_writing(
    *,
    system_instruction: str,
    user_prompt: str,
    api_key: str | None = None,
    model: str = DEFAULT_MODEL,
    temperature: float = 0.7,
    max_output_tokens: int = 1500,
    client_factory: Any = genai.Client,
) -> GenerationResult:
    """Call Gemini `generate_content` with system instructions and sampling controls."""
    resolved_key = resolve_api_key(api_key)
    chosen_model = model.strip() or DEFAULT_MODEL

    config_kwargs: dict[str, Any] = {
        "system_instruction": system_instruction,
        "temperature": temperature,
        "max_output_tokens": max_output_tokens,
    }
    # Ask Gemini for JSON mime type when the user explicitly selects Structured JSON.
    if "Return ONLY valid JSON" in system_instruction:
        config_kwargs["response_mime_type"] = "application/json"

    try:
        # Preview models (e.g. gemini-3-flash-preview) live on v1beta rather than v1.
        client = client_factory(
            api_key=resolved_key,
            http_options=types.HttpOptions(api_version="v1beta"),
        )
        response = client.models.generate_content(
            model=chosen_model,
            contents=user_prompt,
            config=types.GenerateContentConfig(**config_kwargs),
        )
    except GeminiClientError:
        raise
    except Exception as exc:  # noqa: BLE001 - Surface clean SDK/network errors to the Streamlit UI.
        raise GeminiClientError(f"Gemini API request failed: {exc}") from exc

    text = (getattr(response, "text", None) or "").strip()
    if not text:
        raise GeminiClientError(
            "Gemini returned an empty response. Try adjusting your prompt or lowering temperature."
        )

    prompt_tokens, output_tokens, total_tokens = _extract_usage(response)
    return GenerationResult(
        text=text,
        model=chosen_model,
        temperature=temperature,
        prompt_tokens=prompt_tokens,
        output_tokens=output_tokens,
        total_tokens=total_tokens,
    )
