# Newsletter

**Time:** 30 minutes.
**Why:** most people who visit once never come back. A "notify me when..." form lets you reach them again.

## Brevo

1. Sign up at brevo.com (Free plan).
2. **Settings → Senders, domains & IPs → Domains:** add your domain and put the DKIM and DMARC records it shows into Cloudflare. Skip this and your emails land in spam.
3. **Contacts → Forms:** create a signup form with **double opt-in** (confirmation email). In Europe it's the safest way to prove consent.
4. Embed the form on your site, or use a [Tally](feedback.md) form connected to Brevo.

### The limit to know

300 emails a day. With a list of 1,000 people a campaign goes out over four days, and you requeue it by hand each day. When you get there, look at Brevo Starter or self-hosted Listmonk.

## Listmonk (self-hosted)

It's in the [`docker-compose`](../self-host/). It handles lists of any size but needs an SMTP to send through (Brevo, Resend or Amazon SES), so your real limit becomes the SMTP's.

## What to send

An email when there is real news (a new feature, a new city, a big fix), not on a fixed schedule. Three short paragraphs and one link.
