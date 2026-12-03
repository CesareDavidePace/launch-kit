# Hosting on Cloudflare Pages

**Time:** 10 minutes.
**Good for:** static sites and frameworks that build to static files (Astro, Vite, Next.js static export, Hugo, plain HTML). Dynamic bits can run as Pages Functions.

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

4. Save. Every `git push` to `main` deploys to production; other branches get their own preview URL.
5. **Custom domains → Set up a domain**: add `yourdomain.com` and `www.yourdomain.com`. If Cloudflare runs your DNS, the records are created for you.

## Limits to watch

- 500 builds per month. Deploying every commit on several branches eats them faster than you'd think.
- Environment variables are set separately for Production and Preview.

## If you use Vercel instead

Vercel's Hobby plan is **for personal, non-commercial use only**. If the project makes money, even through ads or affiliate links, you need Pro. Cloudflare Pages has no such restriction.
