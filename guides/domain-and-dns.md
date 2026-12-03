# Domain & DNS with Cloudflare

**Time:** 15 minutes, plus propagation (minutes to a few hours).
**Why first:** almost everything else depends on it. Pages, Email Routing, R2 and Web Analytics work best, or only, when Cloudflare runs your DNS.

## 1. Buy the domain

You can buy it anywhere:

- **Cloudflare Registrar** sells at cost and nothing needs moving later. It doesn't support every extension, so check yours.
- **Any other registrar** works too; you just change the nameservers in step 2.

Register the domain in your own name or your company's, never in the name of whoever builds the site for you.

## 2. Add the domain to Cloudflare

1. Create a Cloudflare account → **Add a site** → **Free** plan.
2. Cloudflare imports the DNS records it finds. Check them.
3. It gives you **two nameservers**. Replace the current ones at your registrar with these.
4. Wait for the "your site is now active on Cloudflare" email.

## 3. Settings to change right away

- **SSL/TLS → Encryption mode:** *Full (strict)* when your host has a valid certificate (Pages, Vercel and Netlify all do).
- **SSL/TLS → Edge Certificates:** turn on *Always Use HTTPS*.
- **DNS:** keep the orange cloud (proxy) on for website records. Turn it off for mail (MX) and verification records.

## Check

- `https://yourdomain.com` loads with a padlock.
- `http://yourdomain.com` redirects to `https://`.
