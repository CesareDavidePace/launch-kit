# 🚀 launch-kit

**Everything you need to launch a website or online service for $0, in the order you need it.**

[![Checks](https://github.com/cesaredavidepace/launch-kit/actions/workflows/check.yml/badge.svg)](https://github.com/cesaredavidepace/launch-kit/actions/workflows/check.yml)
[![Launched with launch-kit](https://img.shields.io/badge/launched%20with-launch--kit-0b7285)](#built-with-launch-kit)

44 tools · 6 recipes · every limit checked on the official pricing page (last full pass: December 2026) · no affiliate links, no sponsors

This is not another list of 300 links. Each need has **one recommended pick** and a couple of alternatives at most, with:

- **the free-plan limits**, and the date someone last checked them on the official page;
- **the gotchas** worth knowing up front: Resend's free plan is 3,000 emails a month but only 100 a day, Vercel Hobby bans commercial use, Supabase pauses free projects after a week of inactivity;
- **when you'll outgrow the free plan**, and what the next step costs;
- **a setup guide** that takes minutes, not an afternoon;
- **where each company is based**, because if your users are in Europe, GDPR matters;
- **whether Claude can run it for you**: which tools have an MCP server, and a link to every API.

**Three ways to use it**

| | |
|---|---|
| 🍳 **Pick a recipe** | A ready-made stack for your kind of project, with costs at 1k, 10k and 100k visits. [Recipes ↓](#recipes) |
| 🔎 **Browse and filter** | Only EU-based tools, only commercial use, only with an MCP server... [Open the site](https://cesaredavidepace.github.io/launch-kit/) |
| 🤖 **Let Claude set it up** | The launch-kit skill asks about your project, proposes the stack and configures it through MCP. [Install the skill ↓](#claude-skill) |

---

## Recipes

Pick the one closest to your project and follow it top to bottom. Each step links to its setup guide.

<!-- BEGIN:recipes -->

### Static site or landing page

*A portfolio, a product page, a docs site, an event page.*

1. **Domain & DNS** → [Cloudflare DNS](guides/domain-and-dns.md)
2. **Code & CI** → [GitHub](https://github.com/)
3. **Website hosting** → [Cloudflare Pages](guides/hosting.md)
4. **Email on your domain (receive)** → [Cloudflare Email Routing](guides/email.md)
5. **Visitor analytics** → [Umami](guides/analytics.md)
6. **Uptime monitoring** → [UptimeRobot](guides/monitoring.md)
7. **Search engines** → [Google Search Console](guides/search-engines.md)
8. **Speed & Core Web Vitals** → [PageSpeed Insights](guides/search-engines.md)
9. **Security checks** → [MDN HTTP Observatory](guides/security.md)
10. **Forms & feedback** → [Tally](guides/feedback.md)

**Optional:** [Brevo](https://www.brevo.com/), [Cloudinary](https://cloudinary.com/), [Pagefind](https://pagefind.app/), [Buffer](https://buffer.com/)

> 💡 Not released yet (a game, an app, a product coming soon)? Add Brevo as a waitlist in phase 1: the mailing list is what the page is for.

| Visits/month | 1,000 | 10,000 | 100,000 |
|---|---|---|---|
| **Monthly cost** | $0 | $0 | ~$20/mo: Umami Cloud passes 100,000 events (or self-host it for the price of a small VPS) |

### Free web tool

*A calculator, a map, a generator: free to use, no login, the goal is reach.*

1. **Domain & DNS** → [Cloudflare DNS](guides/domain-and-dns.md)
2. **Code & CI** → [GitHub](https://github.com/)
3. **Website hosting** → [Cloudflare Pages](guides/hosting.md)
4. **Email on your domain (receive)** → [Cloudflare Email Routing](guides/email.md)
5. **Visitor analytics** → [Umami](guides/analytics.md)
6. **Session recordings & heatmaps** → [Microsoft Clarity](guides/session-recordings.md)
7. **Cookie consent** → [CookieConsent (orestbida)](gdpr/README.md)
8. **Uptime monitoring** → [UptimeRobot](guides/monitoring.md)
9. **Error tracking** → [Sentry](guides/error-tracking.md)
10. **Search engines** → [Google Search Console](guides/search-engines.md)
11. **Forms & feedback** → [Tally](guides/feedback.md)
12. **Social media scheduling** → [Buffer](guides/social-media.md)

**Optional:** [Google Gemini API](https://ai.google.dev/), [cron-job.org](https://cron-job.org/), [Featurebase](https://www.featurebase.app/)

| Visits/month | 1,000 | 10,000 | 100,000 |
|---|---|---|---|
| **Monthly cost** | $0 | $0 | ~$20/mo for Umami Cloud; Clarity stays free; watch Sentry's 5,000 errors |

### SaaS with login and payments

*A web app people sign up for and pay monthly.*

1. **Domain & DNS** → [Cloudflare DNS](guides/domain-and-dns.md)
2. **Code & CI** → [GitHub](https://github.com/)
3. **Website hosting** → [Cloudflare Pages](guides/hosting.md)
4. **Database & login** → [Supabase](guides/database-and-login.md)
5. **File storage & backups** → [Cloudflare R2](https://www.cloudflare.com/developer-platform/products/r2/)
6. **Email on your domain (receive)** → [Cloudflare Email Routing](guides/email.md)
7. **Automatic emails (send)** → [Resend](guides/email.md)
8. **Visitor analytics** → [Umami](guides/analytics.md)
9. **Session recordings & heatmaps** → [PostHog](guides/session-recordings.md)
10. **Cookie consent** → [CookieConsent (orestbida)](gdpr/README.md)
11. **Uptime monitoring** → [UptimeRobot](guides/monitoring.md)
12. **Error tracking** → [Sentry](guides/error-tracking.md)
13. **Security checks** → [MDN HTTP Observatory](guides/security.md)
14. **Security checks** → [Dependabot](guides/security.md)
15. **Search engines** → [Google Search Console](guides/search-engines.md)
16. **Newsletter** → [Brevo](guides/newsletter.md)
17. **Live chat & support** → [Crisp](https://crisp.chat/)
18. **Public roadmap & changelog** → [Featurebase](https://www.featurebase.app/)
19. **Payments** → [Stripe](https://stripe.com/)
20. **Scheduled jobs (cron)** → [cron-job.org](https://cron-job.org/)

**Optional:** [Cloudflare Workers](https://workers.cloudflare.com/), [Stripe Managed Payments](https://stripe.com/managed-payments), [Clerk](https://clerk.com/), [Neon](https://neon.com/), [Cloudinary](https://cloudinary.com/), [Google Gemini API](https://ai.google.dev/), [Buffer](https://buffer.com/)

> 💡 Framework that needs a server (Next.js with server rendering, middleware or server actions)? Swap Cloudflare Pages for Cloudflare Workers.

> 💡 Point Supabase Auth at Resend over SMTP before launch: the built-in sender is for testing only.

> 💡 Selling digital products and don't want to handle VAT? Stripe Managed Payments is the merchant of record, for 3.5% more.

| Visits/month | 1,000 | 10,000 | 100,000 |
|---|---|---|---|
| **Monthly cost** | $0, as long as the project gets daily activity (Supabase pauses idle free projects) | ~$25–50/mo: Supabase Pro so it never pauses, Resend Pro once signups pass 100 emails on a busy day, +$5 for Workers Paid if you use Workers | ~$90–100/mo: Supabase Pro, Resend Pro, Umami Pro, Sentry Team; +$45 for Crisp once 100 customers have written in; +$5 for Workers Paid if you use it; PostHog past 1M events; Stripe fees on top of revenue |

### Sell a course, ebook or template

*A landing page that sells a digital product, without handling VAT yourself.*

1. **Domain & DNS** → [Cloudflare DNS](guides/domain-and-dns.md)
2. **Code & CI** → [GitHub](https://github.com/)
3. **Website hosting** → [Cloudflare Pages](guides/hosting.md)
4. **Email on your domain (receive)** → [Cloudflare Email Routing](guides/email.md)
5. **Visitor analytics** → [Umami](guides/analytics.md)
6. **Uptime monitoring** → [UptimeRobot](guides/monitoring.md)
7. **Search engines** → [Google Search Console](guides/search-engines.md)
8. **Speed & Core Web Vitals** → [PageSpeed Insights](guides/search-engines.md)
9. **Newsletter** → [Brevo](guides/newsletter.md)
10. **Payments** → [Stripe Managed Payments](https://stripe.com/managed-payments)
11. **Forms & feedback** → [Tally](guides/feedback.md)

**Optional:** [Stripe](https://stripe.com/), [Buffer](https://buffer.com/), [Cloudinary](https://cloudinary.com/), [Featurebase](https://www.featurebase.app/)

> 💡 Stripe Managed Payments is the merchant of record: it sells to your buyers and handles VAT in 80+ countries, for 3.5% on top of card fees. Plain Stripe is cheaper but leaves VAT to you.

> 💡 Selling to EU consumers: publish terms of sale, and at checkout ask buyers to agree that access starts now and they give up the 14-day withdrawal right.

> 💡 Where the course itself lives (videos, members area) is not covered by launch-kit: keep the platform you use.

> 💡 Export your customers, subscriptions and license keys from the payment provider regularly: if it closes or changes terms (as Lemon Squeezy did), moving payments is easy, rebuilding what lived on their side is not.

| Visits/month | 1,000 | 10,000 | 100,000 |
|---|---|---|---|
| **Monthly cost** | $0 plus fees per sale (card fee + 3.5%) | $0–9/mo: Brevo Starter once your list passes ~300 and you mail it in one go; fees per sale | ~$30/mo: Brevo Starter plus Umami Pro; fees per sale |

### Blog or newsletter

*Writing that grows an audience by email.*

1. **Domain & DNS** → [Cloudflare DNS](guides/domain-and-dns.md)
2. **Code & CI** → [GitHub](https://github.com/)
3. **Website hosting** → [Cloudflare Pages](guides/hosting.md)
4. **Email on your domain (receive)** → [Cloudflare Email Routing](guides/email.md)
5. **Visitor analytics** → [Umami](guides/analytics.md)
6. **Newsletter** → [Brevo](guides/newsletter.md)
7. **Forms & feedback** → [Tally](guides/feedback.md)
8. **Social media scheduling** → [Buffer](guides/social-media.md)
9. **Search engines** → [Google Search Console](guides/search-engines.md)
10. **Speed & Core Web Vitals** → [PageSpeed Insights](guides/search-engines.md)
11. **Site search** → [Pagefind](https://pagefind.app/)

**Optional:** [Cloudinary](https://cloudinary.com/), [MailerLite](https://www.mailerlite.com/), [Listmonk](https://listmonk.app/)

> 💡 Cost depends on the size of your list more than on visits: the free plan sends 300 emails a day, so a list of 2,000 goes out over 7 days unless you pay for Brevo Starter.

> 💡 Bringing an existing list? Import only people who agreed to receive your emails, keep the proof, and consider a short re-confirmation email first.

> 💡 Listmonk saves money only with a cheap SMTP such as Amazon SES: through Brevo or Resend it keeps their daily limits. It also needs a server and the command line.

| Visits/month | 1,000 | 10,000 | 100,000 |
|---|---|---|---|
| **Monthly cost** | $0 | $0–9/mo: Brevo Starter once your list passes ~300 and you mail it in one go | ~$30/mo and up: Brevo Starter (its price grows with emails sent) plus Umami Pro (or self-host Umami) |

### Backend for a mobile app

*An iOS/Android app that needs accounts, data, file uploads and crash reports.*

1. **Code & CI** → [GitHub](https://github.com/)
2. **Database & login** → [Supabase](guides/database-and-login.md)
3. **File storage & backups** → [Cloudflare R2](https://www.cloudflare.com/developer-platform/products/r2/)
4. **Automatic emails (send)** → [Resend](guides/email.md)
5. **Error tracking** → [Sentry](guides/error-tracking.md)
6. **Session recordings & heatmaps** → [PostHog](guides/session-recordings.md)
7. **Uptime monitoring** → [UptimeRobot](guides/monitoring.md)
8. **Live chat & support** → [Crisp](https://crisp.chat/)
9. **Scheduled jobs (cron)** → [cron-job.org](https://cron-job.org/)

**Optional:** [Clerk](https://clerk.com/), [Neon](https://neon.com/), [Google Gemini API](https://ai.google.dev/), [Stripe](https://stripe.com/)

> 💡 Selling subscriptions or digital content inside an iOS or Android app? Apple and Google require their in-app purchase systems; Stripe only fits web sales (or a link-out on the US App Store).

> 💡 Costs grow with active users and API requests more than with visits: read the 1k/10k/100k columns as monthly active users.

> 💡 Web-only items in the checklist (sitemap, cookie banner, PageSpeed) don't apply; App Store privacy labels and in-app account deletion do.

| Visits/month | 1,000 | 10,000 | 100,000 |
|---|---|---|---|
| **Monthly cost** | $0 (but the free Supabase project pauses after a week with no requests) | ~$25/mo: Supabase Pro | ~$75–100/mo: Supabase Pro, Sentry Team, Resend Pro; PostHog pay-as-you-go past 1M events |

<sub>Visits are per month; analytics counts about 3 events per visit. The domain itself (about €10–15 a year) is not included. Prices are list prices before tax, from the next_tier field of each tool.</sub>

<!-- END:recipes -->

## All tools, phase by phase

```
Phase 0 · Foundations  →  domain · code · hosting · database & login · storage · email · images · AI · cron
Phase 1 · Launch       →  analytics · recordings · uptime · errors · search engines · speed · consent · security
Phase 2 · Growth       →  newsletter · social · feedback · chat · payments · site search · roadmap
```

Go phase by phase. Within each phase, rows are in the recommended order. Skip what you don't need.

<!-- BEGIN:tools -->

## Phase 0 — Foundations

**When:** Day zero, before anything else. Domain, code, hosting, data and email. Without these there is nothing to launch.

| Need | Recommended | Free plan | Watch out | Commercial use | 🤖 Claude / API | Verified |
|---|---|---|---|---|---|---|
| **Domain & DNS**<br><sub>Free, fast DNS with automatic HTTPS, and it unlocks Pages, Email Routing and R2 in the same dashboard.</sub> | [Cloudflare DNS](https://www.cloudflare.com/) · [guide](guides/domain-and-dns.md)<br><sub>☁️ hosted</sub> | DNS, proxy/CDN, Universal SSL, DDoS protection and a basic WAF on the Free plan<br>70 rules and 10,000 bulk redirects<br>Buy the domain anywhere; Cloudflare Registrar sells it at cost, with no markup | Email Routing only works if the domain's nameservers point to Cloudflare<br>Free plan support is community forums and docs only<br>The terms forbid collecting card details on a site served on the Free plan: take payments on a hosted page such as Stripe Checkout | ✅ | ✅ [MCP](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) · [API](https://developers.cloudflare.com/api/) | ✓ 2026-12-03 |
| **Code & CI**<br><sub>Unlimited repositories, and Actions to run tests, deploys and scheduled jobs.</sub> | [GitHub](https://github.com/)<br><sub>☁️ hosted</sub> | Unlimited public and private repositories<br>Actions free on public repositories with standard runners<br>Private repositories: $12 of included Actions compute per month | Since October 2026 the private-repo allowance is a dollar amount, not minutes: macOS and larger runners burn it much faster | ✅ | ✅ [MCP](https://github.com/github/github-mcp-server) · [API](https://docs.github.com/en/rest) | ✓ 2026-12-03 |
| **Website hosting**<br><sub>Unlimited bandwidth on the free plan and commercial use allowed: the default for a static site or a single-page app.</sub> | [Cloudflare Pages](https://pages.cloudflare.com/) · [guide](guides/hosting.md)<br><sub>☁️ hosted</sub> | 500 builds per month, 1 build at a time<br>Unlimited sites, static requests and bandwidth<br>100 custom domains per project | Pages Functions count against your Workers plan quota<br>25 MiB maximum per file<br>Static output only (plus small Functions): a Next.js app with server rendering, middleware or server actions belongs on Cloudflare Workers | ✅ | ✅ [MCP](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) · [API](https://developers.cloudflare.com/api/) | ✓ 2026-12-03 |
| **Database & login**<br><sub>Postgres, login, file storage and realtime in one project, with a generous auth allowance.</sub> | [Supabase](https://supabase.com/) · [guide](guides/database-and-login.md)<br><sub>☁️ hosted or 🖥️ self-hosted</sub> | 2 active projects<br>500 MB database per project, 1 GB file storage, 5 GB egress<br>50,000 monthly active users for auth | Free projects pause after 1 week of inactivity and stay offline until you resume them<br>No automatic backups on the free plan: export your data yourself<br>The built-in auth email sender sends 2 emails an hour, only to your team: set custom SMTP (e.g. Resend) before real users sign up | ✅ | ✅ [MCP](https://supabase.com/docs/guides/getting-started/mcp) · [API](https://supabase.com/docs/reference/api/introduction) | ✓ 2026-12-03 |
| **File storage & backups**<br><sub>S3-compatible storage with zero egress fees: user uploads, images and off-site backups.</sub> | [Cloudflare R2](https://www.cloudflare.com/developer-platform/products/r2/)<br><sub>☁️ hosted</sub> | 10 GB-month of storage<br>1 million Class A (write) and 10 million Class B (read) operations per month<br>Egress free | The free tier only covers Standard storage, not Infrequent Access<br>Requires a payment method on file to enable R2 | ✅ | ✅ [MCP](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) · [API](https://developers.cloudflare.com/r2/api/) | ✓ 2026-12-03 |
| **Email on your domain (receive)**<br><sub>hello@yourdomain.com delivered to your Gmail, free, in five minutes.</sub> | [Cloudflare Email Routing](https://www.cloudflare.com/developer-platform/products/email-routing/) · [guide](guides/email.md)<br><sub>☁️ hosted</sub> | Custom addresses and forwarding<br>Up to 200 rules and 200 destination addresses<br>Messages up to 25 MiB | It receives and forwards, it does not send: to reply as hello@yourdomain.com you need an SMTP (Resend or Brevo)<br>Requires Cloudflare to manage the domain's DNS | ✅ | ✅ [MCP](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) · [API](https://developers.cloudflare.com/api/) | ✓ 2026-12-03 |
| **Automatic emails (send)**<br><sub>The simplest API for confirmations, password resets and notifications.</sub> | [Resend](https://resend.com/) · [guide](guides/email.md)<br><sub>☁️ hosted</sub> | 3,000 emails per month, max 100 per day<br>3 verified domains<br>Marketing email to up to 1,000 contacts | The daily cap is the one that bites: 100 emails, reset at midnight UTC<br>Received emails count toward the quota too | ✅ | ✅ [MCP](https://resend.com/docs/mcp-server) · [API](https://resend.com/docs/api-reference/introduction) | ✓ 2026-12-03 |
| **Image optimization & CDN**<br><sub>Upload once, get every image resized, converted to WebP/AVIF and served from a CDN by changing the URL.</sub> | [Cloudinary](https://cloudinary.com/)<br><sub>☁️ hosted</sub> | 25 credits per rolling 30 days, shared between storage, bandwidth and transformations<br>1 credit = 1 GB storage, or 1 GB bandwidth, or 1,000 transformations | Credits are shared: a traffic spike on big images eats the storage budget too<br>On a static site, pre-resizing images at build time costs nothing and may be all you need | ✅ | ✅ [MCP](https://cloudinary.com/documentation/cloudinary_llm_mcp) · [API](https://cloudinary.com/documentation/image_upload_api_reference) | ✓ 2026-12-03 |
| **AI API**<br><sub>Free access to capable models with just an API key from AI Studio, for summaries, classification or a chat feature.</sub> | [Google Gemini API](https://ai.google.dev/)<br><sub>☁️ hosted</sub> | Free tier on eligible models (Flash and Flash-Lite), within per-project limits on requests per minute, tokens per minute and requests per day<br>Your exact limits are shown in AI Studio | Free-tier quotas have been cut sharply before and differ per model: design for 429 errors<br>Daily quotas reset at midnight Pacific time and apply per project, not per key<br>Read the terms on how prompts are used on unpaid services before sending user data | ✅ | [API](https://ai.google.dev/api) | ✓ 2026-12-03 |
| **Scheduled jobs (cron)**<br><sub>Calls a URL on a schedule (every minute to once a year): send digests, clean up data, keep caches warm.</sub> | [cron-job.org](https://cron-job.org/)<br><sub>☁️ hosted</sub> | Entirely free, unlimited jobs (fair use), as often as every minute<br>Email alert when a job starts failing | Requests time out after 30 seconds: the endpoint must answer fast and do heavy work in the background<br>Only the most recent runs are kept in the history | ✅ | [API](https://docs.cron-job.org/rest-api.html) | ✓ 2026-12-03 |

<details><summary>Alternatives</summary>

- **[Vercel (Hobby)](https://vercel.com/)** — website hosting (☁️ hosted). The smoothest option for Next.js, but the free plan is for personal projects only. **Free:** Free Hobby plan with monthly usage limits; if you exceed one, that feature stops until 30 days have passed. **Watch out:** The terms limit Hobby to 'personal or non-commercial use': a project that makes money belongs on Pro. **Commercial use:** ❌ personal only · **Claude:** ✅ [MCP](https://vercel.com/docs/agent-resources/vercel-mcp) · [API](https://vercel.com/docs/rest-api) · [pricing](https://vercel.com/docs/plans/hobby) · ✓ 2026-12-03
- **[Cloudflare Workers](https://workers.cloudflare.com/)** — website hosting (☁️ hosted). For apps that need a server (Next.js with login, SSR, middleware, API routes): runs them at the edge, commercial use allowed. **Free:** 100,000 requests a day, 10 ms of CPU per request; Static assets free and unlimited; Next.js 15/16 through the vinext plugin (beta) or the OpenNext adapter. **Watch out:** Past 100,000 requests in a day it returns errors until midnight UTC: move to Workers Paid before you get close; 10 ms of CPU per request on Free is tight for heavy server rendering, and middleware runs on every request: a SaaS with real users should plan on Workers Paid ($5/mo) from launch; Next.js support is an adapter, not Vercel: check the vinext/OpenNext compatibility list for the features you use; Validating license keys for a desktop app, CLI or extension? The daily count follows running installs, not visitors: cache a successful check on the device for a few days, and treat an error from your server as 'use the cached result', never as 'license invalid'. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) · [API](https://developers.cloudflare.com/api/) · [pricing](https://developers.cloudflare.com/workers/platform/pricing/) · ✓ 2026-12-03
- **[Neon](https://neon.com/)** — database & login (☁️ hosted). Serverless Postgres that scales to zero instead of pausing, with up to 100 free projects. **Free:** 100 projects, 10 branches each; 1 GB storage and 100 CU-hours of compute per project per month (20 GB total); 5 GB public network transfer. **Watch out:** Hitting the storage limit makes writes fail until you free space or upgrade; Scale-to-zero means a cold start of a moment on the first query after 5 idle minutes. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://neon.com/docs/ai/mcp) · [API](https://api-docs.neon.tech/reference/getting-started-with-neon-api) · [pricing](https://neon.com/docs/introduction/plans) · ✓ 2026-12-03
- **[Clerk](https://clerk.com/)** — database & login (☁️ hosted). Drop-in login, sign-up and user profile components if your database is elsewhere. **Free:** 50,000 monthly retained users per application (raised from 10,000 in February 2026); Unlimited applications. **Watch out:** Counts retained users: people who come back 24+ hours after signing up; Clerk branding on the components in the free plan. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://clerk.com/docs/guides/ai/mcp/clerk-mcp-server) · [API](https://clerk.com/docs/reference/backend-api) · [pricing](https://clerk.com/pricing) · ✓ 2026-12-03
- **[Brevo](https://www.brevo.com/)** — automatic emails (send) (☁️ hosted). EU-based; the same account handles transactional email and newsletters. **Free:** 300 emails per day (about 9,000 per month); Up to 100,000 contacts. **Watch out:** Brevo branding on free emails; Unused daily sends do not roll over. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://developers.brevo.com/docs/mcp-protocol) · [API](https://developers.brevo.com/) · [pricing](https://help.brevo.com/hc/en-us/articles/208580669) · ✓ 2026-12-03
- **[GitHub Actions (schedule)](https://docs.github.com/en/actions/writing-workflows/choosing-when-your-workflow-runs/events-that-trigger-workflows#schedule)** — scheduled jobs (cron) (☁️ hosted). Run real code on a schedule, not just ping a URL, with your secrets already in GitHub. **Free:** Free on public repositories; private repos use the monthly Actions allowance ($12 on Free, about 2,000 Linux minutes). **Watch out:** Not punctual: runs can start minutes late at busy times (especially on the hour), and 5 minutes is the shortest interval; Cron times are in UTC and only run on the default branch; Scheduled workflows are disabled after 60 days without activity in public repos. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://github.com/github/github-mcp-server) · [API](https://docs.github.com/en/rest/actions) · [pricing](https://docs.github.com/en/billing/concepts/product-billing/github-actions) · ✓ 2026-12-03

</details>


## Phase 1 — Launch

**When:** Before you tell anyone you exist. Know who visits and how they use the site, notice when it goes down or breaks, get found on Google, stay fast and stay legal.

| Need | Recommended | Free plan | Watch out | Commercial use | 🤖 Claude / API | Verified |
|---|---|---|---|---|---|---|
| **Visitor analytics**<br><sub>Cookieless analytics: no consent banner needed for stats, and a dashboard you understand at a glance.</sub> | [Umami](https://umami.is/) · [guide](guides/analytics.md)<br><sub>☁️ hosted or 🖥️ self-hosted</sub> | Cloud Hobby: up to 100,000 events per month, 1 website, 6 months of data<br>Self-hosted: free and unlimited, needs a server with PostgreSQL | On the free Cloud plan every pageview and custom event counts toward the 100,000<br>Self-hosted: never change APP_SECRET after the first start | ✅ | 🧩 [MCP (community)](https://github.com/Macawls/umami-mcp-server) · [API](https://umami.is/docs/api) | ✓ 2026-12-03 |
| **Session recordings & heatmaps**<br><sub>Watch real sessions and see heatmaps of where people click and how far they scroll, with no traffic limits.</sub> | [Microsoft Clarity](https://clarity.microsoft.com/) · [guide](guides/session-recordings.md)<br><sub>☁️ hosted</sub> | Free forever, no traffic limits, unlimited sites<br>Session recordings, click and scroll heatmaps, rage and dead click detection | Requires explicit consent in the EEA, UK and Switzerland: you need a cookie banner<br>Must not be used on sites targeting users under 18<br>Recordings are kept for 30 days | ✅ | ✅ [MCP](https://github.com/microsoft/clarity-mcp-server) · [API](https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-data-export-api) | ✓ 2026-12-03 |
| **Uptime monitoring**<br><sub>The largest free plan: an email the moment the site stops responding.</sub> | [UptimeRobot](https://uptimerobot.com/) · [guide](guides/monitoring.md)<br><sub>☁️ hosted</sub> | 50 monitors, checked every 5 minutes<br>1 basic status page<br>5 notification integrations | Between 2024 and 2026 the free plan was personal and non-commercial only; the terms now say it is 'available for any use, including commercial and business use'<br>Monitoring history and email reports are kept for 3 months only<br>A 5-minute interval can miss short outages | ✅ | ✅ [MCP](https://help.uptimerobot.com/en/articles/12928342-uptimerobot-mcp-integration-guide) · [API](https://uptimerobot.com/api/) | ✓ 2026-12-03 |
| **Error tracking**<br><sub>Tells you which line of code broke, for which user, on which browser.</sub> | [Sentry](https://sentry.io/) · [guide](guides/error-tracking.md)<br><sub>☁️ hosted</sub> | Developer plan: 5,000 errors per month, 1 user<br>Email alerts | One user only: a second person means the Team plan<br>A bug inside a loop can burn the monthly quota in hours: turn on spike protection | ✅ | ✅ [MCP](https://docs.sentry.io/product/sentry-mcp/) · [API](https://docs.sentry.io/api/) | ✓ 2026-12-03 |
| **Search engines**<br><sub>Tells Google you exist and shows the searches people use to find you.</sub> | [Google Search Console](https://search.google.com/search-console) · [guide](guides/search-engines.md)<br><sub>☁️ hosted</sub> | Free<br>Search queries, clicks, impressions and indexing status for your site<br>16 months of search performance history | A Domain property (all subdomains, http and https) can only be verified with a DNS record; a URL-prefix property also accepts an HTML file or meta tag<br>Data shows up 2–3 days late, and a new property takes a few days to start collecting | ✅ | 🧩 [MCP (community)](https://github.com/surendranb/google-search-console-mcp) · [API](https://developers.google.com/webmaster-tools) | ✓ 2026-12-03 |
| **Speed & Core Web Vitals**<br><sub>Measures speed and Core Web Vitals on real devices and tells you what to fix first.</sub> | [PageSpeed Insights](https://pagespeed.web.dev/) · [guide](guides/search-engines.md)<br><sub>☁️ hosted</sub> | Free, no account; the API works with a free Google Cloud key<br>Lab test plus real-user data (Core Web Vitals over the last 28 days) when Chrome has enough of it | Field data (real users) only appears once the site has enough traffic; until then you see lab data<br>Google plans to drop real-user data from the PageSpeed API: use the CrUX API for it | ✅ | [API](https://developers.google.com/speed/docs/insights/v5/get-started) | ✓ 2026-12-03 |
| **Cookie consent**<br><sub>A lightweight open-source banner that blocks scripts like Clarity until the visitor says yes.</sub> | [CookieConsent (orestbida)](https://github.com/orestbida/cookieconsent) · [guide](gdpr/README.md)<br><sub>📦 library</sub> | Free and open source, no account, hosted with your site<br>Blocks a script until consent: add type="text/plain" and data-category to its tag | You only need it if you use tools that set non-essential cookies (Clarity, PostHog recordings, Google Analytics, ad pixels)<br>Google Consent Mode is not built in: wire it yourself with the documented gtag example<br>Does not work with Google AdSense, Ad Manager or AdMob: for personalized ads in the EEA and UK (since January 2024) and Switzerland (since July 2024) Google requires a Google-certified CMP using the IAB TCF, such as the one in AdSense's Privacy & messaging. Use that single CMP for every tool instead of two banners<br>For websites only: a native mobile app asks for consent inside the app | ✅ | [API](https://cookieconsent.orestbida.com/) | ✓ 2026-12-03 |
| **Security checks**<br><sub>Grades your security headers (CSP, HSTS, cookies...) and tells you exactly what to add.</sub> | [MDN HTTP Observatory](https://developer.mozilla.org/en-US/observatory) · [guide](guides/security.md)<br><sub>☁️ hosted</sub> | Free, no account<br>Scan history for every domain is public | A domain can be rescanned at most once a minute<br>A strict Content-Security-Policy can break analytics, chat or recording scripts: test after every change | ✅ | [API](https://developer.mozilla.org/en-US/observatory/docs/faq) | ✓ 2026-12-03 |

<details><summary>Alternatives</summary>

- **[Cloudflare Web Analytics](https://www.cloudflare.com/web-analytics/)** — visitor analytics (☁️ hosted). Zero setup if the site is already on Cloudflare; cookieless. **Free:** Free on every plan, with no pageview cap; Up to 10 sites not proxied through Cloudflare (soft limit); unlimited if proxied; No cookies or localStorage, no fingerprinting; Works on any site with a JS snippet, or is injected automatically if the site is proxied. **Watch out:** Less detail than Umami: no custom events such as button clicks, no UTM parameters; Ad blockers (Brave, uBlock and others) block the beacon, so numbers run low; Full detail only for the last 7 days, then data is sampled; the dashboard shows 6 months. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) · [API](https://developers.cloudflare.com/analytics/graphql-api/) · [pricing](https://www.cloudflare.com/web-analytics/) · ✓ 2026-12-03
- **[PostHog](https://posthog.com/)** — session recordings & heatmaps (☁️ hosted or 🖥️ self-hosted, MIT). Recordings plus product analytics, funnels, feature flags and surveys in one tool, with an EU cloud. **Free:** 5,000 web session recordings per month; 1 million analytics events, 1 million feature flag requests, 1,500 survey responses per month; 1 project, 1-year data retention. **Watch out:** Autocapture records every click: the 1 million events go faster than you expect; Set a billing limit per product before adding a card. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://posthog.com/docs/model-context-protocol) · [API](https://posthog.com/docs/api) · [pricing](https://posthog.com/pricing) · ✓ 2026-12-03
- **[Better Stack](https://betterstack.com/)** — uptime monitoring (☁️ hosted). Fewer monitors but faster checks, Slack alerts and clear commercial use. **Free:** 10 monitors and heartbeats, checked every 3 minutes; 1 status page, email and Slack alerts. **Watch out:** The jump to paid is steep (billed per on-call responder). **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://betterstack.com/docs/getting-started/integrations/mcp/) · [API](https://betterstack.com/docs/uptime/api/getting-started-with-uptime-api/) · [pricing](https://betterstack.com/pricing) · ✓ 2026-12-03
- **[Uptime Kuma](https://github.com/louislam/uptime-kuma)** — uptime monitoring (🖥️ self-hosted, MIT). Unlimited monitors and status pages on your own server. **Free:** Free and open source; runs in a few hundred MB of RAM; HTTP, keyword, ping, TCP, DNS, Docker and push monitors, checks every 20 seconds; 90+ notification services, multiple status pages on your own domains; One Docker container (louislam/uptime-kuma:2), or Node.js 20.4+ on Linux or Windows. **Watch out:** If it runs on the same server as your site, it goes down with it: host it elsewhere; Keep the data folder on a local disk: network file systems such as NFS can corrupt its SQLite database; Version 3 is in beta with breaking changes: stay on the 2.x Docker tag until it is stable. **Commercial use:** ✅ · **Claude:** 🧩 [MCP (community)](https://github.com/nitishagar/hermes-kuma) · [pricing](https://github.com/louislam/uptime-kuma) · ✓ 2026-12-03
- **[Bing Webmaster Tools](https://www.bing.com/webmasters)** — search engines (☁️ hosted). Imports from Search Console in one click and covers Bing plus the engines built on its index. **Free:** Free; IndexNow: tell Bing, Yandex, Naver, Seznam and Yep about new pages instantly. **Watch out:** IndexNow does not reach Google: Google still needs Search Console and a sitemap; The API uses one key per user, not per site; the old SOAP/POX APIs were retired in August 2026. **Commercial use:** ✅ · **Claude:** [API](https://learn.microsoft.com/en-us/bingwebmaster/) · [pricing](https://www.bing.com/webmasters) · ✓ 2026-12-03
- **[Dependabot](https://docs.github.com/en/code-security/dependabot)** — security checks (☁️ hosted). Opens pull requests when one of your dependencies has a known vulnerability. **Free:** Free on GitHub, public and private repositories; Alerts for vulnerable dependencies, security-fix PRs, and optional version-update PRs. **Watch out:** Batch updates weekly with the groups option in dependabot.yml, or the PRs become noise you stop reading; At most 5 open version-update PRs by default: new ones wait until you merge or close. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://github.com/github/github-mcp-server) · [API](https://docs.github.com/en/rest/dependabot) · [pricing](https://docs.github.com/en/code-security/dependabot) · ✓ 2026-12-03

</details>


## Phase 2 — Growth

**When:** When the first users arrive. Keep in touch with people, show up on social media, listen to feedback, answer questions and get paid.

| Need | Recommended | Free plan | Watch out | Commercial use | 🤖 Claude / API | Verified |
|---|---|---|---|---|---|---|
| **Newsletter**<br><sub>The biggest free sending allowance, EU-based.</sub> | [Brevo](https://www.brevo.com/) · [guide](guides/newsletter.md)<br><sub>☁️ hosted</sub> | 300 emails per day<br>Up to 100,000 contacts<br>Basic automations | With more than 300 subscribers a campaign goes out in daily batches you have to requeue by hand<br>Brevo branding on free emails | ✅ | ✅ [MCP](https://developers.brevo.com/docs/mcp-protocol) · [API](https://developers.brevo.com/) | ✓ 2026-12-03 |
| **Social media scheduling**<br><sub>Write a week of posts in one sitting and they go out on their own.</sub> | [Buffer](https://buffer.com/) · [guide](guides/social-media.md)<br><sub>☁️ hosted</sub> | 3 social channels<br>10 scheduled posts per channel at a time (the queue refills as posts go out)<br>1 user, 100 saved ideas | 10 queued posts per channel: at one post a day you can plan about 10 days ahead | ✅ | ✅ [MCP](https://developers.buffer.com/guides/integrations/mcp.html) · [API](https://developers.buffer.com/) | ✓ 2026-12-03 |
| **Forms & feedback**<br><sub>Unlimited free forms and surveys: bug reports, feature requests, waitlists.</sub> | [Tally](https://tally.so/) · [guide](guides/feedback.md)<br><sub>☁️ hosted</sub> | Unlimited forms and responses (fair use)<br>Conditional logic, 10 MB uploads, webhooks and API | Fair use: around 50,000 responses a month they will contact you<br>Removing Tally branding needs Pro | ✅ | ✅ [MCP](https://developers.tally.so/api-reference/mcp) · [API](https://developers.tally.so/) | ✓ 2026-12-03 |
| **Live chat & support**<br><sub>A chat bubble on the site and a shared inbox on your phone, so questions get answered.</sub> | [Crisp](https://crisp.chat/)<br><sub>☁️ hosted</sub> | 2 seats<br>Chat widget, contact form, shared inbox, mobile apps<br>100 customer profiles | No AI replies, automations or email channel on the free plan<br>The 100 customer profiles fill up with everyone who writes in: a paying SaaS reaches it early | ✅ | ✅ [MCP](https://docs.crisp.chat/guides/mcp-server/) · [API](https://docs.crisp.chat/references/rest-api/v1/) | ✓ 2026-12-03 |
| **Payments**<br><sub>No monthly fee: you pay a percentage only when you get paid.</sub> | [Stripe](https://stripe.com/)<br><sub>☁️ hosted</sub> | No setup or monthly fee; a per-transaction fee on each payment<br>Standard EEA cards 1.5% + €0.25; UK cards 2.5% + €0.25; other international cards 3.15% + €0.25 (+2% if currency is converted)<br>Checkout and Payment Links at no extra charge | You are the seller: VAT and sales tax across countries are your job (Stripe Tax helps, for a fee)<br>Italian sellers must issue e-invoices through the SdI system, which Stripe does not document supporting: plan an e-invoicing service<br>Inside an iOS or Android app, digital goods and subscriptions must use Apple or Google in-app purchase (US App Store apps may link out to a web checkout)<br>Premium EEA cards cost 2.8% + €0.25, and each dispute costs €20<br>Subscriptions through Stripe Billing add 0.7% of billing volume<br>On a site served through Cloudflare's Free plan, take card details only on Stripe-hosted pages (Checkout, Payment Links) | ✅ | ✅ [MCP](https://docs.stripe.com/mcp) · [API](https://docs.stripe.com/api) | ✓ 2026-12-03 |
| **Site search**<br><sub>Full-text search for static sites, built at deploy time: no server, no account, no limits.</sub> | [Pagefind](https://pagefind.app/)<br><sub>📦 library</sub> | Free and open source; the index ships with your site<br>Runs after your build on the HTML output; a 10,000-page site searches with under 300 kB of downloads | Static content only: for search over user data or a database, use Algolia or Meilisearch<br>Hosts with a cap on file count may need the max_fragments option | ✅ | [API](https://pagefind.app/docs/api/) | ✓ 2026-12-03 |
| **Public roadmap & changelog**<br><sub>Feedback board with voting, public roadmap and changelog in one place, so users see you listen.</sub> | [Featurebase](https://www.featurebase.app/)<br><sub>☁️ hosted</sub> | Free forever with one seat<br>Feedback boards, roadmap, changelog, surveys and help center | AI features are paid per resolution, not part of the free plan | ✅ | ✅ [MCP](https://www.featurebase.app/integrations/mcp) · [API](https://docs.featurebase.app/) | ✓ 2026-12-03 |

<details><summary>Alternatives</summary>

- **[MailerLite](https://www.mailerlite.com/)** — newsletter (☁️ hosted). Polished editor and signup forms. **Free:** 250 subscribers, 2,500 emails per month; 2 users, 1 website, 1 landing page, 3 forms. **Watch out:** The free plan was cut twice between 2025 and 2026 (from 1,000 to 250 subscribers). **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://developers.mailerlite.com/mcp) · [API](https://developers.mailerlite.com/docs/) · [pricing](https://www.mailerlite.com/pricing) · ✓ 2026-12-03
- **[Listmonk](https://listmonk.app/)** — newsletter (🖥️ self-hosted, AGPL-3.0). Newsletters on your own server with no subscriber limit. **Free:** Free and open source; a single binary or one Docker container plus PostgreSQL 12+; Needs an SMTP to send (Resend, Brevo, Amazon SES...). **Watch out:** Your real limit becomes your SMTP's limit; Version 7 is in beta: the :latest image is still the stable 6.x, avoid the beta and nightly tags. **Commercial use:** ✅ · **Claude:** 🧩 [MCP (community)](https://github.com/rhnvrm/listmonk-mcp) · [API](https://listmonk.app/docs/apis/apis/) · [pricing](https://listmonk.app/) · ✓ 2026-12-03
- **[Postiz](https://github.com/gitroomhq/postiz-app)** — social media scheduling (🖥️ self-hosted, AGPL-3.0). Open-source Buffer alternative you run on your own server. **Free:** Free and open source; Docker Compose brings up the app with PostgreSQL, Redis and Temporal; Needs about 2 GB of RAM at minimum, 8 GB recommended for a small team. **Watch out:** Self-hosted, each social network requires you to create your own developer app; Meta, YouTube and TikTok approval can take weeks; The hosted version has no free plan (from $29/mo after a 7-day trial). **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://docs.postiz.com/mcp/introduction) · [API](https://docs.postiz.com/public-api) · [pricing](https://github.com/gitroomhq/postiz-app) · ✓ 2026-12-03
- **[Stripe Managed Payments](https://stripe.com/managed-payments)** — payments (☁️ hosted). Merchant of record: Stripe is the legal seller and handles VAT and sales tax, fraud and disputes for you. **Free:** No monthly fee; 3.5% per transaction on top of standard Stripe card fees; Tax handled in 80+ countries, customers in 195+; Works with Checkout, Payment Links and subscriptions. **Watch out:** Digital products only (software, SaaS, courses, digital media): no physical goods, consulting or in-person events; Sellers must pass an eligibility review and be based in a supported country: US, Canada, UK, Switzerland, Norway, Liechtenstein, Australia, Japan, Singapore, Hong Kong, and Austria, Belgium, Bulgaria, Croatia, Cyprus, Czechia, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Ireland, Italy, Latvia, Lithuania, Luxembourg, Malta, Netherlands, Poland, Portugal, Romania, Slovakia, Slovenia, Spain, Sweden; Stripe sells to your customers and handles their VAT; you are paid by Stripe and still have to account for that income (in Italy, e-invoicing through the SdI): ask your accountant how it works for you; Only Checkout or Payment Links: no custom checkout with Elements, no custom domain on the checkout; Not a way around app stores: inside iOS and Android apps, digital purchases still go through Apple or Google; Replaces Lemon Squeezy, which closed sign-ups in November 2026 and stops processing payments on March 31, 2027. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://docs.stripe.com/mcp) · [API](https://docs.stripe.com/payments/managed-payments/how-it-works) · [pricing](https://docs.stripe.com/payments/managed-payments) · ✓ 2026-12-03
- **[Algolia](https://www.algolia.com/)** — site search (☁️ hosted). Hosted instant search with typo tolerance and ready-made UI components. **Free:** 10,000 search requests a month; 50,000 records. **Watch out:** The free plan was cut in August 2026 (records from 1M to 50K); When you hit the limit Algolia may suspend search until you upgrade. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://www.algolia.com/doc/guides/model-context-protocol) · [API](https://www.algolia.com/doc/rest-api/search/) · [pricing](https://www.algolia.com/pricing/free-plan) · ✓ 2026-12-03
- **[Meilisearch](https://www.meilisearch.com/)** — site search (🖥️ self-hosted, MIT (Community Edition)). Open-source Algolia alternative on your own server, with no request limits. **Free:** Free and open source; a small VPS is enough for most side projects; Meilisearch Cloud: no free plan, from $20/mo after a 14-day trial. **Watch out:** Keep the master key secret and give the browser a search-only key; Some features (sharding, S3 snapshots) are Enterprise Edition and need a commercial licence in production. **Commercial use:** ✅ · **Claude:** ✅ [MCP](https://github.com/meilisearch/meilisearch) · [API](https://www.meilisearch.com/docs/reference/api/overview) · [pricing](https://www.meilisearch.com/pricing) · ✓ 2026-12-03
- **[Fider](https://fider.io/)** — public roadmap & changelog (🖥️ self-hosted, AGPL-3.0). Open-source feedback and voting board you host yourself. **Free:** Free and open source; one Docker image plus PostgreSQL 12+; Hosted Fider Cloud: free up to 250 feedback posts (fair use), Pro $25/mo. **Watch out:** Will not start without an email provider (SMTP, Mailgun or SES): sign-in links are sent by email; Docker only: no Linux or Windows binaries. **Commercial use:** ✅ · **Claude:** [API](https://docs.fider.io/api/overview) · [pricing](https://fider.io/) · ✓ 2026-12-03

</details>


<sub>✓ = limits checked on the official page on that date. ⚠️ = not verified yet: open the pricing page before you rely on it. Free plans change often; a monthly check flags entries verified more than 120 days ago.</sub>

<!-- END:tools -->

## When the free plan runs out

Roughly when you'll need to pay, and what the first paid step costs. Free plans change often: see the [free-tier changelog](CHANGELOG-free-tiers.md) for what changed recently.

<!-- BEGIN:outgrow -->

| Tool | Free plan ends roughly when | Next step | Price |
|---|---|---|---|
| [Brevo](https://help.brevo.com/hc/en-us/articles/208580669) | More than 300 emails on a single day | **Starter**: No daily sending cap, monthly email volume from 5,000 | from $9/mo |
| [Clerk](https://clerk.com/pricing) | More than 50,000 retained users, or removing Clerk branding | **Pro**: 50,000 retained users, then $0.02 each | $25/mo ($20 billed yearly) |
| [Cloudflare DNS](https://www.cloudflare.com/plans/) | Rarely needed for a launch; mainly for image optimization or support tickets | **Pro**: Image optimization, 225 rules, better bot protection, ticket support | $20/mo billed yearly ($25 monthly) |
| [Cloudflare Pages](https://developers.cloudflare.com/pages/platform/limits/) | More than ~16 deploys a day | **Pro**: 5,000 builds a month, 5 concurrent builds | $20/mo billed yearly ($25 monthly) |
| [Cloudflare R2](https://developers.cloudflare.com/r2/pricing/) | More than 10 GB stored | **Pay as you go**: Egress stays free | $0.015 per GB-month |
| [Cloudflare Workers](https://developers.cloudflare.com/workers/platform/pricing/) | About 100,000 requests a day, or pages that need more than 10 ms of CPU | **Workers Paid**: 10M requests and 30M CPU ms a month, then pay per use; up to 5 minutes of CPU per request | $5/mo minimum |
| [Cloudinary](https://cloudinary.com/pricing) | More than ~25 GB of image traffic plus storage a month | **Plus**: 225 credits a month | $89/mo billed yearly |
| [GitHub](https://docs.github.com/en/get-started/learning-about-github/githubs-plans) | Several people working on private repositories, or heavy CI on them | **Team**: An organization with 3,000 Actions minutes a month and 2 GB of Packages storage | $4 per user/month |
| [Neon](https://neon.com/docs/introduction/plans) | Database over 1 GB or compute that must stay on | **Launch**: Autoscaling up to 16 CU, no monthly minimum | pay as you go: $0.106 per CU-hour, $0.35 per GB-month |
| [Resend](https://resend.com/pricing) | More than 100 emails on a single day | **Pro**: 50,000 emails a month, no daily cap, 10 domains | $20/mo |
| [Supabase](https://supabase.com/pricing) | Database over 500 MB, or the app can't afford to pause | **Pro**: 100,000 MAU, 8 GB disk per project, no pausing | from $25/mo |
| [Vercel (Hobby)](https://vercel.com/docs/plans/hobby) | As soon as the project makes money | **Pro**: Commercial use, 1 TB transfer | $20 per user per month, incl. $20 usage credit |
| [Better Stack](https://betterstack.com/pricing) | You need phone/SMS alerts or more than 10 monitors | **Responder**: Phone and SMS alerts, faster checks | $29/mo billed yearly ($34 monthly) per on-call person |
| [PostHog](https://posthog.com/pricing) | More than 1M events or 5,000 recordings a month | **Pay as you go**: Same products, per-product billing limits | $0 base; e.g. $0.00005 per analytics event over 1M, $0.005 per recording over 5,000 |
| [Sentry](https://sentry.io/pricing/) | A second team member, or more than 5,000 errors a month | **Team**: 50,000 errors, unlimited users | $26/mo billed yearly ($29 monthly) |
| [Umami](https://umami.is/pricing) | ~30,000 visits a month (at ~3 events per visit) or a second website. Or self-host for the cost of a small VPS | **Pro (Cloud)**: 1M events, 20 websites, 2 years of data | $20/mo |
| [UptimeRobot](https://uptimerobot.com/pricing/) | You need 1-minute checks or a status page on your own domain | **Solo**: 60-second checks, SSL and DNS monitors, 3 status pages on your domain | from €9/mo billed yearly (€10 monthly) |
| [Algolia](https://www.algolia.com/pricing/free-plan) | More than 10,000 searches a month | **Grow**: 100,000 records, then $0.40 per 1,000 | pay as you go: $0.50 per extra 1,000 searches |
| [Buffer](https://buffer.com/pricing) | Planning more than 10 posts ahead on a channel, or a 4th channel | **Essentials**: Unlimited scheduled posts, analytics | $5 per channel per month |
| [Crisp](https://crisp.chat/en/pricing/) | More than 100 customer profiles or a 3rd seat | **Mini**: 4 seats, 5,000 customer profiles | $45/mo per workspace |
| [Featurebase](https://www.featurebase.app/pricing) | A second person answering feedback | **Growth**: More seats and higher limits | from $29 per seat per month |
| [MailerLite](https://www.mailerlite.com/pricing) | More than 250 subscribers | **Comfort**: Higher sending limits, 3 seats | from $12/mo |
| [Stripe](https://stripe.com/pricing) | When you sell subscriptions or must collect VAT in several countries | **Add-ons (still pay as you go)**: Recurring billing, automatic tax calculation, or Stripe as merchant of record | Billing 0.7%, Tax 0.5% per transaction, Managed Payments 3.5% |
| [Tally](https://tally.so/pricing) | Branding removal or a teammate | **Pro**: No Tally branding, custom domains, team collaboration | $29/mo |

<!-- END:outgrow -->

## Run your stack with Claude

Most of the picks have an **MCP server**, so Claude (or any MCP client) can manage them for you in plain language: "create an uptime monitor for my new page", "show me this week's top errors in Sentry", "schedule these 5 posts on Buffer". Everything else has an **API** you can script against.

How to connect them, and how to do it safely: [guides/manage-with-claude.md](guides/manage-with-claude.md).

<!-- BEGIN:claude -->

| Tool | MCP server | Remote endpoint | API | Notes |
|---|---|---|---|---|
| Brevo | [✅ official](https://developers.brevo.com/docs/mcp-protocol) | `https://mcp.brevo.com/v1/brevo/mcp` | [docs](https://developers.brevo.com/) | Needs an API key with the MCP option enabled |
| Clerk | [✅ official](https://clerk.com/docs/guides/ai/mcp/clerk-mcp-server) | `https://mcp.clerk.com/mcp` | [docs](https://clerk.com/docs/reference/backend-api) | Beta |
| Cloudflare DNS | [✅ official](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) | — | [docs](https://developers.cloudflare.com/api/) | Cloudflare API MCP server covers the whole Cloudflare API, DNS included |
| Cloudflare Email Routing | [✅ official](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) | — | [docs](https://developers.cloudflare.com/api/) | Via the Cloudflare API MCP server |
| Cloudflare Pages | [✅ official](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) | — | [docs](https://developers.cloudflare.com/api/) | Via the Cloudflare API MCP server and the Workers Builds server |
| Cloudflare R2 | [✅ official](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) | — | [docs](https://developers.cloudflare.com/r2/api/) | Via the Cloudflare API MCP server or the Workers Bindings server |
| Cloudflare Workers | [✅ official](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) | — | [docs](https://developers.cloudflare.com/api/) | Via the Cloudflare API MCP server and the Workers Builds and Observability servers |
| Cloudinary | [✅ official](https://cloudinary.com/documentation/cloudinary_llm_mcp) | `https://asset-management.mcp.cloudinary.com/mcp` | [docs](https://cloudinary.com/documentation/image_upload_api_reference) | Several official servers (asset management, configuration, metadata, analysis, video), OAuth sign-in |
| GitHub | [✅ official](https://github.com/github/github-mcp-server) | `https://api.githubcopilot.com/mcp/` | [docs](https://docs.github.com/en/rest) | — |
| GitHub Actions (schedule) | [✅ official](https://github.com/github/github-mcp-server) | `https://api.githubcopilot.com/mcp/` | [docs](https://docs.github.com/en/rest/actions) | — |
| Neon | [✅ official](https://neon.com/docs/ai/mcp) | `https://mcp.neon.tech/mcp` | [docs](https://api-docs.neon.tech/reference/getting-started-with-neon-api) | Official Claude connector; add ?readonly=true for read-only |
| Resend | [✅ official](https://resend.com/docs/mcp-server) | `https://mcp.resend.com/mcp` | [docs](https://resend.com/docs/api-reference/introduction) | — |
| Supabase | [✅ official](https://supabase.com/docs/guides/getting-started/mcp) | `https://mcp.supabase.com/mcp` | [docs](https://supabase.com/docs/reference/api/introduction) | Official Claude connector; add ?read_only=true for read-only (then it cannot create projects or run migrations) |
| Vercel (Hobby) | [✅ official](https://vercel.com/docs/agent-resources/vercel-mcp) | `https://mcp.vercel.com` | [docs](https://vercel.com/docs/rest-api) | — |
| Better Stack | [✅ official](https://betterstack.com/docs/getting-started/integrations/mcp/) | `https://mcp.betterstack.com` | [docs](https://betterstack.com/docs/uptime/api/getting-started-with-uptime-api/) | — |
| Cloudflare Web Analytics | [✅ official](https://developers.cloudflare.com/agents/model-context-protocol/mcp-servers-for-cloudflare/) | `https://graphql.mcp.cloudflare.com/mcp` | [docs](https://developers.cloudflare.com/analytics/graphql-api/) | Via the Cloudflare GraphQL analytics server |
| Dependabot | [✅ official](https://github.com/github/github-mcp-server) | `https://api.githubcopilot.com/mcp/` | [docs](https://docs.github.com/en/rest/dependabot) | Via the GitHub MCP server (Dependabot toolset) |
| Microsoft Clarity | [✅ official](https://github.com/microsoft/clarity-mcp-server) | — | [docs](https://learn.microsoft.com/en-us/clarity/setup-and-installation/clarity-data-export-api) | Local (npx @microsoft/clarity-mcp-server) and Claude connector; the Data Export API allows 10 requests per project per day |
| PostHog | [✅ official](https://posthog.com/docs/model-context-protocol) | `https://mcp.posthog.com/mcp` | [docs](https://posthog.com/docs/api) | — |
| Sentry | [✅ official](https://docs.sentry.io/product/sentry-mcp/) | `https://mcp.sentry.dev/mcp` | [docs](https://docs.sentry.io/api/) | — |
| UptimeRobot | [✅ official](https://help.uptimerobot.com/en/articles/12928342-uptimerobot-mcp-integration-guide) | `https://mcp.uptimerobot.com/mcp` | [docs](https://uptimerobot.com/api/) | — |
| Algolia | [✅ official](https://www.algolia.com/doc/guides/model-context-protocol) | — | [docs](https://www.algolia.com/doc/rest-api/search/) | Algolia-managed MCP servers: read-only search, analytics for your account, and docs |
| Buffer | [✅ official](https://developers.buffer.com/guides/integrations/mcp.html) | `https://mcp.buffer.com/mcp` | [docs](https://developers.buffer.com/) | Available on every plan, including Free |
| Crisp | [✅ official](https://docs.crisp.chat/guides/mcp-server/) | `https://api.crisp.chat/mcp/` | [docs](https://docs.crisp.chat/references/rest-api/v1/) | Uses a Crisp API token |
| Featurebase | [✅ official](https://www.featurebase.app/integrations/mcp) | `https://mcp.featurebase.app` | [docs](https://docs.featurebase.app/) | Hosted server, OAuth sign-in; tools marked read, write or delete |
| MailerLite | [✅ official](https://developers.mailerlite.com/mcp) | `https://mcp.mailerlite.com/mcp` | [docs](https://developers.mailerlite.com/docs/) | — |
| Meilisearch | [✅ official](https://github.com/meilisearch/meilisearch) | — | [docs](https://www.meilisearch.com/docs/reference/api/overview) | Built into the engine at /mcp since v1.54 (experimental); the older meilisearch-mcp package is deprecated |
| Postiz | [✅ official](https://docs.postiz.com/mcp/introduction) | — | [docs](https://docs.postiz.com/public-api) | Built in: /mcp on your own instance, or mcp.postiz.com/mcp on the hosted version |
| Stripe | [✅ official](https://docs.stripe.com/mcp) | `https://mcp.stripe.com` | [docs](https://docs.stripe.com/api) | Official Claude connector; use test mode while experimenting |
| Stripe Managed Payments | [✅ official](https://docs.stripe.com/mcp) | `https://mcp.stripe.com` | [docs](https://docs.stripe.com/payments/managed-payments/how-it-works) | Through the Stripe MCP server; use test mode while experimenting |
| Tally | [✅ official](https://developers.tally.so/api-reference/mcp) | `https://api.tally.so/mcp` | [docs](https://developers.tally.so/) | Beta; free on all plans |
| Google Search Console | [🧩 community](https://github.com/surendranb/google-search-console-mcp) | — | [docs](https://developers.google.com/webmaster-tools) | No official server; several community ones (read-only is safest) |
| Umami | [🧩 community](https://github.com/Macawls/umami-mcp-server) | — | [docs](https://umami.is/docs/api) | No official server; several community ones, for Cloud and self-hosted |
| Uptime Kuma | [🧩 community](https://github.com/nitishagar/hermes-kuma) | — | — | Community and little used; stable Uptime Kuma has no REST API (it uses Socket.IO). Version 3 (beta) adds an API and MCP |
| Listmonk | [🧩 community](https://github.com/rhnvrm/listmonk-mcp) | — | [docs](https://listmonk.app/docs/apis/apis/) | Community, actively maintained |
| Google Gemini API | — | — | [docs](https://ai.google.dev/api) | It is a model API, not a service to manage |
| cron-job.org | — | — | [docs](https://docs.cron-job.org/rest-api.html) | No official server; a few tiny community ones. The REST API is simple to call directly |
| Bing Webmaster Tools | — | — | [docs](https://learn.microsoft.com/en-us/bingwebmaster/) | — |
| CookieConsent (orestbida) | — | — | [docs](https://cookieconsent.orestbida.com/) | Front-end library, nothing to manage remotely |
| MDN HTTP Observatory | — | — | [docs](https://developer.mozilla.org/en-US/observatory/docs/faq) | — |
| PageSpeed Insights | — | — | [docs](https://developers.google.com/speed/docs/insights/v5/get-started) | — |
| Fider | — | — | [docs](https://docs.fider.io/api/overview) | No official server; the only community one is tiny and stale |
| Pagefind | — | — | [docs](https://pagefind.app/docs/api/) | Front-end library |

<sub>43 tools · 32 with an official MCP server. Endpoints change: check the docs link before connecting.</sub>

<!-- END:claude -->

### Claude skill

The [`launch-kit` skill](skills/launch-kit/SKILL.md) turns this repo into a setup assistant: it asks what you're launching, picks a recipe, checks which MCP servers you have connected, configures what it can (asking before anything that sends, publishes or charges) and leaves you a launch checklist for the rest.

- **Claude Code:** `/plugin marketplace add cesaredavidepace/launch-kit`, then `/plugin install launch-kit@launch-kit`.
- **Claude apps:** download [`skills/launch-kit`](skills/launch-kit/) as a ZIP and upload it under Settings → Capabilities → Skills.

Then just say: *"Help me launch my project with launch-kit."*

## Launch day

- Where to announce, how to write the post and what to do in the first 48 hours: [guides/launch-day.md](guides/launch-day.md).
- A complete **launch checklist** to copy into your own repo as an issue template: [templates/LAUNCH_CHECKLIST.md](templates/LAUNCH_CHECKLIST.md).

## Privacy, GDPR and security

- Which tools need a cookie banner, which don't, and what your privacy policy must say: [gdpr/README.md](gdpr/README.md).
- Headers, dependencies, secrets and accounts in 30 minutes: [guides/security.md](guides/security.md).

## Self-hosting

[self-host/](self-host/) has a `docker-compose.yml` with Umami, Uptime Kuma and Listmonk behind Caddy (automatic HTTPS). It runs on a VPS with 2 GB of RAM that costs a few euros a month.

## Built with launch-kit

Products and services launched with this kit. Launched something? [Add it](CONTRIBUTING.md#add-your-project-to-the-showcase) and put the badge in your README:

```markdown
[![Launched with launch-kit](https://img.shields.io/badge/launched%20with-launch--kit-0b7285)](https://github.com/cesaredavidepace/launch-kit)
```

<!-- BEGIN:showcase -->

*Nothing here yet. Launched something with launch-kit? [Add it](CONTRIBUTING.md#add-your-project-to-the-showcase) and be the first.*

<!-- END:showcase -->

## Contributing

Free plans change all the time, so the most useful contribution is **reporting a limit that changed**. All data lives in [`data/`](data/) and the README and the site are generated from it. See [CONTRIBUTING.md](CONTRIBUTING.md).

## License

Code under the [MIT License](LICENSE). Text and data under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
