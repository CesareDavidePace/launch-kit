# Run your stack with Claude (MCP & APIs)

An **MCP server** is a plug that lets an AI assistant use a service directly: read your data, create things, change settings. Connect the ones you use and you can manage your whole launch stack from one conversation.

The [table in the README](../README.md#run-your-stack-with-claude) lists, for every tool, whether it has an official MCP server, its endpoint, and its API docs.

## What you can do with it

- "Add an uptime monitor for `/pricing` and alert me on Discord." (UptimeRobot, Better Stack)
- "What are the top 5 errors this week, and which one affects the most users?" (Sentry)
- "Which pages have the highest rage-click rate?" (Clarity, PostHog)
- "Create a feedback form with a 1–5 rating and a comment box." (Tally)
- "Schedule these 5 posts, one a day at 9:00, on LinkedIn and Bluesky." (Buffer)
- "Draft a newsletter about the new feature and send it to the 'beta' list as a test." (Brevo, MailerLite)
- "Why did the last deploy fail?" (Vercel, Cloudflare)
- "Add a `plan` column to `profiles` and write the RLS policy." (Supabase, Neon)
- "List last month's failed payments." (Stripe)

## How to connect

### Claude (web, desktop, mobile)

Many of these services are already in Claude's connector directory (Supabase, Neon, Stripe, Vercel, Microsoft Clarity and others). Open **Settings → Connectors**, search for the service and connect it.

For the others, choose **Add custom connector**, paste the **remote endpoint** from the README table, and sign in when asked (OAuth).

### Claude Code

```bash
claude mcp add --transport http sentry   https://mcp.sentry.dev/mcp
claude mcp add --transport http supabase https://mcp.supabase.com/mcp
claude mcp add --transport http stripe   https://mcp.stripe.com
```

Then run `/mcp` inside Claude Code to sign in to each one.

### Servers without a remote endpoint

Some official servers run locally on your computer (Microsoft Clarity, for example) and community servers usually do. Follow the **docs** link in the README table: it's typically an `npx` or `uvx` command plus an API key in an environment variable.

## Use it safely

An MCP server acts with **your** permissions. A wrong prompt, or a malicious instruction hidden in an email, a form response or a web page the assistant reads, can trigger real actions.

1. **Start read-only.** Several servers have a read-only mode: Supabase (`?read_only=true` on the URL), Neon (`?readonly=true`), UptimeRobot and Better Stack (read-only API keys). Turn on write access only for the jobs that need it.
2. **Point databases at a dev branch or project**, never straight at production data.
3. **Use test mode for payments.** Stripe has a separate test environment: use it until you trust the workflow.
4. **Keep approval prompts on** for actions that send, publish, delete or charge: emails, social posts, refunds.
5. **Least-privilege API keys.** When a server asks for a key, create one just for it, with the minimum scope, and revoke it when you stop using it.
6. **Prefer official servers.** For 🧩 community servers, read the code or at least the README before giving them a key, and check when the repo was last updated.

## Using the APIs directly

Every tool in the kit with an API has a link in the table. Typical uses for a small project:

- a **GitHub Action** that runs every morning, pulls yesterday's numbers from Umami, Sentry and Stripe, and posts a summary to Discord or Slack;
- a **webhook** from Tally or Stripe that adds the person to your Brevo list;
- a **script** that creates the same monitors in UptimeRobot for every new project.

Keep API keys in your CI's secrets (GitHub → Settings → Secrets and variables → Actions), never in the repository.
