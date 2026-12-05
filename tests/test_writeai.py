"""Unit tests for WriteAI prompt building, formatting, Gemini client, and Week 1 foundations."""

from types import SimpleNamespace

import pytest

from foundations.chain_of_thought_demo import PROBLEMS, build_cot_prompt, build_direct_prompt
from foundations.persona_library import PERSONA_LIBRARY, render_persona_prompt
from foundations.tokenizer_comparison import DEFAULT_TEST_TEXT, compare_tokenizers
from src.formatter import build_download_spec, format_output
from src.llm_client import GeminiClientError, generate_writing
from src.prompts import WRITING_MODES, build_prompt_bundle


def test_all_four_writing_modes_build_prompts() -> None:
    sample_inputs = {
        "blog": {"topic": "Transformers 101", "audience": "Beginners", "keywords": "attention", "length": "Short (~300 words)"},
        "email": {"purpose": "Internship follow-up", "recipient": "Mentor", "details": "Shared Week 1 repo link"},
        "code": {"language": "Python", "level": "Beginner", "focus": "High-level overview", "code": "print('hi')"},
        "social": {"platform": "LinkedIn", "topic": "Built WriteAI", "cta": "Star the repo", "hashtags": "Include 3-5 relevant hashtags"},
    }
    assert set(WRITING_MODES.keys()) == {"blog", "email", "code", "social"}
    for mode_key, values in sample_inputs.items():
        system_prompt, user_prompt = build_prompt_bundle(mode_key, values, "Professional", "Markdown")
        assert "Tone requirement: Use a Professional tone." in system_prompt
        assert len(user_prompt) > 20


def test_missing_required_field_raises_value_error() -> None:
    with pytest.raises(ValueError, match="Blog Topic"):
        build_prompt_bundle("blog", {"topic": "   "}, "Professional", "Markdown")


def test_format_output_json_and_plain_text() -> None:
    raw_json = '```json\n{"title":"Hi","summary":"Test","content":"Body","key_points":["a"]}\n```'
    formatted_json = format_output(raw_json, "Structured JSON")
    assert '"title": "Hi"' in formatted_json
    assert "```" not in formatted_json

    raw_md = "# Heading\nThis is **bold** and `inline`."
    plain = format_output(raw_md, "Plain Text")
    assert plain == "Heading\nThis is bold and inline."


def test_download_spec_matches_format() -> None:
    _, name_json, mime_json = build_download_spec("{}", "Structured JSON", "blog")
    _, name_txt, mime_txt = build_download_spec("hi", "Plain Text", "email")
    _, name_md, mime_md = build_download_spec("# hi", "Markdown", "code")

    assert (name_json, mime_json) == ("writeai_blog.json", "application/json")
    assert (name_txt, mime_txt) == ("writeai_email.txt", "text/plain")
    assert (name_md, mime_md) == ("writeai_code.md", "text/markdown")


def test_generate_writing_requires_api_key(monkeypatch: pytest.MonkeyPatch) -> None:
    monkeypatch.delenv("GEMINI_API_KEY", raising=False)
    with pytest.raises(GeminiClientError, match="Missing Gemini API key"):
        generate_writing(system_instruction="sys", user_prompt="hello", api_key="")


def test_generate_writing_with_mocked_client() -> None:
    captured: dict[str, object] = {}

    class FakeModels:
        def generate_content(self, *, model: str, contents: str, config: object) -> object:
            captured["model"] = model
            captured["contents"] = contents
            captured["config"] = config
            return SimpleNamespace(
                text="Generated blog draft",
                usage_metadata=SimpleNamespace(
                    prompt_token_count=12,
                    candidates_token_count=34,
                    total_token_count=46,
                ),
            )

    class FakeClient:
        def __init__(self, *, api_key: str, http_options: object = None) -> None:
            captured["api_key"] = api_key
            captured["http_options"] = http_options
            self.models = FakeModels()

    result = generate_writing(
        system_instruction="System prompt",
        user_prompt="Write something",
        api_key="test-key",
        model="gemini-3-flash-preview",
        temperature=0.4,
        max_output_tokens=800,
        client_factory=FakeClient,
    )

    assert result.text == "Generated blog draft"
    assert result.total_tokens == 46
    assert captured["api_key"] == "test-key"
    assert captured["http_options"].api_version == "v1beta"
    assert captured["model"] == "gemini-3-flash-preview"
    assert captured["config"].temperature == 0.4


def test_tokenizer_comparison_covers_bpe_wordpiece_sentencepiece() -> None:
    results = compare_tokenizers(DEFAULT_TEST_TEXT)
    names = [item.name for item in results]
    assert any("BPE" in name for name in names)
    assert any("WordPiece" in name for name in names)
    assert any("SentencePiece" in name for name in names)
    assert all(item.token_count > 0 for item in results)


def test_five_personas_and_cot_prompts() -> None:
    assert len(PERSONA_LIBRARY) == 5
    for key in PERSONA_LIBRARY:
        sys_p, usr_p = render_persona_prompt(key, "Explain embeddings")
        assert sys_p and "Explain embeddings" in usr_p

    direct_sys, direct_usr = build_direct_prompt(PROBLEMS[0].question)
    cot_sys, cot_usr = build_cot_prompt(PROBLEMS[0].question)
    assert direct_sys and direct_usr
    assert cot_sys and "step by step" in cot_usr.lower()
