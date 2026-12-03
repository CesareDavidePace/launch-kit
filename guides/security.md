# Security checks before launch

**Time:** 30 minutes.

## 1. Security headers (MDN HTTP Observatory)

Scan `yourdomain.com` at developer.mozilla.org/en-US/observatory and fix what it flags. On Cloudflare Pages you set headers in a `_headers` file at the root of your build output:

```
/*
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  Permissions-Policy: camera=(), microphone=(), geolocation=()
  X-Frame-Options: DENY
```

**Content-Security-Policy** is the most powerful header and the easiest to break things with. Start in report-only mode, list every third-party domain you load (analytics, Clarity, chat, fonts), and only then enforce it.

## 2. Dependencies (Dependabot)

Add `.github/dependabot.yml`:

```yaml
version: 2
updates:
  - package-ecosystem: "npm"     # or pip, composer, ...
    directory: "/"
    schedule:
      interval: "weekly"
    groups:
      all:
        patterns: ["*"]
```

Grouping keeps it to one PR a week instead of a dozen.

## 3. Secrets

- Never commit API keys. Put them in your host's environment variables and in GitHub → Settings → Secrets.
- Turn on **secret scanning** and **push protection** in the repository settings, so GitHub blocks a push that contains a key.
- If a key leaks, **rotate it first**, then clean the history.

## 4. Accounts

- Turn on two-factor authentication on every service in your stack, starting with the domain registrar, Cloudflare, GitHub and your email. Whoever controls those controls everything else.
- Use a password manager, and save the recovery codes outside it.

## 5. Your app

- Rate-limit login, signup and contact forms (Cloudflare has free rate-limiting rules; Supabase Auth has built-in limits).
- With Supabase: Row Level Security on every table that holds user data ([database guide](database-and-login.md)).
- Add a `/.well-known/security.txt` with a contact address, so people who find a problem know where to report it.
