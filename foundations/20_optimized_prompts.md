# 20 Optimized Prompts — GenAI Foundations (Week 1)

A structured collection of 20 optimized prompts across **Summarization**, **Code Generation**, **Analysis**, and **Creative Writing**, using explicit **Role + Task + Context + Constraints + Output Format**.

---

## Category 1: Summarization (Prompts 1–5)

### 1. Executive TL;DR + Action Items
> **Role:** Executive Chief of Staff.
> **Task:** Summarize the meeting transcript below for a busy engineering lead.
> **Constraints:** Max 150 words. Separate facts from open questions.
> **Output Format:** Markdown with `TL;DR` (2 sentences), `Decisions Made` (bullets), and `Action Items` (Owner — Task — Deadline).

### 2. Research Paper Breakdown (ELI15)
> **Role:** AI Research Communicator.
> **Task:** Explain the core contribution of the paper abstract/text below to a first-year CS student.
> **Constraints:** Avoid unexplained jargon; define every technical term on first use.
> **Output Format:** 3 sections: `Problem`, `Key Idea`, and `Why It Matters`.

### 3. Multi-Document Diff Summary
> **Role:** Technical Program Manager.
> **Task:** Compare Version A and Version B of the product spec below.
> **Constraints:** Only report concrete additions, removals, or changed requirements. Do not paraphrase unchanged sections.
> **Output Format:** Markdown table with columns `Area | Version A | Version B | Impact`.

### 4. Customer Feedback Digest
> **Role:** Product Operations Analyst.
> **Task:** Distill the 25 user reviews below into top themes.
> **Constraints:** Group into Praise, Friction Points, and Feature Requests; include approximate frequency counts.
> **Output Format:** Numbered list sorted by frequency (highest first).

### 5. GitHub Pull Request Summary
> **Role:** Senior Staff Engineer.
> **Task:** Summarize the git diff below into a clear PR description.
> **Constraints:** Focus on *why* the changes exist and any breaking risks. Max 6 bullet points.
> **Output Format:** `Summary`, `Key Changes`, and `Testing Notes`.

---

## Category 2: Code Generation (Prompts 6–10)

### 6. Clean Python CLI Utility
> **Role:** Senior Python Backend Engineer.
> **Task:** Write a Python 3.12+ script using `argparse` and `pathlib` that scans a directory and reports duplicate files by SHA-256 hash.
> **Constraints:** Use type hints, handle `PermissionError` gracefully, and avoid third-party dependencies.
> **Output Format:** Single runnable `.py` file with docstrings and a brief usage example.

### 7. Defensive REST API Client
> **Role:** Reliability Engineer.
> **Task:** Write a Python helper using `httpx` to fetch paginated JSON from a REST API with exponential backoff retries on `429` and `5xx` responses.
> **Constraints:** Respect `Retry-After` headers when present; raise a custom exception after 3 failed attempts.
> **Output Format:** Clean module code plus 2 `pytest` unit tests using mocked responses.

### 8. SQL Cohort Retention Query
> **Role:** Analytics Engineer.
> **Task:** Write a PostgreSQL query to compute weekly user retention cohorts from `users(id, created_at)` and `events(user_id, occurred_at)`.
> **Constraints:** Use CTEs, avoid correlated subqueries, and return retention as percentages rounded to 1 decimal place.
> **Output Format:** Commented SQL query + brief explanation of each CTE.

### 9. Unit Test Suite Generator
> **Role:** QA Automation Architect.
> **Task:** Write comprehensive `pytest` tests for the Python function pasted below.
> **Constraints:** Cover normal cases, boundary values, empty inputs, and invalid types using `@pytest.mark.parametrize`.
> **Output Format:** Valid Python test file ready to run with `pytest`.

### 10. Refactor Legacy Function
> **Role:** Software Maintainer.
> **Task:** Refactor the nested `if/else` function below into clean, modular Python using early returns and a lookup table.
> **Constraints:** Preserve 100% of existing behavior and public signature.
> **Output Format:** Refactored code followed by a 3-bullet summary of improvements.

