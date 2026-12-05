"""WriteAI — Week 1 Mini Project & GenAI Foundations Lab (Glassmorphism UI)."""

import os

from dotenv import load_dotenv
import streamlit as st

from foundations.chain_of_thought_demo import (
    PROBLEMS as COT_PROBLEMS,
    build_cot_prompt,
    build_direct_prompt,
)
from foundations.persona_library import PERSONA_LIBRARY, render_persona_prompt
from foundations.tokenizer_comparison import DEFAULT_TEST_TEXT, compare_tokenizers
from src.formatter import build_download_spec, format_output
from src.llm_client import (
    DEFAULT_MODEL,
    RECOMMENDED_MODELS,
    GeminiClientError,
    generate_writing,
)
from src.prompts import (
    OUTPUT_FORMATS,
    TONE_OPTIONS,
    WRITING_MODES,
    FieldSpec,
    build_prompt_bundle,
)

load_dotenv()

st.set_page_config(
    page_title="WriteAI — AI Writing Assistant",
    page_icon="✨",
    layout="wide",
)

GLASS_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

html, body, [class*="css"] {
    font-family: 'Inter', system-ui, -apple-system, sans-serif;
}

/* Deep ambient gradient canvas so frosted glass cards pop cleanly */
.stApp {
    background:
        radial-gradient(circle at 12% 18%, rgba(56, 189, 248, 0.18), transparent 36%),
        radial-gradient(circle at 86% 14%, rgba(139, 92, 246, 0.22), transparent 40%),
        radial-gradient(circle at 72% 82%, rgba(20, 184, 166, 0.14), transparent 38%),
        linear-gradient(135deg, #070b16 0%, #0d1326 52%, #0a1020 100%);
    color: #e8eefc;
}

/* Transparent top header bar */
header[data-testid="stHeader"] {
    background: rgba(7, 11, 22, 0.35);
    backdrop-filter: blur(12px);
    -webkit-backdrop-filter: blur(12px);
    border-bottom: 1px solid rgba(255, 255, 255, 0.06);
}

/* Frosted glass sidebar */
section[data-testid="stSidebar"] {
    background: rgba(15, 23, 42, 0.52);
    backdrop-filter: blur(22px) saturate(140%);
    -webkit-backdrop-filter: blur(22px) saturate(140%);
    border-right: 1px solid rgba(255, 255, 255, 0.12);
}

/* Hero glass banner */
.glass-hero {
    background: linear-gradient(135deg, rgba(255, 255, 255, 0.085), rgba(255, 255, 255, 0.03));
    backdrop-filter: blur(22px) saturate(150%);
    -webkit-backdrop-filter: blur(22px) saturate(150%);
    border: 1px solid rgba(255, 255, 255, 0.16);
    border-radius: 20px;
    padding: 1.4rem 1.75rem;
    margin-bottom: 1.25rem;
    box-shadow: 0 12px 40px rgba(0, 0, 0, 0.35), inset 0 1px 0 rgba(255, 255, 255, 0.18);
}

.glass-badge {
    display: inline-block;
    font-size: 0.72rem;
    font-weight: 600;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #93c5fd;
    background: rgba(59, 130, 246, 0.16);
    border: 1px solid rgba(147, 197, 253, 0.35);
    padding: 0.25rem 0.7rem;
    border-radius: 999px;
    margin-bottom: 0.65rem;
}

.glass-hero h1 {
    margin: 0;
    font-size: 1.95rem;
    font-weight: 700;
    letter-spacing: -0.02em;
    background: linear-gradient(90deg, #ffffff 0%, #bae6fd 55%, #c4b5fd 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}

.glass-hero p {
    margin: 0.45rem 0 0 0;
    color: rgba(226, 232, 240, 0.78);
    font-size: 0.94rem;
}

/* Frosted glass card helper */
.glass-card {
    background: rgba(255, 255, 255, 0.055);
    backdrop-filter: blur(18px) saturate(140%);
    -webkit-backdrop-filter: blur(18px) saturate(140%);
    border: 1px solid rgba(255, 255, 255, 0.13);
    border-radius: 18px;
    padding: 1.15rem 1.35rem;
    margin-bottom: 1rem;
    box-shadow: 0 8px 32px rgba(0, 0, 0, 0.28), inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

/* Glass styling for Streamlit forms, expanders, and metric cards */
div[data-testid="stForm"],
div[data-testid="stExpander"],
div[data-testid="stMetric"] {
    background: rgba(255, 255, 255, 0.055);
    backdrop-filter: blur(18px) saturate(140%);
    -webkit-backdrop-filter: blur(18px) saturate(140%);
    border: 1px solid rgba(255, 255, 255, 0.13) !important;
    border-radius: 16px !important;
    box-shadow: 0 8px 28px rgba(0, 0, 0, 0.24), inset 0 1px 0 rgba(255, 255, 255, 0.12);
}

div[data-testid="stMetric"] {
    padding: 0.85rem 1rem;
}

/* Glass inputs & text areas */
div[data-baseweb="input"] > div,
div[data-baseweb="textarea"] > div,
div[data-baseweb="select"] > div {
    background: rgba(15, 23, 42, 0.58) !important;
    border: 1px solid rgba(255, 255, 255, 0.14) !important;
    border-radius: 12px !important;
    color: #f1f5f9 !important;
}

div[data-baseweb="input"] > div:focus-within,
div[data-baseweb="textarea"] > div:focus-within,
div[data-baseweb="select"] > div:focus-within {
    border-color: rgba(96, 165, 250, 0.75) !important;
    box-shadow: 0 0 0 2px rgba(59, 130, 246, 0.22) !important;
}

/* Mode selector pills */
div[role="radiogroup"] {
    gap: 0.55rem;
}

div[role="radiogroup"] > label {
    background: rgba(255, 255, 255, 0.06);
    border: 1px solid rgba(255, 255, 255, 0.14);
    border-radius: 12px;
    padding: 0.45rem 0.9rem;
    backdrop-filter: blur(12px);
    transition: all 0.18s ease;
}

div[role="radiogroup"] > label:hover {
    background: rgba(255, 255, 255, 0.11);
    border-color: rgba(147, 197, 253, 0.45);
}

/* Primary & download glass buttons */
button[kind="primary"],
div[data-testid="stFormSubmitButton"] > button,
div[data-testid="stDownloadButton"] > button {
    background: linear-gradient(135deg, rgba(59, 130, 246, 0.85), rgba(139, 92, 246, 0.85)) !important;
    border: 1px solid rgba(255, 255, 255, 0.28) !important;
    border-radius: 12px !important;
    color: #ffffff !important;
    font-weight: 600 !important;
    box-shadow: 0 6px 22px rgba(59, 130, 246, 0.32), inset 0 1px 0 rgba(255, 255, 255, 0.25);
    transition: transform 0.15s ease, box-shadow 0.15s ease;
}

button[kind="primary"]:hover,
div[data-testid="stFormSubmitButton"] > button:hover,
div[data-testid="stDownloadButton"] > button:hover {
    transform: translateY(-1px);
    box-shadow: 0 10px 28px rgba(99, 102, 241, 0.44);
}

/* Glass tabs */
button[data-baseweb="tab"] {
    background: rgba(255, 255, 255, 0.04) !important;
    border-radius: 12px 12px 0 0 !important;
    padding: 0.55rem 1.1rem !important;
    color: rgba(226, 232, 240, 0.78) !important;
}

button[data-baseweb="tab"][aria-selected="true"] {
    background: rgba(255, 255, 255, 0.1) !important;
    color: #ffffff !important;
    border-bottom: 2px solid #60a5fa !important;
}
</style>
"""


def _describe_temperature(temp: float) -> str:
    """Translate numeric temperature into a plain-English creativity hint."""
    if temp <= 0.3:
        return "Focused & deterministic — best for code explanation and formal emails."
    if temp <= 0.8:
        return "Balanced — great all-around quality for blogs and daily writing."
    return "Creative & exploratory — great for brainstorming hooks and social posts."


def _render_field(mode_key: str, field: FieldSpec) -> str:
    """Render one Streamlit input widget from a `FieldSpec` and return its string value."""
    widget_key = f"{mode_key}_{field.key}"
    label = f"{field.label} *" if field.required else field.label

    if field.options:
        return st.selectbox(label, options=field.options, key=widget_key)
    if field.multiline:
        return st.text_area(label, placeholder=field.placeholder, height=130, key=widget_key)
    return st.text_input(label, placeholder=field.placeholder, key=widget_key)


def _render_sidebar() -> dict[str, object]:
    """Render generation controls in the frosted glass sidebar."""
    with st.sidebar:
        st.markdown("### ⚙️ Configuration")

        env_key_present = bool(os.getenv("GEMINI_API_KEY", "").strip())
        api_key = st.text_input(
            "Gemini API Key",
            type="password",
            placeholder="Loaded from .env" if env_key_present else "Paste your Gemini API key",
            help="Stored only in your browser session. Or set GEMINI_API_KEY in `.env`.",
        )

        model_choice = st.selectbox(
            "Gemini Model",
            options=(*RECOMMENDED_MODELS, "Custom..."),
            index=0,
        )
        if model_choice == "Custom...":
            model = st.text_input("Custom Model ID", value=DEFAULT_MODEL)
        else:
            model = model_choice

        st.divider()
        st.markdown("### 🎛️ Prompt & Sampling")

        temperature = st.slider(
            "Temperature (Creativity)",
            min_value=0.0,
            max_value=1.5,
            value=0.7,
            step=0.1,
        )
        st.caption(_describe_temperature(temperature))

        tone = st.selectbox("Writing Tone", options=TONE_OPTIONS, index=0)
        output_format = st.selectbox("Output Format", options=tuple(OUTPUT_FORMATS.keys()), index=0)
        max_output_tokens = st.slider(
            "Max Output Tokens",
            min_value=256,
            max_value=4096,
            value=1500,
            step=128,
        )

    return {
        "api_key": api_key,
        "model": model,
        "temperature": temperature,
        "tone": tone,
        "output_format": output_format,
        "max_output_tokens": max_output_tokens,
    }


def _render_output(output_text: str, output_format: str, mode_key: str) -> None:
    """Display formatted output inside a glass container with download action."""
    st.markdown('<div class="glass-card">', unsafe_allow_html=True)
    if output_format == "Structured JSON":
        st.code(output_text, language="json")
    elif output_format == "Plain Text":
        st.text(output_text)
    else:
        st.markdown(output_text)
    st.markdown("</div>", unsafe_allow_html=True)

    data, file_name, mime_type = build_download_spec(output_text, output_format, mode_key)
    st.download_button(
        label=f"⬇️ Download ({file_name})",
        data=data,
        file_name=file_name,
        mime=mime_type,
    )


def _render_writer_tab(settings: dict[str, object]) -> None:
    """Render the main WriteAI Mini Project interface."""
    mode_keys = list(WRITING_MODES.keys())
    selected_mode_key = st.radio(
        "Choose a writing tool",
        options=mode_keys,
        format_func=lambda key: WRITING_MODES[key].title,
        horizontal=True,
    )
    mode = WRITING_MODES[selected_mode_key]
    st.markdown(
        f'<div class="glass-card"><strong>{mode.title}</strong> — {mode.subtitle}</div>',
        unsafe_allow_html=True,
    )

    field_values: dict[str, str] = {}
    with st.form(key=f"form_{selected_mode_key}"):
        for field in mode.fields:
            field_values[field.key] = _render_field(selected_mode_key, field)
        submitted = st.form_submit_button("✨ Generate Content", type="primary", use_container_width=True)

    with st.expander("🔍 Inspect Engineered Prompt (System + User Prompt)"):
        try:
            sys_preview, user_preview = build_prompt_bundle(
                selected_mode_key,
                field_values,
                str(settings["tone"]),
                str(settings["output_format"]),
            )
            st.markdown("**System Instruction**")
            st.code(sys_preview, language="text")
            st.markdown("**User Prompt**")
            st.code(user_preview, language="text")
        except ValueError as err:
            st.info(f"Fill the required inputs above to preview the final prompt ({err}).")

    if submitted:
        try:
            system_instruction, user_prompt = build_prompt_bundle(
                selected_mode_key,
                field_values,
                str(settings["tone"]),
                str(settings["output_format"]),
            )
            with st.spinner("Generating with Gemini..."):
                result = generate_writing(
                    system_instruction=system_instruction,
                    user_prompt=user_prompt,
                    api_key=str(settings["api_key"]),
                    model=str(settings["model"]),
                    temperature=float(settings["temperature"]),
                    max_output_tokens=int(settings["max_output_tokens"]),
                )

            formatted = format_output(result.text, str(settings["output_format"]))
            st.session_state["history"].insert(
                0,
                {
                    "mode_key": selected_mode_key,
                    "mode_title": mode.title,
                    "output_format": str(settings["output_format"]),
                    "tone": str(settings["tone"]),
                    "model": result.model,
                    "temperature": result.temperature,
                    "total_tokens": result.total_tokens,
                    "text": formatted,
                },
            )
            st.session_state["history"] = st.session_state["history"][:5]
        except (ValueError, GeminiClientError) as err:
            st.error(str(err))

    if st.session_state["history"]:
        latest = st.session_state["history"][0]
        st.subheader("Generated Output")

        col1, col2, col3, col4 = st.columns(4)
        col1.metric("Tool", latest["mode_title"])
        col2.metric("Temperature", f"{latest['temperature']:.1f}")
        col3.metric("Format", latest["output_format"])
        col4.metric(
            "Total Tokens",
            latest["total_tokens"] if latest["total_tokens"] is not None else "N/A",
        )

        _render_output(latest["text"], latest["output_format"], latest["mode_key"])

        if len(st.session_state["history"]) > 1:
            with st.expander(f"🕘 Recent Session History ({len(st.session_state['history']) - 1} older)"):
                for idx, item in enumerate(st.session_state["history"][1:], start=1):
                    st.markdown(
                        f"**{idx}. {item['mode_title']}** • "
                        f"Temp `{item['temperature']:.1f}` • "
                        f"Format `{item['output_format']}` • "
                        f"Model `{item['model']}`"
                    )
                    st.code(item["text"], language="markdown")


def _render_foundations_tab(settings: dict[str, object]) -> None:
    """Interactive Week 1 Foundations Lab (Tokenizer Comparison, Personas, CoT)."""
    st.markdown(
        '<div class="glass-card">Explore all four <strong>Week 1 GenAI Foundations</strong> '
        "tasks directly inside WriteAI — offline tokenizer comparison, 5 AI personas, and "
        "Chain-of-Thought reasoning.</div>",
        unsafe_allow_html=True,
    )

    sub_tok, sub_persona, sub_cot = st.tabs(
        ["🧩 Tokenizer Comparison", "🎭 5 AI Personas", "🧠 Chain-of-Thought Demo"]
    )

    with sub_tok:
        sample = st.text_input(
            "Text to tokenize (BPE vs WordPiece vs SentencePiece)",
            value=DEFAULT_TEST_TEXT,
        )
        if st.button("Compare Tokenizers", key="btn_tok"):
            results = compare_tokenizers(sample)
            cols = st.columns(len(results))
            for col, item in zip(cols, results):
                col.metric(item.name.split(" (")[0], f"{item.token_count} tokens")
            for item in results:
                st.markdown(f"**{item.name}** ({item.token_count} tokens)")
                st.code(str(item.tokens), language="text")

    with sub_persona:
        persona_key = st.selectbox(
            "Select AI Persona",
            options=list(PERSONA_LIBRARY.keys()),
            format_func=lambda k: PERSONA_LIBRARY[k].name,
        )
        persona_task = st.text_area(
            "Task for this persona",
            value="Explain why temperature=0.0 is preferred for code explanation.",
            height=90,
        )
        try:
            sys_p, usr_p = render_persona_prompt(persona_key, persona_task)
        except ValueError:
            sys_p = PERSONA_LIBRARY[persona_key].system_prompt
            usr_p = PERSONA_LIBRARY[persona_key].task_template.format(task="...")
        st.code(f"System: {sys_p}\n\nUser: {usr_p}", language="text")
        if st.button("Run Persona with Gemini", key="btn_persona"):
            try:
                sys_p, usr_p = render_persona_prompt(persona_key, persona_task)
                res = generate_writing(
                    system_instruction=sys_p,
                    user_prompt=usr_p,
                    api_key=str(settings["api_key"]),
                    model=str(settings["model"]),
                    temperature=float(settings["temperature"]),
                    max_output_tokens=int(settings["max_output_tokens"]),
                )
                st.markdown(res.text)
            except (ValueError, GeminiClientError) as err:
                st.error(str(err))

    with sub_cot:
        problem_idx = st.selectbox(
            "Choose Reasoning Problem",
            options=list(range(len(COT_PROBLEMS))),
            format_func=lambda i: COT_PROBLEMS[i].title,
        )
        problem = COT_PROBLEMS[problem_idx]
        st.info(problem.question)
        direct_sys, direct_usr = build_direct_prompt(problem.question)
        cot_sys, cot_usr = build_cot_prompt(problem.question)

        c1, c2 = st.columns(2)
        with c1:
            st.markdown("**Standard Direct Prompt**")
            st.code(direct_usr, language="text")
        with c2:
            st.markdown("**Chain-of-Thought Prompt**")
            st.code(cot_usr, language="text")

        if st.button("Compare Direct vs CoT with Gemini", key="btn_cot"):
            try:
                with st.spinner("Running both prompts..."):
                    r_direct = generate_writing(
                        system_instruction=direct_sys,
                        user_prompt=direct_usr,
                        api_key=str(settings["api_key"]),
                        model=str(settings["model"]),
                        temperature=0.0,
                        max_output_tokens=400,
                    )
                    r_cot = generate_writing(
                        system_instruction=cot_sys,
                        user_prompt=cot_usr,
                        api_key=str(settings["api_key"]),
                        model=str(settings["model"]),
                        temperature=0.0,
                        max_output_tokens=700,
                    )
                o1, o2 = st.columns(2)
                with o1:
                    st.markdown("**Direct Output**")
                    st.markdown(r_direct.text)
                with o2:
                    st.markdown("**Chain-of-Thought Output**")
                    st.markdown(r_cot.text)
            except GeminiClientError as err:
                st.error(str(err))


def main() -> None:
    """Run the WriteAI Glassmorphism Streamlit application."""
    st.markdown(GLASS_CSS, unsafe_allow_html=True)

    if "history" not in st.session_state:
        st.session_state["history"] = []

    settings = _render_sidebar()

    st.markdown(
        """
        <div class="glass-hero">
            <span class="glass-badge">Week 1 Mini Project • Gemini API</span>
            <h1>WriteAI — AI Writing Assistant</h1>
            <p>Frosted Glass UI • Prompt Engineering Templates • Temperature &amp; Output Formatting • Week 1 Foundations Lab</p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    tab_writer, tab_foundations = st.tabs(["✍️ AI Writing Assistant", "🧪 Week 1 Foundations Lab"])
    with tab_writer:
        _render_writer_tab(settings)
    with tab_foundations:
        _render_foundations_tab(settings)


if __name__ == "__main__":
    main()
