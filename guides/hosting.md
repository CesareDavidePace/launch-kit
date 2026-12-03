# Hosting on Cloudflare Pages

**Time:** 10 minutes.
**Good for:** static sites and frameworks that build to static files (Astro, Vite, Next.js static export, Hugo, plain HTML). Dynamic bits can run as Pages Functions. App that needs a server? See [Cloudflare Workers](#apps-that-need-a-server-cloudflare-workers) below.

## Steps

1. Push your code to GitHub or GitLab.
2. Cloudflare → **Workers & Pages → Create → Pages → Connect to Git** → pick the repository.
3. Set the **build command** and **output directory**:

   | Framework | Build command | Output |
   |---|---|---|
   | Vite / React | `npm run build` | `dist` |
   | Astro | `npm run build` | `dist` |
   | Next.js (static export) | `npx next build` | `out` |
   | Plain HTML | *(empty)* | `/` |

   Next.js static export needs `output: 'export'` in `next.config` and works only without server features: no API routes with dynamic responses, middleware, ISR, server actions, cookies or headers read on the server, dynamic routes without `generateStaticParams`, or the default image optimizer. If you use any of them, see Workers below.

4. Save. Every `git push` to `main` deploys to production; other branches get their own preview URL.
5. **Custom domains → Set up a domain**: add `yourdomain.com` and `www.yourdomain.com`. If Cloudflare runs your DNS, the records are created for you.

## Limits to watch

- 500 builds per month. Deploying every commit on several branches eats them faster than you'd think.
- Environment variables are set separately for Production and Preview.

## Apps that need a server: Cloudflare Workers

A Next.js app with login usually uses server rendering, middleware or server actions, and those don't fit on Pages. Run it on **Cloudflare Workers** instead (free: 100,000 requests a day, commercial use allowed).

1. Cloudflare's current recommendation for Next.js is **vinext** (a Vite plugin, in beta); for an app that doesn't work with it yet, use the **OpenNext** adapter (`@opennextjs/cloudflare`). Follow the [Next.js on Workers guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/nextjs/) for the exact commands.
2. Connect the GitHub repository under **Workers & Pages → Create → Import a repository** so every push deploys.
3. Add environment variables and secrets under the Worker's **Settings → Variables and Secrets**.
4. Add your custom domain under **Settings → Domains & Routes**.

Watch the 100,000 requests a day and 10 ms of CPU per request: past them, Workers Paid costs $5 a month.

## If you use Vercel instead

Vercel's Hobby plan is **for personal, non-commercial use only**. If the project makes money, even through ads or affiliate links, you need Pro ($20 a month per member). Cloudflare Pages has no such restriction.

**Moving a domain from Vercel to Pages:** deploy on Pages first and check the `*.pages.dev` preview. Then delete the DNS record that points to Vercel (Pages won't add its own while it exists), add the custom domain in Pages, and only then remove the domain from the Vercel project.
