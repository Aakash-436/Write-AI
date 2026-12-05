"""Output formatting and file export helpers for WriteAI."""

import json
import re


def _strip_code_fence(text: str) -> str:
    """Remove an outer ```lang ... ``` wrapper if the model added one."""
    stripped = text.strip()
    match = re.match(r"^```[a-zA-Z0-9_-]*\s*\n(.*?)\n```$", stripped, flags=re.DOTALL)
    return match.group(1).strip() if match else stripped


def _to_plain_text(text: str) -> str:
    """Strip common Markdown markers so Plain Text exports read cleanly."""
    cleaned = _strip_code_fence(text)
    cleaned = re.sub(r"^#{1,6}\s+", "", cleaned, flags=re.MULTILINE)
    cleaned = re.sub(r"\*\*(.*?)\*\*", r"\1", cleaned)
    cleaned = re.sub(r"`([^`]+)`", r"\1", cleaned)
    return cleaned.strip()


def format_output(raw_text: str, output_format: str) -> str:
    """Normalize model output according to the selected output format."""
    text = raw_text.strip()
    if output_format == "Structured JSON":
        unwrapped = _strip_code_fence(text)
        try:
            parsed = json.loads(unwrapped)
            return json.dumps(parsed, indent=2, ensure_ascii=False)
        except json.JSONDecodeError:
            return unwrapped

    if output_format == "Plain Text":
        return _to_plain_text(text)

    return text


def build_download_spec(formatted_text: str, output_format: str, mode_key: str) -> tuple[str, str, str]:
    """Return `(data, file_name, mime_type)` for Streamlit's download button."""
    if output_format == "Structured JSON":
        return formatted_text, f"writeai_{mode_key}.json", "application/json"
    if output_format == "Plain Text":
        return formatted_text, f"writeai_{mode_key}.txt", "text/plain"
    return formatted_text, f"writeai_{mode_key}.md", "text/markdown"
