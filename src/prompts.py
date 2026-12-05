"""Prompt templates, persona instructions, and output format rules for WriteAI."""

from dataclasses import dataclass
from typing import Callable


@dataclass(frozen=True)
class FieldSpec:
    """Metadata describing a single input field shown in the UI."""

    key: str
    label: str
    placeholder: str
    required: bool = True
    multiline: bool = False
    options: tuple[str, ...] | None = None
    default: str = ""


@dataclass(frozen=True)
class WritingMode:
    """Configuration and prompt builder for one writing assistant feature."""

    key: str
    title: str
    subtitle: str
    system_role: str
    fields: tuple[FieldSpec, ...]
    prompt_builder: Callable[[dict[str, str]], str]


TONE_OPTIONS: tuple[str, ...] = (
    "Professional",
    "Friendly & Conversational",
    "Concise & Direct",
    "Persuasive",
    "Educational",
)

OUTPUT_FORMATS: dict[str, str] = {
    "Markdown": (
        "Format the final response in clean Markdown using clear headings, "
        "short paragraphs, and bold highlights where helpful."
    ),
    "Bullet Points": (
        "Format the final response primarily as structured, scannable bullet "
        "points grouped under concise subheadings."
    ),
    "Plain Text": (
        "Format the final response as clean plain text without Markdown symbols "
        "(no #, **, or backticks)."
    ),
    "Structured JSON": (
        "Return ONLY valid JSON with keys `title`, `summary`, `content`, and "
        "`key_points` (an array of strings). Do not include any text outside the JSON."
    ),
}


def _build_blog_prompt(values: dict[str, str]) -> str:
    return (
        f"Write a {values['length']} blog post about: {values['topic']}\n"
        f"Target audience: {values['audience'] or 'General readers'}\n"
        f"Key points / keywords to include: {values['keywords'] or 'Use your best judgment'}\n"
        "Include an engaging title, a strong hook, structured sections, and a clear conclusion."
    )


def _build_email_prompt(values: dict[str, str]) -> str:
    return (
        f"Draft a professional email for the following purpose: {values['purpose']}\n"
        f"Recipient: {values['recipient'] or 'Colleague / Client'}\n"
        f"Key details to cover: {values['details']}\n"
        "Include a clear Subject line, greeting, concise body, call-to-action, and sign-off."
    )


def _build_code_prompt(values: dict[str, str]) -> str:
    return (
        f"Explain the following {values['language']} code for a {values['level']} developer.\n"
        f"Explanation style: {values['focus']}\n\n"
        f"Code:\n```{values['language'].lower()}\n{values['code']}\n```\n\n"
        "Cover what the code does overall, walk through key steps, and highlight any bugs, "
        "edge cases, or improvements."
    )


def _build_social_prompt(values: dict[str, str]) -> str:
    return (
        f"Create a {values['platform']} post about: {values['topic']}\n"
        f"Call-to-action: {values['cta'] or 'Encourage thoughtful discussion'}\n"
        f"Hashtag preference: {values['hashtags']}\n"
        "Tailor the hook, length, and formatting to fit the selected platform's best practices."
    )


