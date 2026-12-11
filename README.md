<!-- ALIBODAMA_PROJECT_PREVIEW -->
<div align="center">
  <img src="https://raw.githubusercontent.com/Alibodama/Alibodama/main/assets/projects/alibodama-support-bot.svg" width="100%" alt="alibodama support bot — ALIBODAMA project preview" />
</div>

<div align="center">
  <a href="https://github.com/Alibodama"><img src="https://raw.githubusercontent.com/Alibodama/Alibodama/main/assets/repository-banner.svg" alt="ALIBODAMA Open Source" width="100%" /></a>
</div>

# 🤖 Alibodama Support Bot — Cloudflare Edition

[🇮🇷 فارسی](README.md)　|　[🇬🇧 English](README.en.md)

ربات پشتیبانی رسمی Alibodama که برای **Cloudflare Workers + D1 + KV** آماده شده است.

## ✨ امکانات

- ⚡ اجرا روی Cloudflare Workers بدون VPS
- 📦 ذخیره کاربران و پیام‌ها در Cloudflare D1
- 🧠 نگهداری وضعیت پاسخ ادمین با Cloudflare KV
- 📩 ارسال خودکار پیام کاربران به ادمین
- 💬 پاسخ سریع ادمین با دکمه «پاسخ به کاربر»
- 🔒 بستن تیکت
- 📊 دستورهای `/stats` و `/users`
- ❓ FAQ و منوی دکمه‌ای
- 📺 لینک یوتیوب، 📢 کانال تلگرام و 💻 GitHub
- 🛡️ محافظت Webhook با `secret_token`
- 🌐 مناسب Webhook و اجرای Serverless
- 🐘 بدون نیاز به SQLite یا VPS

## 🏗️ ساختار

```
.
├── src/
│   └── index.js
├── schema.sql
├── wrangler.jsonc
├── package.json
├── .dev.vars.example
└── README.md
```

## ☁️ Cloudflare

این نسخه از D1 و KV استفاده می‌کند. برای استقرار واقعی باید D1 و KV را در حساب Cloudflare خودت بسازی و شناسه‌های آن‌ها را در wrangler.jsonc قرار بدهی.

### ساخت منابع و تنظیمات لازم

ابتدا منابع را بساز:

~~~bash
npx wrangler d1 create alibodama-support-db
npx wrangler kv namespace create KV
~~~

خروجی دستورها شامل شناسه‌های منابع است. مقدارهای `database_id` و `id` را در `wrangler.jsonc` با شناسه‌های واقعی جایگزین کن. مقدارهای نمونه عمداً placeholder هستند و بدون این مرحله Deploy کامل نمی‌شود.

سپس Secretهای لازم را ثبت کن:

```
BOT_TOKEN=توکن جدید BotFather
WEBHOOK_SECRET=یک مقدار تصادفی قوی
```

شناسهٔ چت مدیر را به‌صورت متغیر `ADMIN_CHAT_ID` در Cloudflare Worker settings تنظیم کن؛ این شناسه در مخزن عمومی ذخیره نمی‌شود.

**توکن Telegram را داخل GitHub commit نکن.**

## 🗄️ D1

ساختار دیتابیس در `schema.sql` قرار دارد:

- `users`
- `messages`
- `tickets`

D1 از SQL/SQLite استفاده می‌کند و Worker از binding با نام `DB` به دیتابیس دسترسی دارد. [مستندات Cloudflare D1](https://developers.cloudflare.com/d1/)

## 🔑 KV

KV با binding به نام `KV` استفاده می‌شود تا وضعیت «پاسخ دادن ادمین به یک کاربر» موقتاً ذخیره شود. Cloudflare KV برای داده‌های key-value و binding داخل Worker طراحی شده است. [مستندات Cloudflare KV](https://developers.cloudflare.com/kv/)

## 🚀 Deploy

بعد از اتصال Cloudflare به پروژه:

```bash
npm install
npx wrangler deploy
npx wrangler d1 execute alibodama-support-db --remote --file=./schema.sql
```

برای جزئیات، [مستندات اجرای D1 با Wrangler](https://developers.cloudflare.com/d1/wrangler-commands/).

## 🔐 تنظیم Webhook

بعد از Deploy، آدرس Worker را به‌عنوان Webhook ربات ثبت کن:

```
https://YOUR-WORKER.workers.dev/telegram/webhook
```

Webhook باید HTTPS باشد و Telegram از طریق `setWebhook` آپدیت‌ها را به Worker ارسال می‌کند. همچنین `secret_token` باعث می‌شود Worker فقط درخواست‌هایی را که Secret درست دارند قبول کند. [Telegram Bot API — setWebhook](https://core.telegram.org/bots/api#setwebhook)

## 👨‍💻 دستورات ادمین

```
/reply USER_ID متن پاسخ
/stats
/users
/cancel
```

همچنین هنگام دریافت پیام جدید، ربات برای ادمین دکمه **💬 پاسخ به کاربر** نمایش می‌دهد؛ با زدن آن، پیام بعدی ادمین مستقیماً برای همان کاربر ارسال می‌شود.

## ⚠️ امنیت

توکن ربات را در GitHub، README، کد یا پیام عمومی قرار نده. هر کسی توکن BotFather را داشته باشد می‌تواند کنترل کامل ربات را در اختیار بگیرد. [Telegram Bot API](https://core.telegram.org/bots/api)

اگر توکن قبلی در جایی عمومی شده، از BotFather آن را باطل و یک توکن جدید ایجاد کن.

## 🇬🇧 English

Cloudflare Workers based Telegram support bot for Alibodama with D1 database, KV state storage, webhook security, automatic user-to-admin forwarding, admin replies, FAQ, statistics and GitHub/YouTube/Telegram links.

---

<div align="center">
  <a href="https://github.com/Alibodama"><img src="https://img.shields.io/badge/ALIBODAMA-Developer%20Portfolio-15243B?style=for-the-badge&logo=github&logoColor=white" alt="ALIBODAMA Developer Portfolio" /></a>
  <br/><br/>
  <a href="https://github.com/Alibodama">GitHub Profile</a> · <a href="https://www.youtube.com/@alibodama">YouTube</a> · <a href="https://t.me/alibodama">Telegram</a>
  <br/>
  <sub>Part of the ALIBODAMA GitHub workspace. Existing project credits, upstream notices, and license terms remain applicable.</sub>
</div>
