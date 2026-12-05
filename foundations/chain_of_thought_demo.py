"""Week 1 Foundation Task 4: Chain-of-Thought (CoT) Reasoning Demo.

Compares standard direct prompting against step-by-step Chain-of-Thought prompting.
Runs in offline preview mode by default, or calls Gemini when `--live` is passed.
"""

import argparse
from dataclasses import dataclass
from pathlib import Path
import sys

from dotenv import load_dotenv

# Allow running directly via `python foundations/04_chain_of_thought_demo.py`.
ROOT_DIR = Path(__file__).resolve().parent.parent
if str(ROOT_DIR) not in sys.path:
    sys.path.insert(0, str(ROOT_DIR))

from src.llm_client import GeminiClientError, generate_writing  # noqa: E402


@dataclass(frozen=True)
class ReasoningProblem:
    """A benchmark question used to compare direct vs Chain-of-Thought prompting."""

    title: str
    question: str


PROBLEMS: tuple[ReasoningProblem, ...] = (
    ReasoningProblem(
        title="Multi-step Rate & Batching Math",
        question=(
            "An AI writing app makes 3 API calls per blog post. Each call uses 400 input tokens "
            "and 600 output tokens. If a student generates 15 blog posts, how many total tokens "
            "are consumed, and how many minutes does it take if the rate limit is 15 calls/minute?"
        ),
    ),
    ReasoningProblem(
        title="Logic & Off-by-One Debugging",
        question=(
            "A sliding window logs the last 5 prompts using `history = history[:5]` after "
            "inserting at index 0. Before insertion, `history` had 5 items. Which item gets "
            "dropped, and what happens if `history[:4]` was used by mistake?"
        ),
    ),
)


def build_direct_prompt(question: str) -> tuple[str, str]:
    """Return a standard zero-shot prompt asking directly for the final answer."""
    return (
        "You are a concise assistant. Give the final answer directly.",
        f"Question: {question}\nFinal Answer:",
    )


def build_cot_prompt(question: str) -> tuple[str, str]:
    """Return a Chain-of-Thought prompt instructing step-by-step verification."""
    return (
        "You are a careful analytical reasoner. Always break problems into explicit numbered steps "
        "before stating the final answer.",
        (
            f"Question: {question}\n\n"
            "Let's think step by step:\n"
            "1. List the given quantities and constraints.\n"
            "2. Compute or deduce each intermediate result explicitly.\n"
            "3. Verify the result against the question.\n"
            "4. State `Final Answer:` clearly at the end."
        ),
    )


def run_demo(live: bool = False) -> None:
    """Display or execute both direct and CoT prompts across the sample problems."""
    load_dotenv()

    for problem in PROBLEMS:
        print(f"\n==================== {problem.title} ====================")
        direct_sys, direct_user = build_direct_prompt(problem.question)
        cot_sys, cot_user = build_cot_prompt(problem.question)

        if not live:
            print("[Direct Prompt]\n" + direct_user + "\n")
            print("[Chain-of-Thought Prompt]\n" + cot_user)
            continue

        try:
            direct_res = generate_writing(
                system_instruction=direct_sys,
                user_prompt=direct_user,
                temperature=0.0,
                max_output_tokens=300,
            )
            cot_res = generate_writing(
                system_instruction=cot_sys,
                user_prompt=cot_user,
                temperature=0.0,
                max_output_tokens=600,
            )
            print("[Direct Response]\n" + direct_res.text + "\n")
            print("[Chain-of-Thought Response]\n" + cot_res.text)
        except GeminiClientError as err:
            print(f"Skipping live API call: {err}")
            break


def main() -> None:
    parser = argparse.ArgumentParser(description="Chain-of-Thought vs Direct Prompting Demo")
    parser.add_argument("--live", action="store_true", help="Call Gemini API (requires GEMINI_API_KEY)")
    args = parser.parse_args()
    run_demo(live=args.live)


if __name__ == "__main__":
    main()