WRITING_MODES: dict[str, WritingMode] = {
    "blog": WritingMode(
        key="blog",
        title="Blog Writer",
        subtitle="Generate structured, reader-friendly blog posts tailored to your audience.",
        system_role=(
            "You are an experienced editorial writer and technical blogger who crafts clear, "
            "engaging, well-structured articles without fluff."
        ),
        fields=(
            FieldSpec(
                key="topic",
                label="Blog Topic",
                placeholder="e.g., How Temperature Controls Creativity in Large Language Models",
            ),
            FieldSpec(
                key="audience",
                label="Target Audience",
                placeholder="e.g., Computer science students and junior AI developers",
                required=False,
            ),
            FieldSpec(
                key="keywords",
                label="Key Takeaways / Keywords",
                placeholder="e.g., tokens, sampling, deterministic vs creative outputs",
                required=False,
                multiline=True,
            ),
            FieldSpec(
                key="length",
                label="Desired Length",
                placeholder="",
                options=("Short (~300 words)", "Medium (~600 words)", "Long (~1000 words)"),
                default="Medium (~600 words)",
            ),
        ),
        prompt_builder=_build_blog_prompt,
    ),
    "email": WritingMode(
        key="email",
        title="Professional Email Generator",
        subtitle="Draft clear, polite, action-oriented emails for work or outreach.",
        system_role=(
            "You are an executive communications assistant who writes crisp, respectful, "
            "high-impact professional emails."
        ),
        fields=(
            FieldSpec(
                key="purpose",
                label="Email Purpose",
                placeholder="e.g., Follow up on internship application and share Week 1 project link",
            ),
            FieldSpec(
                key="recipient",
                label="Recipient Name / Role",
                placeholder="e.g., Hiring Manager / Internship Mentor",
                required=False,
            ),
            FieldSpec(
                key="details",
                label="Key Points to Include",
                placeholder="e.g., Built WriteAI using Python, Streamlit, and Gemini API; link ready to review",
                multiline=True,
            ),
        ),
        prompt_builder=_build_email_prompt,
    ),
    "code": WritingMode(
        key="code",
        title="Code Explainer",
        subtitle="Break down code snippets into clear explanations with edge cases and tips.",
        system_role=(
            "You are a patient senior software engineer who explains code accurately, "
            "never invents behavior not present in the snippet, and spots subtle edge cases."
        ),
        fields=(
            FieldSpec(
                key="language",
                label="Programming Language",
                placeholder="",
                options=("Python", "JavaScript", "TypeScript", "Java", "C++", "SQL", "Other"),
                default="Python",
            ),
            FieldSpec(
                key="level",
                label="Reader Experience Level",
                placeholder="",
                options=("Beginner", "Intermediate", "Senior"),
                default="Beginner",
            ),
            FieldSpec(
                key="focus",
                label="Explanation Focus",
                placeholder="",
                options=(
                    "High-level overview + line-by-line walkthrough",
                    "Quick summary + potential bugs & improvements",
                    "Interview-style explanation (time/space & design)",
                ),
                default="High-level overview + line-by-line walkthrough",
            ),
            FieldSpec(
                key="code",
                label="Code Snippet",
                placeholder="Paste the code you want explained...",
                multiline=True,
            ),
        ),
        prompt_builder=_build_code_prompt,
    ),
    "social": WritingMode(
        key="social",
        title="Social Media Post Generator",
        subtitle="Craft platform-ready posts with strong hooks and calls-to-action.",
        system_role=(
            "You are a digital content strategist who writes authentic, high-engagement "
            "social media posts tailored to each platform's style."
        ),
        fields=(
            FieldSpec(
                key="platform",
                label="Platform",
                placeholder="",
                options=("LinkedIn", "X (Twitter)", "Instagram"),
                default="LinkedIn",
            ),
            FieldSpec(
                key="topic",
                label="What are you sharing?",
                placeholder="e.g., Just built my first AI Writing Assistant using Gemini API and Streamlit!",
                multiline=True,
            ),
            FieldSpec(
                key="cta",
                label="Call-to-Action (optional)",
                placeholder="e.g., Check out the GitHub repo and share your feedback!",
                required=False,
            ),
            FieldSpec(
                key="hashtags",
                label="Hashtags",
                placeholder="",
                options=("Include 3-5 relevant hashtags", "Include 1-2 minimal hashtags", "No hashtags"),
                default="Include 3-5 relevant hashtags",
            ),
        ),
        prompt_builder=_build_social_prompt,
    ),
}


def build_prompt_bundle(
    mode_key: str,
    field_values: dict[str, str],
    tone: str,
    output_format: str,
) -> tuple[str, str]:
    """Build `(system_instruction, user_prompt)` for a writing mode and user settings.

    Raises:
        ValueError: If the mode/format is unknown or a required input field is blank.
    """
    if mode_key not in WRITING_MODES:
        raise ValueError(f"Unknown writing mode: {mode_key}")
    if output_format not in OUTPUT_FORMATS:
        raise ValueError(f"Unsupported output format: {output_format}")

    mode = WRITING_MODES[mode_key]
    cleaned_values: dict[str, str] = {}

    for field in mode.fields:
        raw_value = field_values.get(field.key, field.default)
        cleaned = raw_value.strip() if isinstance(raw_value, str) else ""
        if field.required and not cleaned:
            raise ValueError(f"Please fill in the required field: {field.label}")
        cleaned_values[field.key] = cleaned

    system_instruction = (
        f"{mode.system_role}\n\n"
        f"Tone requirement: Use a {tone} tone.\n"
        f"Formatting requirement: {OUTPUT_FORMATS[output_format]}"
    )
    user_prompt = mode.prompt_builder(cleaned_values)
    return system_instruction, user_prompt
