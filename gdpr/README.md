# Privacy & GDPR for launching in Europe

> This is not legal advice. It's a map of what you need. If your project handles sensitive data or takes payments, have a professional review the result.

## The rule that makes it simpler

A consent banner is needed for **non-essential cookies and identifiers**: analytics that use cookies, session recordings, ad pixels, embedded videos that track. Pick tools that don't use them and many small sites need no banner at all.

| Tool | Cookies or identifiers? | Consent banner? |
|---|---|---|
| Umami | No | No |
| Cloudflare Web Analytics | No | No |
| Sentry (with `sendDefaultPii: false`) | No tracking cookies | No, but list it in the privacy policy |
| Microsoft Clarity | Yes | **Yes** (Microsoft requires explicit consent in the EEA, UK and Switzerland) |
| PostHog (recordings, autocapture) | Yes, by default | **Yes**, unless configured to run cookieless |
| Google Analytics | Yes | **Yes** |
| Embedded Tally form | Technical cookies for the form | Usually no; check their docs |
| Crisp chat widget | Yes, to keep the conversation | Usually treated as functional; disclose it in the policy |
| Embedded YouTube video | Yes | **Yes**, or use `youtube-nocookie.com` and load on click |
| Meta, TikTok, LinkedIn pixels | Yes | **Yes** |

## Cookie banner in 10 minutes

Only needed if you use something marked **Yes** above. [CookieConsent](https://github.com/orestbida/cookieconsent) is free, open source and blocks scripts until the visitor agrees.

```html
<link rel="stylesheet" href="https://cdn.jsdelivr.net/npm/vanilla-cookieconsent@3/dist/cookieconsent.css">
<script defer src="https://cdn.jsdelivr.net/npm/vanilla-cookieconsent@3/dist/cookieconsent.umd.js"></script>
<script defer>
  window.addEventListener('load', () => {
    CookieConsent.run({
      categories: {
        necessary: { enabled: true, readOnly: true },
        analytics: {}
      },
      language: {
        default: 'en',
        translations: {
          en: {
            consentModal: {
              title: 'Can we record how you use the site?',
              description: 'We use session recordings to find what is confusing or broken. Nothing runs until you say yes.',
              acceptAllBtn: 'Accept',
              acceptNecessaryBtn: 'Reject',
              showPreferencesBtn: 'Choose'
            },
            preferencesModal: {
              title: 'Privacy preferences',
              acceptAllBtn: 'Accept all',
              acceptNecessaryBtn: 'Reject all',
              savePreferencesBtn: 'Save',
              sections: [
                { title: 'Necessary', description: 'Required for the site to work.', linkedCategory: 'necessary' },
                { title: 'Analytics', description: 'Session recordings and heatmaps (Microsoft Clarity).', linkedCategory: 'analytics' }
              ]
            }
          }
        }
      }
    });
  });
</script>
```

Then mark each script that needs consent so it stays off until the visitor accepts:

```html
<script type="text/plain" data-category="analytics">
  /* e.g. the Clarity snippet */
</script>
```

Reject must be as easy as accept: same size, same page. Add a "Cookie settings" link in the footer that calls `CookieConsent.showPreferences()`.

## What you always need

1. **A privacy policy**, linked from every page (usually the footer). It must say:
   - who you are and how to contact you;
   - what data you collect (newsletter emails, form messages, technical error data, session recordings);
   - why, and on what legal basis (consent for the newsletter and recordings, legitimate interest for security and error tracking);
   - **which providers receive it and where they are based**: list the tools you actually use;
   - how long you keep it and how to ask for deletion.
2. **Explicit newsletter consent**: an unticked checkbox and double opt-in.
3. **A data processing agreement (DPA)** with providers that handle personal data: Brevo, Resend, Sentry, Tally, Crisp, Supabase, Clarity, PostHog. Usually you accept it in the account dashboard, or it's part of their terms.

## Providers outside the EU

Many picks are US companies. You can use them, but list them in your privacy policy. Most rely on the EU-US Data Privacy Framework or standard contractual clauses; check their privacy page or DPA.

To keep data in the EU where it's easy:

- analytics → Umami **self-hosted** on an EU server;
- recordings and product analytics → PostHog **EU cloud**;
- newsletter → Brevo (France) or self-hosted Listmonk;
- forms → Tally (Belgium);
- live chat → Crisp (France);
- errors → Sentry with the **EU data region**, chosen when you create the organization;
- database → Supabase or Neon in an **EU region**.

## Privacy policy generators

Starting from a generator is fine, but check the list of providers matches the tools you really use.
