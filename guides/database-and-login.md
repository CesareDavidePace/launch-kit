# Database & login with Supabase

**Time:** 20 minutes.
**Skip this if** your site is static and doesn't store user data.

## Steps

1. Create a project on supabase.com. Pick a **region close to your users** (for Europe: Frankfurt, London, Paris or Stockholm).
2. Save the database password somewhere safe; you can't see it again.
3. **Project Settings → API:** copy the project URL and the `anon` public key into your app's environment variables. The `service_role` key stays on the server only, never in the browser.
4. **Turn on Row Level Security** for every table that holds user data, then add policies. Without RLS, anyone with your public key can read the table.

   ```sql
   alter table profiles enable row level security;

   create policy "Users read their own profile"
     on profiles for select
     using (auth.uid() = id);
   ```

5. **Authentication → Providers:** enable email (magic link or password) and any social logins you want. For Google or GitHub login you create an OAuth app on their side and paste the keys here.
6. **Authentication → URL Configuration:** set your production domain as the Site URL, or login emails will link to `localhost`.
7. **Authentication → Emails → SMTP Settings:** turn on custom SMTP before real users sign up. The built-in sender delivers only 2 emails an hour and only to your team's addresses. With Resend: host `smtp.resend.com`, port 465, user `resend`, password = a Resend API key, sender `no-reply@mail.yourdomain.com`. With Brevo instead: host `smtp-relay.brevo.com`, port 587, your Brevo SMTP login and an SMTP key (its 300 emails a day are shared with your newsletter). Then raise the email rate limit under **Authentication → Rate Limits** (it starts at 30 an hour).

## The two free-plan traps

- **Pausing.** A free project pauses after a week with no activity and stays offline until you resume it from the dashboard. Fine for something you use daily; risky for a site that gets occasional visits. If that's you, look at Neon (scales to zero instead of pausing) or budget for Supabase Pro.
- **No automatic backups.** Export your data regularly:

  ```bash
  supabase db dump --db-url "$DATABASE_URL" -f backup.sql
  ```

  Then store the file off-site, for example in [Cloudflare R2](https://developers.cloudflare.com/r2/).

## Login only, database elsewhere?

Use **Clerk**: drop-in sign-in, sign-up and profile components, free up to 50,000 monthly retained users.
