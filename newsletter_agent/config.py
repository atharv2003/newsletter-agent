"""Configuration loading for the newsletter agent.

All secrets and tunables come from environment variables (see .env.example),
with the recipient list living in a JSON file so it can be edited without
touching code.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from pathlib import Path

# Load a .env file if python-dotenv is installed. It's optional — in CI the
# variables come straight from the environment / GitHub secrets.
try:
    from dotenv import load_dotenv

    load_dotenv()
except ImportError:  # pragma: no cover - dotenv is a convenience, not required
    pass

ROOT = Path(__file__).resolve().parent.parent

# claude-opus-4-8 is Anthropic's most capable model — the right default for
# both curation quality and the design-heavy beautify step.
DEFAULT_MODEL = "claude-opus-4-8"


class ConfigError(RuntimeError):
    """Raised when required configuration is missing."""


@dataclass
class Recipient:
    email: str
    name: str | None = None


@dataclass
class Config:
    anthropic_api_key: str
    resend_api_key: str
    from_address: str
    recipients: list[Recipient]
    reply_to: str | None = None
    # Topic the agent scours the web for. Override via env for a different beat.
    topic: str = (
        "the latest AI resources, research, tools, and strategy guidance "
        "most useful to senior business and technology leaders"
    )
    discovery_model: str = DEFAULT_MODEL
    beautify_model: str = DEFAULT_MODEL
    # Where generated HTML newsletters are written.
    output_dir: Path = field(default=ROOT / "outputs")
    skill_dir: Path = field(default=ROOT / "skills" / "theailedgebeautifyskill")

    @classmethod
    def load(cls, recipients_path: str | os.PathLike | None = None) -> "Config":
        anthropic_api_key = os.environ.get("ANTHROPIC_API_KEY", "").strip()
        if not anthropic_api_key:
            raise ConfigError(
                "ANTHROPIC_API_KEY is not set. Add it to your environment or .env file."
            )

        resend_api_key = os.environ.get("RESEND_API_KEY", "").strip()
        if not resend_api_key:
            raise ConfigError(
                "RESEND_API_KEY is not set. Add it to your environment or .env file."
            )

        from_address = os.environ.get("NEWSLETTER_FROM", "").strip()
        if not from_address:
            raise ConfigError(
                "NEWSLETTER_FROM is not set (e.g. 'The AI Edge <news@yourdomain.com>')."
            )

        recipients = _load_recipients(recipients_path)
        if not recipients:
            raise ConfigError(
                "No recipients found. Populate config/recipients.json (see "
                "config/recipients.example.json)."
            )

        topic = os.environ.get("NEWSLETTER_TOPIC", "").strip()

        cfg = cls(
            anthropic_api_key=anthropic_api_key,
            resend_api_key=resend_api_key,
            from_address=from_address,
            recipients=recipients,
            reply_to=os.environ.get("NEWSLETTER_REPLY_TO", "").strip() or None,
        )
        if topic:
            cfg.topic = topic
        cfg.output_dir.mkdir(parents=True, exist_ok=True)
        return cfg


def _load_recipients(recipients_path: str | os.PathLike | None) -> list[Recipient]:
    # In CI the recipient list (which is PII) is best supplied as a secret via
    # NEWSLETTER_RECIPIENTS_JSON — an inline JSON array — instead of a file.
    inline = os.environ.get("NEWSLETTER_RECIPIENTS_JSON", "").strip()
    if inline:
        return _parse_recipients(json.loads(inline))

    if recipients_path is None:
        recipients_path = os.environ.get(
            "NEWSLETTER_RECIPIENTS", ROOT / "config" / "recipients.json"
        )
    path = Path(recipients_path)
    if not path.exists():
        return []

    return _parse_recipients(json.loads(path.read_text()))


def _parse_recipients(data: list) -> list[Recipient]:
    # Accept either ["a@b.com", ...] or [{"email": "a@b.com", "name": "A"}, ...]
    recipients: list[Recipient] = []
    for entry in data:
        if isinstance(entry, str):
            recipients.append(Recipient(email=entry))
        elif isinstance(entry, dict) and entry.get("email"):
            recipients.append(Recipient(email=entry["email"], name=entry.get("name")))
    return recipients
