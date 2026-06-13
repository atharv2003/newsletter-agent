"""Orchestrate the full discover -> beautify -> email pipeline."""

from __future__ import annotations

import re
from dataclasses import dataclass
from datetime import date
from pathlib import Path

import anthropic

from .beautify import beautify
from .config import Config
from .discover import discover_brief
from .emailer import derive_subject, send_newsletter


@dataclass
class IssueResult:
    brief_markdown: str
    html: str
    subject: str
    html_path: Path
    brief_path: Path
    sent: int = 0


def _slugify(text: str) -> str:
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return slug or "ai-edge"


def generate_issue(cfg: Config, log=print) -> IssueResult:
    """Run discovery + beautify and save artifacts. Does not send."""
    client = anthropic.Anthropic(api_key=cfg.anthropic_api_key)

    log("Scouring the web for the latest AI material for leaders…")
    brief = discover_brief(client, cfg.topic, cfg.discovery_model)
    log("Research brief ready.")

    log("Applying the AI Edge Beautify skill…")
    html = beautify(client, brief, cfg.skill_dir, cfg.beautify_model)
    log("Polished HTML generated.")

    subject = derive_subject(html)
    stamp = date.today().isoformat()
    slug = _slugify(subject)
    html_path = cfg.output_dir / f"{stamp}-{slug}.html"
    brief_path = cfg.output_dir / f"{stamp}-{slug}.md"
    html_path.write_text(html)
    brief_path.write_text(brief)
    log(f"Saved {html_path}")

    return IssueResult(
        brief_markdown=brief,
        html=html,
        subject=subject,
        html_path=html_path,
        brief_path=brief_path,
    )


def run(cfg: Config, send: bool = True, log=print) -> IssueResult:
    """Generate an issue and optionally email it to the recipient list."""
    result = generate_issue(cfg, log=log)

    if send:
        log(f"Sending '{result.subject}' to {len(cfg.recipients)} recipient(s)…")
        send_newsletter(cfg, result.html, subject=result.subject)
        result.sent = len(cfg.recipients)
        log("Sent.")
    else:
        log("Skipping send (dry run). Open the saved HTML to preview.")

    return result
