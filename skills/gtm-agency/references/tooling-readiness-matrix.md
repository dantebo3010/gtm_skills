# Tooling & Portal Readiness Matrix

Use this matrix to choose the right execution tool for every GTM task across all six Master Roles.

| GTM Task | Owning Role | Primary Tool Path | Human-in-the-Loop Gate | Output Artifact |
| :--- | :--- | :--- | :--- | :--- |
| **Competitor & Review Mining** | Role 1 (Strategist) | Web Search + Browser Subagent | None (read-only public web) | `01-foundation/competitor-research.md` |
| **Unit Economics & Pricing Ladder** | Role 1 & Role 6 | `scripts/unit_economics.py` | Founder approves pricing & margin assumptions | `06-revops/rome-plan.md` |
| **Phase Gate Validation** | Agency Director | `scripts/validate_gate.py` | Founder signs off on Play Card | `state.json` |
| **Ad Library Swipe-File Research** | Role 2 (Hook Master) | Browser Subagent (Meta / Google / LinkedIn Ad Libraries) | None (read-only) | `02-creative/swipe-file.md` |
| **3rd-Grade Readability QA** | Role 2 (Hook Master) | `scripts/readability_check.py` | None (automated QA) | `02-creative/hook-cram-session.md` |
| **Company Universe Account DB** | Role 4 (GTM Engineer) | `scripts/company_universe.py` + Web Search | Founder approves ICP scoring weights | `04-engineering/company-universe.csv` |
| **Engineering-as-Marketing Grader** | Role 4 (GTM Engineer) | Local web app code + Browser preview | Founder approves deployment target | `04-engineering/grader/` |
| **Paid Ads Setup (Meta / Google)** | Role 3 (Channel Master) | Browser Subagent (Draft/Paused mode) | Login/2FA, billing, budget cap, & Publish approval | `03-channel/channel-plan.md` |
| **Cold Outbound Setup (Instantly / Smartlead / Apollo)** | Role 3 & Role 4 | Browser Subagent + CSV upload from `company_universe.py` | Account creation, DNS/SPF/DKIM, & Launch approval | `03-channel/outbound-sequences.md` |
| **CRM & Pipeline Setup (HubSpot / Pipedrive / Attio)** | Role 5 & Role 6 | Browser Subagent (or optional CRM MCP if installed) | Account creation, login, & stage sign-off | `05-sales/crm-stages.md` |
| **Analytics & ROME Instrumentation (PostHog / GA4 / Mixpanel)** | Role 6 (RevOps) | Browser Subagent + codebase snippet integration | Account creation, login, & production deploy approval | `06-revops/rome-plan.md` |
| **Play Card & Wiki Sync (Optional)** | Agency Director | Optional Notion / Google Docs MCP (if user connects) | User authorizes workspace destination | External Notion/Doc link in `tooling-inventory.md` |

## Cross-Harness Fallback Behavior
When this skill pack runs in a harness **without** a built-in Browser Subagent (e.g., pure CLI Codex or Claude Code without browser MCP):
- **Research tasks** fall back to Web Search / CLI fetch tools.
- **Portal configuration & account creation tasks** produce exact, click-by-click **Operator Runbooks** (including copy-pasteable CSVs, UTMs, ad copy, and DNS/tracking snippets) so the founder or a browser-enabled agent can execute them with zero ambiguity.
