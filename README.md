# WriteAI — AI Writing Assistant & Week 1 GenAI Foundations

A Python + Streamlit writing assistant with a frosted **Glassmorphism UI**, powered by the **Google Gemini API** (`google-genai` SDK), built for the **Generative AI & LLMs Internship (Week 1)**.

## What's Included

### 1. Mini Project: WriteAI (AI Writing Assistant)
- **4 Prompt-Engineered Writing Tools:**
  1. **Blog Writer** — Topic, target audience, keywords, and length control.
  2. **Professional Email Generator** — Purpose, recipient role, and key points.
  3. **Code Explainer** — Language, developer experience level, and explanation style.
  4. **Social Media Post Generator** — Platform tailoring (LinkedIn, X, Instagram), CTA, and hashtag options.
- **Frosted Glassmorphism UI** — Ambient dark gradient backdrop with translucent blurred glass cards, controls, metrics, and tabs.
- **Temperature Control (`0.0` – `1.5`):** Adjust determinism vs. creativity with live guidance.
- **Tone & Output Formatting:** Choose tone plus `Markdown`, `Bullet Points`, `Plain Text`, or `Structured JSON` (with one-click file download).
- **Prompt Inspection View:** Expand *"Inspect Engineered Prompt"* to view the exact system instruction and user prompt sent to Gemini.

### 2. Week 1 GenAI Foundations Lab (`foundations/`)
1. **[20 Optimized Prompts](foundations/20_optimized_prompts.md)** — Summarization, code generation, analysis, and creative writing.
2. **[Tokenizer Comparison](foundations/tokenizer_comparison.py)** — Compares **BPE**, **WordPiece**, **SentencePiece**, and `tiktoken` on the same corpus.
3. **[5 AI Personas Library](foundations/persona_library.py)** — Reusable system prompts for 5 specialized roles.
4. **[Chain-of-Thought Reasoning Demo](foundations/chain_of_thought_demo.py)** — Compares direct prompting vs. step-by-step CoT prompting.

*(You can also explore Tasks 2–4 interactively inside the **Week 1 Foundations Lab** tab of the Streamlit app.)*

## Project Structure
```text
writeai-assistant/
├── app.py                              # Glassmorphism Streamlit UI entry point
├── src/
│   ├── __init__.py
│   ├── prompts.py                      # Writing modes, field definitions, and prompt builders
│   ├── llm_client.py                   # Google Gemini API client wrapper (`google-genai`, v1beta)
│   └── formatter.py                    # Output post-processing and download payload helpers
├── foundations/
│   ├── __init__.py
│   ├── 20_optimized_prompts.md         # 20 structured prompts across 4 categories
│   ├── tokenizer_comparison.py         # BPE vs WordPiece vs SentencePiece comparison
│   ├── persona_library.py              # 5 AI persona system prompt templates
│   └── chain_of_thought_demo.py        # Direct vs Chain-of-Thought reasoning demo
├── tests/
│   └── test_writeai.py                 # Unit tests for app & foundations
├── .env.example                        # Environment variable template
├── .gitignore
├── requirements.txt
└── README.md
```

## Setup & Run Locally

1. **Create & activate a virtual environment**
   ```powershell
   py -m venv .venv
   .\.venv\Scripts\Activate.ps1
   ```
2. **Install dependencies**
   ```powershell
   pip install -r requirements.txt
   ```
3. **Add your Gemini API key**
   - Get a free API key from [Google AI Studio](https://aistudio.google.com/).
   - Copy `.env.example` to `.env` and set `GEMINI_API_KEY=...` (or paste it directly into the app sidebar).
4. **Launch Streamlit**
   ```powershell
   streamlit run app.py
   ```

## Run Foundation Scripts & Tests
```powershell
pytest -v
python foundations/tokenizer_comparison.py
python foundations/persona_library.py
python foundations/chain_of_thought_demo.py        # Prompt preview mode
python foundations/chain_of_thought_demo.py --live # Live Gemini comparison (uses GEMINI_API_KEY)
```
