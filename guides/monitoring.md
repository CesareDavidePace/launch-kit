# Uptime monitoring: know the moment your site goes down

**Time:** 5 minutes.

## What to monitor

| Monitor | Type | Why |
|---|---|---|
| `https://yourdomain.com` | HTTP(s) | The site responds |
| `https://yourdomain.com` contains a word from the homepage | Keyword | It responds **with the right page**, not an error page that returns 200 |
| Your API or backend, if any (`/health`) | HTTP(s) | The site can be up while the backend is down |
| Certificate and domain expiry | SSL / domain | Warns you weeks ahead |

## UptimeRobot

1. Sign up and create the monitors above at a 5-minute interval (the free minimum).
2. Under **Alert contacts**, add your email and, if you use them, Discord or Google Chat.
3. Optional: create a public **status page** and link it in your footer.

> ⚠️ **Commercial use.** Between 2024 and 2026 UptimeRobot's terms limited the free plan to personal use. The current pricing page says "personal and commercial projects". If your project makes money, re-read the terms the day you sign up. Otherwise use Better Stack (10 monitors, commercial use allowed) or self-host Uptime Kuma.

## Uptime Kuma (self-hosted)

It's in the [`docker-compose`](../self-host/). One rule: **don't run it on the same server as your site**, or it can't tell you when that server dies. Another small VPS or a Raspberry Pi at home works.
