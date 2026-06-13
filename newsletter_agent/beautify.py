"""Apply the AI Edge Beautify skill to turn a Markdown brief into HTML.

Loads the bundled skill (SKILL.md + design-tokens.md) as the instruction set
and asks Claude to emit a single self-contained HTML document in the AI Edge
design system. The skill's own "save to /mnt/user-data/outputs + present_files"
output step is overridden here — we want the raw HTML returned so the pipeline
can both save it and email it.
"""

from __future__ import annotations

import re
from pathlib import Path

import anthropic

OUTPUT_INSTRUCTIONS = """\
You are formatting content with the AI Edge Beautify skill. Follow every rule
in the skill instructions and design tokens below — typography, components,
inline SVG diagrams, colour rules, and the quality checklist.

IMPORTANT output-format override for this environment: do NOT save a file or
call present_files. Instead, return ONLY the complete HTML document — starting
with `<!doctype html>` and ending with `</html>`. No Markdown code fences, no
commentary before or after. The HTML must be fully self-contained (embedded
CSS, Google Fonts link, inline SVGs) so it renders correctly inside an email
client and as a standalone file.
"""


def load_skill(skill_dir: Path) -> str:
    """Concatenate SKILL.md and its design-tokens reference into one prompt block."""
    skill_md = (skill_dir / "SKILL.md").read_text()
    tokens_md = (skill_dir / "references" / "design-tokens.md").read_text()
    return (
        "===== SKILL.md =====\n"
        f"{skill_md}\n\n"
        "===== references/design-tokens.md =====\n"
        f"{tokens_md}"
    )


def beautify(
    client: anthropic.Anthropic,
    brief_markdown: str,
    skill_dir: Path,
    model: str,
) -> str:
    """Return a complete, self-contained HTML document for the brief."""
    skill_text = load_skill(skill_dir)

    # Keep the (stable, large) skill instructions in the system prompt so they
    # cache across runs; the per-issue brief is the only volatile part.
    system = [
        {"type": "text", "text": OUTPUT_INSTRUCTIONS},
        {
            "type": "text",
            "text": skill_text,
            "cache_control": {"type": "ephemeral"},
        },
    ]

    user_prompt = (
        "Here is the article content to format into The AI Edge design system. "
        "Analyse it, plan diagrams for any frameworks/comparisons/steps, map it "
        "to the components, and return the finished HTML document.\n\n"
        "----- ARTICLE CONTENT -----\n\n"
        f"{brief_markdown}"
    )

    # The HTML can be large; stream and collect the final message.
    with client.messages.stream(
        model=model,
        max_tokens=32000,
        thinking={"type": "adaptive"},
        system=system,
        messages=[{"role": "user", "content": user_prompt}],
    ) as stream:
        response = stream.get_final_message()

    if response.stop_reason == "refusal":
        raise RuntimeError("Claude declined to format the content.")

    html = "\n".join(b.text for b in response.content if b.type == "text").strip()
    return _strip_fences(html)


def _strip_fences(text: str) -> str:
    """Remove ```html ... ``` fences if the model wrapped its output despite instructions."""
    fence = re.match(r"^```[a-zA-Z]*\n(.*)\n```$", text, flags=re.DOTALL)
    if fence:
        return fence.group(1).strip()
    return text
