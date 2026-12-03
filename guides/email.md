# Email on your domain

Email is two separate jobs:

1. **Receiving** at `hello@yourdomain.com` → Cloudflare Email Routing
2. **Sending** from your site (confirmations, notifications) or replying as that address → Resend (or Brevo)

## 1. Receive with Cloudflare Email Routing (5 minutes)

1. Cloudflare → your domain → **Email → Email Routing → Get started**.
2. Create the address, e.g. `hello@yourdomain.com`, and choose where to forward it (your Gmail or Outlook).
3. Confirm the destination address from the email you receive.
4. Let Cloudflare add the MX and SPF records.

**Careful:** a domain (or subdomain) can have **only one** SPF record. If you send with Resend from a subdomain such as `mail.yourdomain.com` (recommended below), its SPF lives on that subdomain and doesn't touch this one. Only if you send from the root domain do you need to merge both `include`s into a single record:

```
v=spf1 include:_spf.mx.cloudflare.net include:amazonses.com ~all
```

(Resend sends through Amazon SES; Resend shows you the exact value when you verify the domain.)

## 2. Send with Resend (15 minutes)

1. Sign up at resend.com → **Domains → Add domain**. Use a subdomain such as `mail.yourdomain.com` so the reputation of automatic emails stays separate from your main domain.
2. Add the DNS records it shows (DKIM, SPF, return-path MX) in Cloudflare and wait for them to turn green.
3. Create a **send-only API key** and put it in your site's environment variables, never in the code.
4. Add a **DMARC** record if you don't have one:

   ```
   _dmarc.yourdomain.com  TXT  "v=DMARC1; p=none; rua=mailto:hello@yourdomain.com"
   ```

   Start with `p=none`; after a few weeks with no problems move to `p=quarantine`.

### Reply from Gmail as hello@yourdomain.com

Gmail → Settings → **Accounts → Send mail as → Add another email address**. SMTP server `smtp.resend.com`, port 465, username `resend`, password = a Resend API key.

## Limits to remember

- Resend free: **100 emails per day**. A bulk send or a wave of password resets uses it up. Use a proper tool for newsletters ([newsletter guide](newsletter.md)).
- Received emails count toward Resend's quota too.
