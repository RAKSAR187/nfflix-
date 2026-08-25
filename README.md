# Remove Forbidden Files Telegram Bot

This repository contains a simple Telegram bot (Python) that automatically deletes messages in group chats when a member sends a file with one of the following forbidden extensions:

- .exe
- .bat
- .cmd
- .apk
- .msi
- .scr
- .dll
- .jar
- .vbs
- .ps1

Files added
- bots/remove_forbidden_files_bot.py — main bot code (uses polling)
- .env.example — example environment file
- .gitignore — ignores local .env

Requirements
- Python 3.9+
- python-telegram-bot v20+

Install

pip install python-telegram-bot --upgrade

Setup
1. Create a bot and get a token from BotFather. If you shared a token publicly, revoke it and generate a new one.
2. Do NOT commit your token to the repository. Use environment variables or GitHub Secrets.
   - Locally: create a `.env` file from `.env.example` or export TELEGRAM_TOKEN in your shell.
   - On GitHub Actions: add repository secret `TELEGRAM_TOKEN` under Settings → Secrets and variables → Actions.
3. Make the bot an admin in the group with the "Delete messages" permission.

Run (local)

# set env var (Linux/macOS)
export TELEGRAM_TOKEN="your_token_here"
python bots/remove_forbidden_files_bot.py

Notes and limitations
- This implementation checks the filename extension only. A file named with a forbidden extension will be deleted. If you need stricter detection, consider checking MIME type, downloading the file to inspect headers, or using antivirus/file-type detection.
- The bot uses long-polling (simple to run). If you prefer webhooks, modify the code to use `app.run_webhook(...)` and provide a TLS-enabled endpoint.
- The bot must be admin in the group to delete messages.
