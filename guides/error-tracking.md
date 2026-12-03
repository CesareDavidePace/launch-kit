# Error tracking with Sentry

**Time:** 15 minutes.
**Why:** users don't email you when something breaks; they just leave. Sentry sends you the error with the line of code, the browser and the steps that led to it.

## Steps

1. Sign up at sentry.io (Developer plan, free). When you create the organization, pick the **EU data region** if your users are in Europe.
2. Create a project for your framework and install the SDK. For a generic JavaScript site:

   ```bash
   npm install @sentry/browser
   ```

   ```js
   import * as Sentry from '@sentry/browser';

   Sentry.init({
     dsn: import.meta.env.VITE_SENTRY_DSN,  // from the Sentry dashboard
     environment: import.meta.env.MODE,
     sendDefaultPii: false,                  // no IP addresses or personal data
   });
   ```

   For React, Next.js, Astro, Python and others, follow the project wizard: it generates the right code.

3. Throw a test error and check it arrives:

   ```js
   setTimeout(() => { throw new Error('Sentry test'); });
   ```

## Protect the quota (5,000 errors a month)

- **Settings → Projects → Inbound Filters:** filter out browser extensions, web crawlers and legacy browsers.
- Keep **spike protection** on: an error inside a loop can send thousands of events in minutes.
- Upload **source maps** at build time so you see your code, not minified code.

## Privacy

With `sendDefaultPii: false` Sentry doesn't store IP addresses or cookies. Still list it in your privacy policy ([GDPR](../gdpr/README.md)).
