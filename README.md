# The AI Edge — Newsletter Agent

An AI agent that **scours the web for the latest AI resource material for
leaders**, formats it into a polished, publication-ready article using the
**AI Edge Beautify skill**, and **emails the newsletter** to a curated group.

```
 discover (Claude + web search)  →  beautify (AI Edge skill → HTML)  →  email (Resend)
```

- **Discover** — Claude uses the built-in web search tool to find the freshest,
  highest-value AI material for executives, verifies it against sources, and
  writes a structured editorial brief.
- **Beautify** — The bundled `theailedgebeautifyskill` turns that brief into a
  self-contained HTML article in the AI Edge design system (Playfair Display +
  DM Sans, warm pastel palette, inline SVG diagrams).
- **Email** — The HTML is sent to each recipient via Resend.

Powered by `claude-opus-4-8`.

## Setup

1. **Install dependencies** (Python 3.10+):
   ```bash
   pip install -r requirements.txt
   ```

2. **Configure secrets** — copy `.env.example` to `.env` and fill in:
   - `ANTHROPIC_API_KEY` — from the Anthropic Console.
   - `RESEND_API_KEY` — from <https://resend.com/api-keys>.
   - `NEWSLETTER_FROM` — a sender on a domain you've verified in Resend,
     e.g. `The AI Edge <news@yourdomain.com>`.

3. **Add recipients** — copy the example and edit:
   ```bash
   cp config/recipients.example.json config/recipients.json
   ```
   Entries can be plain strings or `{ "email": ..., "name": ... }` objects.
   (`config/recipients.json` is gitignored.)

## Usage

Preview an issue without sending (generates and saves HTML to `outputs/`):
```bash
python -m newsletter_agent.cli preview
```

Open the saved HTML file in a browser to check it, then send for real:
```bash
python -m newsletter_agent.cli send
```

Override the research focus for a one-off issue:
```bash
python -m newsletter_agent.cli send --topic "AI governance for boards"
```

Each recipient is emailed individually, so no one sees the others' addresses.

## Scheduled sending (GitHub Actions)

`.github/workflows/newsletter.yml` runs every Monday at 13:00 UTC and can also
be triggered manually (with a `send`/`preview` choice). Add these repository
secrets (Settings → Secrets and variables → Actions):

| Secret | Value |
| --- | --- |
| `ANTHROPIC_API_KEY` | Anthropic API key |
| `RESEND_API_KEY` | Resend API key |
| `NEWSLETTER_FROM` | Verified sender, e.g. `The AI Edge <news@yourdomain.com>` |
| `NEWSLETTER_REPLY_TO` | *(optional)* reply-to address |
| `NEWSLETTER_RECIPIENTS_JSON` | The recipient list as an inline JSON array |

`NEWSLETTER_RECIPIENTS_JSON` keeps the recipient list out of the repo — it
takes precedence over `config/recipients.json` when set. Example value:
```json
[{"email":"ceo@example.com","name":"Alex"},"board@example.com"]
```

Adjust the `cron` line in the workflow to change the cadence.

## Layout

```
newsletter_agent/
  config.py     # env + recipient loading
  discover.py   # web-search research → editorial brief
  beautify.py   # AI Edge skill → self-contained HTML
  emailer.py    # Resend delivery
  pipeline.py   # discover → beautify → (save) → email
  cli.py        # `preview` / `send` commands
skills/theailedgebeautifyskill/   # the bundled beautify skill
config/recipients.example.json
.github/workflows/newsletter.yml  # weekly cron + manual trigger
```

## Notes & customization

- **Cadence / cost** — each run makes two Claude calls (research + beautify)
  plus web searches. Run on a weekly or biweekly schedule to keep it economical.
- **Design system** — the look is defined entirely by the bundled skill in
  `skills/theailedgebeautifyskill/`. Edit `SKILL.md` / `references/design-tokens.md`
  to evolve the house style.
- **Deliverability** — verify your sending domain in Resend (SPF/DKIM) so the
  newsletters land in inboxes rather than spam.
