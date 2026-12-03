# Search engines & speed

**Time:** 20 minutes.

## First: three things your site needs

1. **`/sitemap.xml`**, the list of your pages. Most frameworks have a plugin that generates it (`@astrojs/sitemap`, `next-sitemap`...).
2. **`/robots.txt`**:

   ```
   User-agent: *
   Allow: /
   Sitemap: https://yourdomain.com/sitemap.xml
   ```

3. A unique `<title>` and `<meta name="description">` on every page, plus a preview image for social media:

   ```html
   <meta property="og:title" content="...">
   <meta property="og:description" content="...">
   <meta property="og:image" content="https://yourdomain.com/og.png">  <!-- 1200×630 -->
   ```

## Google Search Console

1. search.google.com/search-console → **Add property → Domain** → `yourdomain.com`.
2. Add the TXT record it gives you in Cloudflare DNS. Verification usually passes in minutes.
3. **Sitemaps** → submit `https://yourdomain.com/sitemap.xml`.
4. For your most important pages: **URL Inspection → Request indexing**.

Data starts arriving after a few days. From then on you see which searches find you, which is the best hint for what to write next.

## Bing Webmaster Tools

bing.com/webmasters → **Import from Google Search Console**. One click, and you also cover the engines that use Bing's index.

## Speed: PageSpeed Insights

1. Run your homepage and your most important page at pagespeed.web.dev, on **Mobile**.
2. Fix the top items in order. On a new site they are almost always:
   - images too large → serve WebP or AVIF at the size they're displayed, with `width` and `height` set;
   - render-blocking scripts → add `defer`, load third-party widgets (chat, recordings) after the page;
   - fonts → self-host them and use `font-display: swap`.
3. Aim for green on **LCP**, **INP** and **CLS**. Real-user data appears only once you have enough traffic; until then you see lab results.
