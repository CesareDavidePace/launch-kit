# Newsletter

**Time:** 30 minutes.
**Why:** most people who visit once never come back. A "notify me when..." form lets you reach them again.

## Brevo

1. Sign up at brevo.com (Free plan).
2. **Settings → Senders, domains & IPs → Domains:** add your domain and put the DKIM and DMARC records it shows into Cloudflare. Skip this and your emails land in spam.
3. **Contacts → Forms:** create a signup form with **double opt-in** (confirmation email). In Europe it's the safest way to prove consent.
4. Embed the form on your site, or use a [Tally](feedback.md) form connected to Brevo.

### Bringing an existing list

Import only people who agreed to hear from you (a signup form, a checkbox, a past purchase with consent), and keep the proof of where each contact came from. Spreadsheets of collected addresses, business cards or bought lists don't count. If the list is old or mixed, send one short re-confirmation email first and keep only the people who click. Imports full of bounces and complaints can get the account suspended.

### The limit to know

300 emails a day, shared with confirmation emails. With a list of 1,000 people a campaign goes out over four days, with 2,000 over seven, and you requeue it by hand each day. When you get there, look at Brevo Starter.

## Listmonk (self-hosted)

It's in the [`docker-compose`](../self-host/). It handles lists of any size but needs an SMTP to send through, so your real limit becomes the SMTP's: through Brevo or Resend you keep their daily caps, and only a pay-per-email SMTP such as Amazon SES makes it cheaper. It also needs a server and comfort with the command line.

## What to send

An email when there is real news (a new feature, a new city, a big fix), not on a fixed schedule. Three short paragraphs and one link.
