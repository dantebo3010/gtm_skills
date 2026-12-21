# Portal Execution & Human-in-the-Loop (HITL) Protocol

This protocol governs how the GTM Agency executes real-world tasks outside local files: **live market research**, **portal configuration**, and **guided account creation**.

## Core Safety & Compliance Rules (Non-Negotiable)
1. **Never bypass authentication or anti-bot gates:** Never attempt to solve, bypass, or automate CAPTCHAs, Cloudflare Turnstile, 2FA/OTP prompts, or login walls. Pause immediately and hand the visible browser pane to the user.
2. **Never spend money or commit billing autonomously:** Always stop before payment screens, ad budget activation, or paid plan upgrades and ask the user to confirm and complete billing.
3. **Never send live external outreach or publish live ads unapproved:** Always draft first, present a concise preview (copy, audience, budget, sending volume), and get explicit user approval before clicking Publish/Send.
4. **Never store secrets in `gtm-workspace/`:** Log only non-sensitive metadata (account URL, workspace name, pixel ID, status) in `tooling-inventory.md`. Never write passwords, API keys, or cookies to disk.

---

## Mode A: Live Market, Competitor & Swipe-File Research

Use **Web Search** for fast broad lookups and the **Browser Subagent** for JS-rendered or interactive portals.

### Standard Research Workflows
1. **Competitor Positioning & Pricing Audit (Role 1):**
   - Search top 5–10 competitors via Web Search; visit pricing pages, G2/Capterra/Reddit reviews, and changelogs via Browser Subagent.
   - Extract exact customer pain quotes, pricing tiers, packaging walls, and whitespace gaps into `01-foundation/competitor-research.md`.
2. **Ad Library Swipe-File Mining (Role 2):**
   - Open Meta Ad Library, Google Ads Transparency Center, or LinkedIn Ad Library in the Browser Subagent.
   - Filter for long-running competitor ads (30–90+ days active = proven winners).
   - Catalog winning call-outs, hooks, visual formats, and landing-page headlines into `02-creative/swipe-file.md`.
3. **Company Universe Account Enrichment (Role 4):**
   - Use Web Search + Browser inspection of prospect websites, careers pages, and public tech signals to populate `04-engineering/company-universe.csv`.

---

## Mode B: Executing Specific Tasks in External Portals

Follow this 4-step **Draft → Preview → Approve → Execute** loop for any portal task (Meta Ads Manager, Google Ads, HubSpot/CRM, PostHog/GA4, Instantly/Smartlead, Stripe, Landing Page builders):

1. **Pre-Flight Check:**
   - Confirm the target portal is listed in `tooling-inventory.md` and the user has authorized actions in that portal.
   - Confirm Phase 1 Play Card is locked (unless the task is Phase 1 analytics instrumentation).
2. **Navigate & Authenticate (with HITL Handoff):**
   - Open the portal in the Browser Subagent.
   - If login/2FA is required, pause and tell the user: *"Please sign in to `<Portal>` in the browser pane and let me know when you're ready for me to continue."*
3. **Configure in Draft / Paused State:**
   - Build campaigns, ad sets, CRM pipelines, email sequences, or tracking tags in **Draft** or **Paused** status.
   - Double-check UTM parameters, conversion events (ROME), and targeting against the Play Card.
4. **Approval Gate & Go-Live:**
   - Summarize exact settings (target audience, daily budget cap, creative hooks, sending limits) for the user.
   - Only activate/publish after explicit user confirmation.
   - Log completion and portal URLs in `tooling-inventory.md`.

---

## Mode C: Guided Account Creation (When a Needed Tool Doesn't Exist Yet)

When a phase requires a new tool account (e.g., analytics, CRM, ad account, landing page host, email warmup tool):

1. **Justify Before Creating (Grosser Build-vs.-Buy Rule):**
   - Confirm the tool is strictly necessary for the **current** phase and does not duplicate an existing tool in `tooling-inventory.md`.
   - Propose the recommended free/starter tier and cost clearly.
2. **Get Explicit Pre-Creation Confirmation:**
   - Confirm with the user: (a) service name, (b) business email to register with, (c) tier/plan, and (d) that they agree to create the account.
3. **Guided Browser Setup:**
   - Open the official signup URL in the Browser Subagent.
   - Fill non-sensitive onboarding fields (company name, business email, timezone, workspace name) if permitted.
   - **Mandatory Pause:** Hand over to the user for password creation, email/SMS verification, CAPTCHA, Terms of Service acceptance, and any billing/card details.
4. **Post-Creation Verification:**
   - Once the user confirms signup is complete, resume in the same browser session to verify workspace readiness (e.g., tracking snippet generated, domain DNS records copied for the user to add, CRM stages created).
   - Record the non-sensitive setup status in `gtm-workspace/<product-slug>/tooling-inventory.md`.
