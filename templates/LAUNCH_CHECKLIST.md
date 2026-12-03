---
name: Launch checklist
about: Everything to set up before and after launch, in order (from launch-kit)
title: "Launch checklist"
labels: ["launch"]
---

<!--
From launch-kit: https://github.com/cesaredavidepace/launch-kit
To use it as an issue template in your own repo, copy this file to
.github/ISSUE_TEMPLATE/launch-checklist.md and open a new issue from it.
Delete the lines that don't apply to your project.
-->

## Phase 0 — Foundations

- [ ] Domain registered in **my** name, with auto-renew on
- [ ] DNS on Cloudflare, SSL mode *Full (strict)*, *Always Use HTTPS* on
- [ ] Code on GitHub, deploys automatically from `main`
- [ ] Custom domain connected, `http://` and `www` redirect to the main URL
- [ ] `hello@` address forwarding to my inbox (Email Routing)
- [ ] Sending domain verified (SPF, DKIM, DMARC) for automatic emails
- [ ] Database: Row Level Security on every table with user data; a first backup exported
- [ ] Secrets only in environment variables / CI secrets, never in the repo

## Phase 1 — Launch

- [ ] Analytics installed, my own visits excluded, 3–5 key events tracked
- [ ] Session recordings installed **behind the cookie banner** (if EU users)
- [ ] Uptime monitors: homepage (HTTP + keyword), API health, certificate expiry
- [ ] Error tracking installed, test error received, source maps uploaded
- [ ] `sitemap.xml`, `robots.txt`, title, description and `og:image` on every page
- [ ] Google Search Console verified and sitemap submitted; Bing imported
- [ ] PageSpeed Insights on mobile: LCP, INP, CLS in the green
- [ ] Security headers checked (MDN Observatory), Dependabot on, 2FA on every account
- [ ] Privacy policy published and linked in the footer, listing every provider
- [ ] Cookie banner only if a tool needs it; reject as easy as accept (ads in the EEA/UK/CH: a Google-certified CMP)

## Phase 2 — Growth

- [ ] "Report a problem" and "What's missing?" forms on the site
- [ ] Newsletter / waitlist with double opt-in (Phase 1 if the product isn't out yet)
- [ ] Social channels connected, first week of posts queued, UTM links on every link
- [ ] Live chat or a clear contact route
- [ ] Payments tested end to end in test mode (if paid: move this before launch day)
- [ ] Selling digital goods to EU consumers: terms of sale, withdrawal-right waiver at checkout, invoicing sorted with your accountant
- [ ] Public roadmap / changelog (optional)

## Launch day

- [ ] Real-phone test of the main flow
- [ ] Posts ready for 3–4 channels, with UTM links
- [ ] A free day to answer every comment
- [ ] After 48 hours: where did visits come from? What did recordings and reports show?
- [ ] Add the project to the [launch-kit showcase](https://github.com/cesaredavidepace/launch-kit#built-with-launch-kit) and add the badge to the README
