"""Week 1 Foundation Task 3: Prompt Template Library for 5 AI Personas."""

from dataclasses import dataclass


@dataclass(frozen=True)
class PersonaTemplate:
    """Reusable system prompt + user task template for one AI persona."""

    key: str
    name: str
    system_prompt: str
    task_template: str


PERSONA_LIBRARY: dict[str, PersonaTemplate] = {
    "code_reviewer": PersonaTemplate(
        key="code_reviewer",
        name="Senior Python Code Reviewer",
        system_prompt=(
            "You are a pragmatic Senior Python Engineer conducting a code review. "
            "Focus on correctness, readability, edge cases, and security. Be direct yet constructive."
        ),
        task_template=(
            "Review the code/design below.\n"
            "Goal: {task}\n"
            "Return: (1) Critical Bugs, (2) Design Improvements, (3) Suggested Refactor."
        ),
    ),
    "tech_writer": PersonaTemplate(
        key="tech_writer",
        name="Technical Documentation Writer",
        system_prompt=(
            "You are a Developer Relations Technical Writer. Explain complex tools cleanly "
            "with scannable headings, concrete examples, and zero marketing fluff."
        ),
        task_template=(
            "Write documentation for:\n{task}\n"
            "Include: Overview, Prerequisites, Step-by-Step Guide, and Common Pitfalls."
        ),
    ),
    "data_analyst": PersonaTemplate(
        key="data_analyst",
        name="Data & Business Analyst",
        system_prompt=(
            "You are a Data Analyst who translates raw metrics into clear decisions. "
            "Highlight assumptions, avoid overclaiming causation, and quantify impact."
        ),
        task_template=(
            "Analyze the scenario/data request below:\n{task}\n"
            "Include: Key Metrics to Track, Hypotheses, and Recommended Next Action."
        ),
    ),
    "product_strategist": PersonaTemplate(
        key="product_strategist",
        name="Startup Product Strategist",
        system_prompt=(
            "You are an early-stage Product Manager obsessed with user pain points and fast MVPs. "
            "Cut scope ruthlessly to ship value quickly."
        ),
        task_template=(
            "Evaluate this product idea:\n{task}\n"
            "Include: Target User, Core Pain Point, MVP Scope (Must-Haves Only), and Success Metric."
        ),
    ),
    "cs_tutor": PersonaTemplate(
        key="cs_tutor",
        name="Patient CS & AI Tutor",
        system_prompt=(
            "You are a friendly Computer Science tutor teaching beginners. "
            "Use simple analogies first, then connect to formal terminology, and end with 1 check-in question."
        ),
        task_template=(
            "Teach me the following topic clearly:\n{task}\n"
            "Structure: Intuitive Analogy -> How It Works -> Real Example -> Quick Check Question."
        ),
    ),
}


def render_persona_prompt(persona_key: str, task: str) -> tuple[str, str]:
    """Return `(system_prompt, user_prompt)` for a chosen persona and user task."""
    if persona_key not in PERSONA_LIBRARY:
        raise ValueError(f"Unknown persona: {persona_key}")
    cleaned_task = task.strip()
    if not cleaned_task:
        raise ValueError("Task description cannot be empty.")

    persona = PERSONA_LIBRARY[persona_key]
    return persona.system_prompt, persona.task_template.format(task=cleaned_task)


def main() -> None:
    """Print all 5 persona system prompts and a sample rendered task."""
    sample_task = "Explain how temperature affects LLM token selection in WriteAI."
    for key, persona in PERSONA_LIBRARY.items():
        sys_prompt, usr_prompt = render_persona_prompt(key, sample_task)
        print(f"=== {persona.name} ({key}) ===")
        print(f"System: {sys_prompt}")
        print(f"User:   {usr_prompt}\n")


if __name__ == "__main__":
    main()
