"""Send the generated HTML newsletter to the recipient list via Resend."""

from __future__ import annotations

import re

import resend

from .config import Config, Recipient


def derive_subject(html: str, fallback: str = "The AI Edge") -> str:
    """Pull a subject line from the article's hero title (or <title>)."""
    # Prefer the editorial hero headline; strip any inline tags like <em>.
    match = re.search(
        r'class="hero-title"[^>]*>(.*?)</h1>', html, flags=re.DOTALL | re.IGNORECASE
    )
    if not match:
        match = re.search(r"<title>(.*?)</title>", html, flags=re.DOTALL | re.IGNORECASE)
    if not match:
        return fallback
    text = re.sub(r"<[^>]+>", "", match.group(1))
    text = re.sub(r"\s+", " ", text).strip()
    return text or fallback


def _format_address(r: Recipient) -> str:
    return f"{r.name} <{r.email}>" if r.name else r.email


def send_newsletter(cfg: Config, html: str, subject: str | None = None) -> list[dict]:
    """Send the HTML to every recipient. Returns the list of Resend responses.

    Each recipient gets their own send so no one sees the others' addresses.
    """
    resend.api_key = cfg.resend_api_key
    subject = subject or derive_subject(html)

    results: list[dict] = []
    for recipient in cfg.recipients:
        params: dict = {
            "from": cfg.from_address,
            "to": [_format_address(recipient)],
            "subject": subject,
            "html": html,
        }
        if cfg.reply_to:
            params["reply_to"] = cfg.reply_to
        results.append(resend.Emails.send(params))
    return results
