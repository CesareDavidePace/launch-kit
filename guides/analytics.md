# Visitor analytics with Umami

**Time:** 5 minutes on Cloud, 30 minutes self-hosted.
**Why Umami:** no cookies and no personal data, so you don't need a consent banner just for analytics (see [GDPR](../gdpr/README.md)).

## Option A: Umami Cloud (free up to 100,000 events a month)

1. Sign up at cloud.umami.is → **Websites → Add website**.
2. Copy the tracking script into the `<head>` of every page:

   ```html
   <script defer src="https://cloud.umami.is/script.js"
           data-website-id="YOUR-WEBSITE-ID"></script>
   ```

3. Open your site in another window: the visit shows up in real time.

## Option B: self-hosted

Use the [`docker-compose` in this repo](../self-host/). The script becomes:

```html
<script defer src="https://stats.yourdomain.com/script.js"
        data-website-id="YOUR-WEBSITE-ID"></script>
```

## Track an action (event)

An attribute on the button is enough:

```html
<button data-umami-event="signup-click">Sign up</button>
```

Or from JavaScript:

```js
umami.track('signup', { plan: 'free' });
```

On the free Cloud plan every event counts toward the 100,000. Track the 3–5 actions that matter, not every click.

## Exclude your own visits

In the browser console on your site:

```js
localStorage.setItem('umami.disabled', 1)
```

## Where people come from

Add UTM parameters to every link you share (`?utm_source=reddit&utm_campaign=launch`). Umami groups visits by them, so you see which post actually brought people.
