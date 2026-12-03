# Forms & feedback with Tally

**Time:** 10 minutes.

## Three forms to have on launch day

1. **"Report a problem"**: one open question, an optional email field, and a hidden field with the page it came from.
2. **"What's missing?"**: tells you what to build next.
3. **Waitlist / notify me**: email plus explicit consent to the newsletter.

## Steps

1. Build the form at tally.so (it writes like a Notion page).
2. **Share → Embed** and choose *popup*, so it opens from a button without taking people off your site.
3. **Hidden fields:** add a hidden field called `page` to the form, then pass it in the link so you know where the report came from:

   ```html
   <a href="https://tally.so/r/FORM-ID?page=/pricing" target="_blank">Report a problem</a>
   ```

   For popup embeds the same value goes in the `data-tally-*` attributes; the Share dialog generates the exact code.

4. **Integrations:** connect Brevo for the waitlist, and an email or Slack notification for problem reports.

## Privacy

Tally is based in Belgium, inside the EU. Say in one line on the form what you'll do with the data, and make the newsletter checkbox **unticked** by default.
