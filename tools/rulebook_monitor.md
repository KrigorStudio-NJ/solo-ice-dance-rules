# Rulebook monitor (Krigor VPS)

Weekly check of the U.S. Figure Skating "Rulebook & Bylaws" page for a new rulebook edition, a new
"Summary of Corrections", or a changed rulebook PDF. On a rulebook change it re-runs
`build/skating-skills/verify.py` against the new PDF text and reports whether the published
Skating Skills pages still match the book word for word.

Location on the VPS: `/opt/rulebook-monitor/`

    rulebook_monitor.py   copy of tools/rulebook_monitor.py
    config.json           optional overrides (page_url, season, onedrive_remote, telegram_bot_token, telegram_chat_id)
    state.json            last seen documents and file signatures (atomic writes)
    lib/                  pypdf (pip --target, system Python untouched)
    repo/                 git clone of this repository (for verify.py)
    cache/                downloaded PDFs, extracted text, alert files
    logs/monitor.log      every run; logs/alerts.log — alerts only

Cron (root), Mondays 07:17 server time:

    17 7 * * 1 cd /opt/rulebook-monitor && /usr/bin/python3 rulebook_monitor.py >> logs/cron.log 2>&1

Alerts go to `logs/alerts.log`, to OneDrive `Krigor-Alerts/` (existing rclone remote `onedrive:`), and to
Telegram when `telegram_bot_token` + `telegram_chat_id` are set in config.json.

New season: when the alert says a rulebook for another season is on the page, run
`tools/ss_extract.py <new.pdf> <season>`, update `build/skating-skills/build.py`, build, `verify.py`, deploy,
then set `"season"` in config.json.
