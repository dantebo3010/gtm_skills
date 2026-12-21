# 0-to-1,000 Customer GTM Agency

Turn your AI coding agent into a **full Go-To-Market (GTM) team** for any product.

Instead of giving you generic marketing advice, it interviews you like a real agency, learns everything about your product, researches your market, and helps you take your product from **0 to your first 1,000 customers**—step by step.

---

## Setup (Pick Your Tool)

You only need **Python 3** and **Git** installed.

### Antigravity
```bash
# macOS / Linux
git clone https://github.com/phaneendra2429/gtm_skills.git ~/.gemini/config/plugins/gtm-agency

# Windows (PowerShell)
git clone https://github.com/phaneendra2429/gtm_skills.git "$env:USERPROFILE\.gemini\config\plugins\gtm-agency"
```
Restart or start a new chat—the **0-to-1,000 GTM Agency** plugin turns on automatically.

### Claude Code
```bash
git clone https://github.com/phaneendra2429/gtm_skills.git /tmp/gtm-agency
mkdir -p ~/.claude/skills ~/.claude/agents
cp -r /tmp/gtm-agency/skills/* ~/.claude/skills/
cp /tmp/gtm-agency/agents/*.md ~/.claude/agents/
```

### OpenAI Codex
```bash
git clone https://github.com/phaneendra2429/gtm_skills.git /tmp/gtm-agency
mkdir -p ~/.codex/skills
cp -r /tmp/gtm-agency/skills/* ~/.codex/skills/
```

### Codestral / Mistral (or any other AI coding tool)
Clone this repo into your project's skills folder (`.agents/skills/` or your tool's custom instructions folder):
```bash
git clone https://github.com/phaneendra2429/gtm_skills.git /tmp/gtm-agency
mkdir -p .agents/skills
cp -r /tmp/gtm-agency/skills/* .agents/skills/
```
If your tool uses a single rules/prompt file, you can also point it directly to `skills/gtm-agency/SKILL.md`.

---

## How to Use It

1. Open your product folder (or any empty folder) in your AI tool.
2. Start a chat and say:

   > **"Run a 0-to-1,000 GTM plan for my product. Start by interviewing me."**

3. Answer the questions (3–5 at a time). It will read your codebase or website if you share one, research your competitors, and save every deliverable in a neat folder for your product.
4. Review and approve the **One-Page GTM Play Card** before moving into ads, content, or outreach.

### Commands by Stage

You can run the full journey with `gtm-agency`, or jump straight into any stage using its skill/command name:

| Stage | Command / Skill | What It Does | Example Prompt |
| :--- | :--- | :--- | :--- |
| **All Stages (Start Here)** | `gtm-agency` | Interviews you, manages all stages, and coordinates the full team | *"Use `gtm-agency` to build a 0-to-1,000 GTM plan for my product."* |
| **Stage 1: Foundation** | `gtm-strategist` | Locks ideal customer, urgent pain, competitor gaps, pricing & Play Card | *"Use `gtm-strategist` to audit my positioning, ICP, and pricing."* |
| **Stage 1 & 4: Tracking & Profit** | `gtm-revops-expansion` | Sets up funnel tracking, checks profit/payback, and spots bottlenecks | *"Use `gtm-revops-expansion` to check my pricing, CAC payback, and lead targets."* |
| **Stage 2: Copy & Hooks** | `gtm-hook-content` | Researches ads, writes 50 hooks & landing copy, checks readability | *"Use `gtm-hook-content` to write 50 ad hooks and landing page copy."* |
| **Stage 2–3: Data & Tools** | `gtm-engineer` | Builds target company CSVs, free grader tools & AI workflow helpers | *"Use `gtm-engineer` to build a list of 25 target companies and a free grader tool."* |
| **Stage 3: Growth Channel** | `gtm-channel-demand` | Picks 1 growth channel, builds weekly volume & follow-up sequences | *"Use `gtm-channel-demand` to pick my best channel and build a weekly plan."* |
| **Stage 3: Sales & Closing** | `gtm-consultative-closer` | Creates discovery call scripts, live demos & objection handlers | *"Use `gtm-consultative-closer` to write my sales call script and objection guide."* |

---

## What You Can Do With It

### 1. Nail Your Strategy & Pricing (Before Spending a Dollar)
- **Deep Product Interview:** Answers are saved so you never have to repeat yourself.
- **Live Competitor Research:** Scans competitor websites, pricing pages, and user reviews to find gaps you can own.
- **Ideal Customer & Positioning:** Turns vague feature lists into a sharp, urgent problem buyers will actually pay to fix.
- **Pricing & Offer Design:** Helps you structure a launch offer (free case-study cohort or upfront pricing) and a clear plan to raise prices as you grow.
- **One-Page GTM Play Card:** Puts your entire strategy on one clean page so every ad, email, and sales call stays aligned.

### 2. Write High-Converting Copy & Content
- **Ad Library Research:** Looks at long-running competitor ads to see what hooks are already working in your market.
- **50-Hook Cram Session:** Generates 50 ready-to-test hooks (40 proven angles + 10 fresh experiments) tailored to cold and warm buyers.
- **Simple, Clear Writing:** Automatically checks your headlines and landing pages so they read at a simple 3rd-grade level—no corporate buzzwords.
- **Full Assets:** Drafts landing page copy, outreach messages, ad variations, and helpful content guides.

### 3. Pick One Channel & Build Real Pipeline
- **Single-Channel Focus:** Helps you pick the **one** best channel for your stage (cold outbound, paid ads, content, LinkedIn, etc.) instead of burning out across five at once.
- **Weekly Execution Plan:** Gives you exact weekly targets and follow-up sequences for the ~80% of visitors who aren't ready to buy on day one.

### 4. Build Prospect Lists & Free Lead-Gen Tools
- **Target Account List:** Researches real companies that fit your ideal buyer, scores them, and exports a clean CSV ready for outreach.
- **Interactive Lead Magnets:** Can actually **code** free mini-tools for your site—like a grader, ROI calculator, or quick audit tool—to attract leads automatically.
- **AI Workflow Blueprints:** Designs human-reviewed inbound lead triage, outbound research helpers, and call-review checklists.

### 5. Close More Customers
- **Live Demo & Discovery Playbook:** Gives you a step-by-step call guide (what to ask, how to show value live, and how to handle tough objections without sounding salesy).
- **Qualification Checklist:** Helps you spot serious buyers early so you don't waste weeks on dead deals.

### 6. Track Real Profit & Scale Safely
- **Unit Economics Check:** Calculates your true profit per customer (after delivery costs), how fast you earn back your marketing spend, and how many leads you need each week to hit your goal.
- **Proof & Expansion:** Sets up Day 1 / 30 / 60 / 90 customer check-ins to turn real results into strong case studies, and spots what will break first before you scale.

### 7. Guided Portal & Account Setup (When Using a Browser-Enabled Tool)
If your AI tool has a built-in browser (like Antigravity), it can also help you **inside real websites**—researching ad libraries, drafting ad campaigns or CRM stages, and walking you through setting up new accounts.

**Safety First:** It will **always pause and hand control to you** before creating an account, entering passwords or 2FA codes, solving a CAPTCHA, adding a credit card, approving ad spend, or sending live messages to real people.
