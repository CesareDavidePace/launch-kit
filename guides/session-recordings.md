# Session recordings & heatmaps

**Time:** 15 minutes.
**What you get:** replays of real visits (where people hesitate, what they never scroll to, which button they click three times in frustration) and heatmaps of clicks and scroll depth. Analytics tell you *how many*; recordings tell you *why*.

## Before you start: consent

Recording tools set cookies or similar identifiers, so in the EU, UK and Switzerland **you need the visitor's consent before loading them**. Microsoft states this explicitly for Clarity. Set up the [cookie banner](../gdpr/README.md#cookie-banner-in-10-minutes) first and load the recording script only after a "yes".

## Option A: Microsoft Clarity (free, no traffic limits)

1. Sign up at clarity.microsoft.com → **New project** → enter your site.
2. Copy the tracking code. Load it **through the cookie banner** in the `analytics` category, so it runs only after consent:

   ```html
   <script type="text/plain" data-category="analytics">
     (function(c,l,a,r,i,t,y){
       c[a]=c[a]||function(){(c[a].q=c[a].q||[]).push(arguments)};
       t=l.createElement(r);t.async=1;t.src="https://www.clarity.ms/tag/"+i;
       y=l.getElementsByTagName(r)[0];y.parentNode.insertBefore(t,y);
     })(window, document, "clarity", "script", "YOUR-PROJECT-ID");
   </script>
   ```

   (Copy the exact snippet from your Clarity dashboard; only the `type` and `data-category` attributes are added.)

3. **Mask sensitive content.** Add `data-clarity-mask="true"` to any element that may show personal data (account pages, forms, addresses).
4. Rules: don't use Clarity on sites aimed at under-18s, and remember recordings are kept for 30 days.

### How to use it

- **Filter by "rage clicks" and "dead clicks"** first: they point straight at broken or confusing UI.
- **Heatmap your landing page** after 100–200 visits: if nobody scrolls past the first screen, the most important content goes there.
- Watch 10 recordings a week. Don't try to watch them all.

## Option B: PostHog

Pick PostHog if you also want product analytics (funnels, retention), feature flags or in-app surveys in the same tool. Use the **EU cloud** for European users:

```js
posthog.init('YOUR-PROJECT-KEY', {
  api_host: 'https://eu.i.posthog.com',
  person_profiles: 'identified_only',
});
```

Free each month: 5,000 recordings and 1 million events. Autocapture records every click and burns through events quickly, so **set a billing limit per product** before you add a card.