---

## Category 3: Analysis (Prompts 11–15)

### 11. Root-Cause Bug Triage
> **Role:** Principal Site Reliability Engineer.
> **Task:** Analyze the stack trace and logs below to identify the 3 most likely root causes.
> **Constraints:** Rank hypotheses from most likely to least likely; specify exact evidence needed to confirm each.
> **Output Format:** Structured list: `Hypothesis`, `Supporting Signal`, `Verification Step`.

### 12. Prompt Failure Audit
> **Role:** LLM Evaluation Specialist.
> **Task:** Critique why the prompt below produces inconsistent JSON outputs and rewrite it to be deterministic.
> **Constraints:** Keep the original intent intact; add schema constraints and edge-case rules.
> **Output Format:** `Diagnosed Issues` (bullets) + `Improved Prompt` (code block).

### 13. Competitive Feature Matrix
> **Role:** Product Strategist.
> **Task:** Compare three competing tools based strictly on the feature notes provided below.
> **Constraints:** Do not invent missing pricing or specs; mark unknown cells as `Not specified`.
> **Output Format:** Comparison table + 2-sentence positioning takeaway.

### 14. Time & Space Complexity Review
> **Role:** Algorithms Interviewer.
> **Task:** Analyze the algorithm below for worst-case time complexity, auxiliary space complexity, and hidden bottlenecks.
> **Constraints:** Explain bottlenecks line-by-line; propose a faster alternative if complexity exceeds `O(n log n)`.
> **Output Format:** `Complexity Summary`, `Bottleneck Analysis`, and `Optimized Approach`.

### 15. Risk & Security Checklist
> **Role:** Application Security Reviewer.
> **Task:** Inspect the Python web handler below for OWASP Top 10 risks (injection, secret exposure, unsafe deserialization, SSRF).
> **Constraints:** Cite exact line numbers or snippets for every finding and give a minimal fix.
> **Output Format:** JSON array of `{severity, issue, evidence, fix}`.

---

## Category 4: Creative Writing (Prompts 16–20)

### 16. Developer Story LinkedIn Hook
> **Role:** Technical Storyteller.
> **Task:** Write 3 distinct opening hooks (2 sentences each) for a LinkedIn post about shipping my first LLM app after hitting API bugs.
> **Constraints:** No clichés ("In today's fast-paced world..."); sound authentic and grounded.
> **Output Format:** Numbered options labeled `Contrarian`, `Lesson-Learned`, and `Storytelling`.

### 17. Product Launch Micro-Landing Copy
> **Role:** SaaS Conversion Copywriter.
> **Task:** Write hero copy (headline, subheadline, 3 benefit bullets, primary CTA) for an AI writing assistant built for students.
> **Constraints:** Headline under 9 words; focus on clarity and speed rather than hype.
> **Output Format:** Clean Markdown sections.

### 18. Sci-Fi Worldbuilding Brief
> **Role:** Speculative Fiction Editor.
> **Task:** Invent a near-future city where citizens rent daily memory bandwidth from municipal servers.
> **Constraints:** Include one social conflict, one sensory detail, and one unintended consequence. Max 220 words.
> **Output Format:** Single vivid narrative paragraph followed by 3 story-seed questions.

### 19. Analogy-Driven Concept Explainer
> **Role:** Science Essayist.
> **Task:** Explain LLM "temperature" and "top-p sampling" using a kitchen/cooking analogy.
> **Constraints:** Keep technical accuracy intact while making it memorable for non-engineers.
> **Output Format:** Short story-style explanation (~200 words) + 1-sentence technical recap.

### 20. Cold Outreach with Personality
> **Role:** Career Coach.
> **Task:** Write a warm, concise 100-word cold message to an AI startup founder sharing a small demo I built.
> **Constraints:** No flattery, clear proof of work in sentence 2, low-friction ask at the end.
> **Output Format:** Plain text ready to copy-paste.
