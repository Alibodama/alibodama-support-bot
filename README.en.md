<!-- ALIBODAMA_PROJECT_PREVIEW -->
<div align="center">
  <img src="https://raw.githubusercontent.com/Alibodama/Alibodama/main/assets/projects/alibodama-support-bot.svg" width="100%" alt="alibodama support bot — ALIBODAMA project preview" />
</div>

# Alibodama Support Bot — Cloudflare Edition

[🇮🇷 فارسی](README.md)　|　[🇬🇧 English](README.en.md)

A Telegram support bot for Alibodama built for Cloudflare Workers, D1 and KV. It forwards user messages to an administrator, supports replies, FAQs and basic user/message records.

## Features

- Cloudflare Worker webhook endpoint
- D1 storage for users, messages and tickets
- KV for temporary interaction state
- Telegram webhook secret validation
- User-to-admin message forwarding and admin replies
- FAQ and links to official channels

## Cloudflare setup

### 1. Create resources

~~~bash
npm install
npx wrangler d1 create alibodama-support-db
npx wrangler kv namespace create KV
~~~

Copy the returned IDs into wrangler.jsonc:
- Set d1_databases[0].database_id to the D1 database ID.
- Set kv_namespaces[0].id to the KV namespace ID.

The repository intentionally contains placeholders, not account-specific Cloudflare resource IDs.

### 2. Configure variables and secrets

Set ADMIN_CHAT_ID in Cloudflare Worker variables to your own Telegram chat ID.

Add secrets without committing them:

~~~bash
npx wrangler secret put BOT_TOKEN
npx wrangler secret put WEBHOOK_SECRET
~~~

Never store BotFather tokens or webhook secrets in source control.

### 3. Initialize D1 and deploy

~~~bash
npx wrangler d1 execute alibodama-support-db --remote --file=./schema.sql
npx wrangler deploy
~~~

### 4. Register the Telegram webhook

After deployment, register the Worker URL ending in /telegram/webhook with Telegram's setWebhook API and configure the same webhook secret in the Worker.

## Optional standalone Python bot

bot.py is a separate aiogram long-polling implementation. It is not the Cloudflare Worker runtime. To run it locally, install requirements.txt and provide BOT_TOKEN and ADMIN_CHAT_ID through environment variables. Use a persistent DATABASE_PATH if the local SQLite history must survive restarts.

## Local checks

~~~bash
node --input-type=module --check < src/index.js
python -m py_compile bot.py
python -m unittest discover -s tests -v
~~~

## Security

- Use a unique bot token and rotate it if exposed.
- Keep BOT_TOKEN and WEBHOOK_SECRET in Cloudflare Secrets.
- Do not commit administrator identifiers or user records.
- Use HTTPS for the webhook.
- Back up D1 data according to your operational requirements.

---

<div align="center">
  <a href="https://github.com/Alibodama"><img src="https://img.shields.io/badge/ALIBODAMA-Developer%20Portfolio-15243B?style=for-the-badge&logo=github&logoColor=white" alt="ALIBODAMA Developer Portfolio" /></a>
  <br/><br/>
  <a href="https://github.com/Alibodama">GitHub Profile</a> · <a href="https://www.youtube.com/@alibodama">YouTube</a> · <a href="https://t.me/alibodama">Telegram</a>
  <br/>
  <sub>Part of the ALIBODAMA GitHub workspace. Existing project credits, upstream notices, and license terms remain applicable.</sub>
</div>
