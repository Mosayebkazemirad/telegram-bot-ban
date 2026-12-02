# Telegram Channel Auto-Ban on Leave Bot (Python)

A lightweight Telegram bot built with **`python-telegram-bot`** that monitors member status changes in a Telegram channel or group and automatically bans (`ban_chat_member`) any member who leaves (`left`), with optional support for a temporary goodbye/block notice.

---

## 1. Creating the Bot & Getting a Token

1. Open Telegram and search for **`@BotFather`**.
2. Send `/newbot` and follow the prompts to set a display name and a username ending in `bot` (e.g., `my_channel_guard_bot`).
3. Copy the **HTTP API Token** provided by `@BotFather` (formatted like `123456789:ABCdef...`).

> **Security Note:** Never commit your bot token directly into a public GitHub repository. Store it in an environment variable instead.

---

## 2. How the Code Works

* **Member Update Listener (`ChatMemberHandler`):** Listens specifically to `ChatMemberHandler.CHAT_MEMBER` updates by passing `allowed_updates=["chat_member"]` to `run_polling()`.
* **Leave Detection:** Compares `old_chat_member.status` and `new_chat_member.status`. When a user transitions from `"member"` to `"left"`, the bot triggers the ban action.
* **Auto-Ban Execution:** Calls `context.bot.ban_chat_member(chat_id=..., user_id=...)` wrapped in a `try / except` block so permission or API errors are logged without crashing the bot.
* **Channel Goodbye Notice Limitation:** Telegram bots cannot initiate direct messages (DMs) to users who have never started (`/start`) the bot. Because channel subscribers join the channel directly without interacting with the bot, sending a DM raises a `Forbidden` error. If a notice is desired, the bot can post a temporary message in the channel and delete it after a few seconds (or silently ban the user without sending a message).

---

## 3. Pushing the Project to GitHub

1. Create a new repository on **GitHub** (e.g., `telegram-leave-banner-bot`).
2. Add your bot script (e.g., `bot.py`), `README.md`, and a `requirements.txt` file containing:
   ```text
   python-telegram-bot

 * Initialize Git and push your files:
   git init
git add .
git commit -m "Initial commit: Telegram channel leave auto-ban bot"
git branch -M main
git remote add origin [https://github.com/YOUR_USERNAME/YOUR_REPO.git](https://github.com/YOUR_USERNAME/YOUR_REPO.git)
git push -u origin main

4. Deploying & Running on PythonAnywhere
Setup & First Run
 * Log in to PythonAnywhere, open the Consoles tab, and start a Bash console.
 * Clone your GitHub repository:
   git clone [https://github.com/YOUR_USERNAME/YOUR_REPO.git](https://github.com/YOUR_USERNAME/YOUR_REPO.git)
cd YOUR_REPO

 * Install dependencies:
   pip install --user -r requirements.txt

 * Run the bot using your token via an environment variable:
   TELEGRAM_BOT_TOKEN="YOUR_BOT_TOKEN" python3 bot.py

Channel Permissions Setup
 * Add the bot as an Administrator in your Telegram channel or group.
 * Grant the Ban Users permission (and Post Messages / Delete Messages if using temporary channel notices).
Stopping, Restarting & Troubleshooting
 * Stop the bot: Press Ctrl + C inside the active Bash console (or Ctrl + Z / close the console tab if needed).
 * Restart the bot: Run the start command again (or press ↑ and Enter in the console).
 * Conflict Error: Occurs when two instances of the bot run simultaneously with the same token. Close any duplicate consoles and keep only one running instance.
 * Free Tier Limitations: On a free PythonAnywhere account, Always-on tasks are unavailable and background console processes may eventually be stopped by the platform. Log files (such as bot.log) are not created automatically unless configured in your script. Wrapping main() in a while True loop with try / except and time.sleep(5) helps recover from transient code/network errors, though continuous 24/7 uptime requires a paid Always-on task or a dedicated VPS.

