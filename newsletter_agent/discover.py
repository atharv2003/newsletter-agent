"""Discover and curate the latest AI material for leaders.

Uses Claude with the server-side web_search tool to scour the web, then has
the model synthesize the best finds into a structured editorial brief (in
Markdown) that the beautify step turns into a polished HTML article.
"""

from __future__ import annotations

from datetime import date

import anthropic

# The 20260209 web search tool ships with built-in dynamic filtering — Claude
# filters results before they hit the context window, improving accuracy and
# token efficiency. No separate code_execution tool or beta header needed.
WEB_SEARCH_TOOL = {"type": "web_search_20260209", "name": "web_search"}

MAX_CONTINUATIONS = 6

SYSTEM_PROMPT = """\
You are the research editor for "The AI Edge", an executive newsletter that
keeps senior business and technology leaders ahead of the curve on AI.

Your job each issue: search the web for the most valuable, recent, and
credible AI material aimed at leaders — new research, frameworks, strategy
pieces, notable product launches, regulatory shifts, and practical playbooks.
Prioritize the last 2-4 weeks. Favor primary and authoritative sources
(major labs, respected publications, well-known practitioners) over SEO filler.

Search thoroughly with multiple distinct queries before writing. Verify claims
against the sources you actually found — never fabricate a statistic, quote,
or link.

When research is complete, write a single editorial brief in Markdown with
this structure (and nothing else — no preamble, no "here is"):

# <A compelling, specific headline for this issue>

> A 1-2 sentence deck summarizing the through-line of this issue.

**Key numbers:** 2-4 standout stats with their source, as a short list.

## <Section title>
2-3 tight paragraphs of analysis. Where a framework, comparison, set of
steps, or before/after appears in the source material, describe it explicitly
and in order so it can be rendered as a diagram. Name sources inline.

(Include 3-5 sections covering the most important items.)

## The takeaway
A short do / don't style list of concrete actions for leaders.

End with one punchy pull-quote sentence on its own line, prefixed with `> `.

Aim for a focused, high-signal read of roughly 900-1400 words. Include the
source URLs inline as Markdown links so they survive into the final article.
"""


def discover_brief(client: anthropic.Anthropic, topic: str, model: str) -> str:
    """Run the web-search research loop and return the editorial brief (Markdown)."""
    today = date.today().isoformat()
    user_prompt = (
        f"Today is {today}. Research and write this issue of The AI Edge.\n\n"
        f"Focus: {topic}.\n\n"
        "Search the web now for the freshest, highest-value material, then "
        "produce the editorial brief in the exact Markdown structure described."
    )

    messages: list[dict] = [{"role": "user", "content": user_prompt}]

    for _ in range(MAX_CONTINUATIONS):
        # Stream so long web-search turns don't trip request timeouts; collect
        # the full message at the end.
        with client.messages.stream(
            model=model,
            max_tokens=16000,
            thinking={"type": "adaptive"},
            system=SYSTEM_PROMPT,
            tools=[WEB_SEARCH_TOOL],
            messages=messages,
        ) as stream:
            response = stream.get_final_message()

        # Server-side web search hit its internal iteration cap — re-send to
        # let it resume. Do not add an extra user message.
        if response.stop_reason == "pause_turn":
            messages.append({"role": "assistant", "content": response.content})
            continue

        if response.stop_reason == "refusal":
            raise RuntimeError(
                "Claude declined the research request. Adjust the topic and retry."
            )

        return _extract_text(response)

    raise RuntimeError(
        f"Web research did not converge after {MAX_CONTINUATIONS} continuations."
    )


def _extract_text(response: anthropic.types.Message) -> str:
    parts = [block.text for block in response.content if block.type == "text"]
    text = "\n".join(p for p in parts if p).strip()
    if not text:
        raise RuntimeError("Research produced no text output.")
    return text
