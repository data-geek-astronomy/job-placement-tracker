import os
import json
import gradio as gr

ENV_OPENAI_KEY = os.environ.get("OPENAI_API_KEY", "")

# ---------------------------------------------------------------------------
# Demo scenarios — fully pre-computed, no API key needed
# ---------------------------------------------------------------------------

DEMO_SCENARIOS = [
    {
        "name": "Sarah Chen",
        "university": "Stanford GSB",
        "grad_year": "2021",
        "old_title": "Product Manager",
        "old_company": "Google",
        "new_title": "Director of Product",
        "new_company": "Meta",
        "email": "sarah.chen@alumni.stanford.edu",
        "summary": (
            "Sarah Chen made a significant leap from Product Manager at Google to Director of Product at Meta, "
            "representing a major promotion into senior leadership within Big Tech. "
            "This transition highlights her rapid career growth and increasing influence in the product space just three years after her MBA."
        ),
        "email_subject": "Congratulations on Your Director Role at Meta, Sarah!",
        "email_body": (
            "Dear Sarah,\n\n"
            "Congratulations on your incredible promotion to Director of Product at Meta! "
            "We've been following your career journey since your graduation from Stanford GSB in 2021, and it's truly inspiring "
            "to see how quickly you've risen to a senior leadership position within one of the world's most influential tech companies. "
            "This is a tremendous achievement, and the entire Stanford alumni community is proud of you.\n\n"
            "We would love to feature your story in our upcoming alumni success series. "
            "Your transition from PM at Google to Director at Meta in just a few years is exactly the kind of journey "
            "that inspires current students and recent graduates. Would you be willing to share a few reflections on "
            "what drove your growth, how your Stanford MBA prepared you, and any pivotal decisions along the way?\n\n"
            "Additionally, we'd be honored if you'd consider joining our mentorship program. "
            "Your experience navigating Big Tech and climbing to a Director-level role would be invaluable to our current MBA students "
            "who aspire to similar paths. Please let us know if you'd be open to a 30-minute virtual session this semester. "
            "We look forward to celebrating your success with the broader community!\n\n"
            "Warmly,\nThe Stanford GSB Alumni Relations Team"
        ),
        "linkedin_msg": (
            "Hi Sarah! Huge congratulations on becoming Director of Product at Meta — "
            "an amazing leap from Google PM! Stanford GSB is so proud. "
            "Would love to feature your story. 🎓"
        ),
        "newsletter": "Yes",
        "newsletter_reason": (
            "High-profile promotion into Big Tech senior leadership within 3 years of graduation — "
            "an aspirational story for current MBA students interested in product management careers."
        ),
    },
    {
        "name": "James Okafor",
        "university": "MIT CSAIL",
        "grad_year": "2020",
        "old_title": "Software Engineer",
        "old_company": "Nimble Robotics (startup)",
        "new_title": "Senior Software Engineer",
        "new_company": "Tesla",
        "email": "j.okafor@alum.mit.edu",
        "summary": (
            "James Okafor transitioned from a Software Engineer role at Nimble Robotics, an early-stage startup, "
            "to Senior Software Engineer at Tesla, combining a promotion with a move to a high-profile technology company. "
            "This move reflects both his technical growth and the value that startup experience brings to large-scale engineering challenges."
        ),
        "email_subject": "James — Congrats on Joining Tesla as Senior SWE!",
        "email_body": (
            "Dear James,\n\n"
            "We were thrilled to see your recent career update — congratulations on joining Tesla as a Senior Software Engineer! "
            "Your journey from building systems at Nimble Robotics to contributing to Tesla's engineering mission is a fantastic example "
            "of how startup experience can accelerate career growth. The MIT CSAIL alumni community is excited to see you thrive "
            "at the intersection of software and hardware innovation.\n\n"
            "We'd love to hear more about your experience making this transition. "
            "How did your time in the startup world prepare you for Tesla's engineering environment? "
            "What advice would you give to current MIT CS students who are weighing startup opportunities against larger tech companies? "
            "Your perspective could be incredibly valuable to students navigating these same decisions right now.\n\n"
            "We'd also like to invite you to speak at our annual Engineering Careers Panel this fall. "
            "Your real-world journey from a fast-moving startup to a world-class engineering org like Tesla "
            "is exactly what our students need to hear. Please reply if you're interested and we'll coordinate dates. "
            "Congratulations again — we can't wait to see what you build!\n\n"
            "Best,\nMIT CSAIL Alumni Engagement"
        ),
        "linkedin_msg": (
            "James, congrats on the move to Senior SWE at Tesla! "
            "Your startup-to-Tesla path is an inspiration to MIT CS students. "
            "MIT CSAIL alumni office would love to feature your story!"
        ),
        "newsletter": "Yes",
        "newsletter_reason": (
            "Compelling startup-to-Big-Tech narrative with a promotion; highly relevant to CS students "
            "debating startup vs. established company career paths."
        ),
    },
    {
        "name": "Priya Sharma",
        "university": "Harvard Law School",
        "grad_year": "2019",
        "old_title": "Associate",
        "old_company": "Kirkland & Ellis",
        "new_title": "Partner",
        "new_company": "Kirkland & Ellis",
        "email": "psharma@law.harvard.edu",
        "summary": (
            "Priya Sharma achieved a landmark milestone by being elevated to Partner at Kirkland & Ellis, "
            "one of the world's top law firms, just five years after graduating from Harvard Law School. "
            "This promotion places her among a select group of attorneys who have made partner on an accelerated timeline."
        ),
        "email_subject": "Priya, Congratulations on Making Partner at Kirkland & Ellis!",
        "email_body": (
            "Dear Priya,\n\n"
            "We are overjoyed to extend our warmest congratulations on your elevation to Partner at Kirkland & Ellis! "
            "Achieving partnership at one of the most prestigious law firms in the world — and doing so just five years "
            "after your Harvard Law graduation — is an extraordinary testament to your dedication, legal acumen, and the "
            "exceptional reputation you've built within the firm. The Harvard Law School community is immensely proud of you.\n\n"
            "We would love to share your success story with our current students and fellow alumni. "
            "The path from Harvard Law to partnership at a top firm is a journey many of our students aspire to, "
            "and your insights on navigating the associate years, building client relationships, and distinguishing yourself "
            "in a competitive environment would be invaluable. Would you be open to a brief interview or written Q&A for our alumni spotlight?\n\n"
            "We'd also be delighted if you'd consider participating in our Law School Career Conference this spring "
            "as a featured panelist on BigLaw partnership tracks. Your firsthand experience would provide a rare and "
            "honest perspective that students cannot find in any textbook. Please don't hesitate to reach out — "
            "we would love to celebrate this achievement with you and the entire HLS community.\n\n"
            "With deep admiration,\nHarvard Law School Alumni Relations"
        ),
        "linkedin_msg": (
            "Priya — PARTNER at Kirkland & Ellis just 5 years out of HLS?! "
            "Absolutely phenomenal. Harvard Law is so proud. "
            "Would love to feature your journey for our students! 🏛️"
        ),
        "newsletter": "Yes",
        "newsletter_reason": (
            "Accelerated partnership at a top-10 global law firm is a marquee achievement; "
            "directly relevant to HLS students on BigLaw tracks and an exceptional hook for the alumni newsletter."
        ),
    },
    {
        "name": "Marcus Williams",
        "university": "Wharton School of Business",
        "grad_year": "2022",
        "old_title": "Strategy Consultant",
        "old_company": "McKinsey & Company",
        "new_title": "Founder & CEO",
        "new_company": "Luminary Labs (stealth startup)",
        "email": "mwilliams@wharton.upenn.edu",
        "summary": (
            "Marcus Williams made a bold entrepreneurial leap, leaving his Strategy Consultant role at McKinsey & Company "
            "to found Luminary Labs, a stealth-mode startup, just two years after completing his Wharton MBA. "
            "This transition from elite consulting to entrepreneurship is a path increasingly chosen by top MBA graduates."
        ),
        "email_subject": "Marcus — Wharton Cheers Your Leap Into Entrepreneurship!",
        "email_body": (
            "Dear Marcus,\n\n"
            "We just heard the exciting news — congratulations on founding Luminary Labs! "
            "Taking the leap from McKinsey to building your own company is a bold and inspiring move, "
            "and we have no doubt your Wharton training and consulting experience have set you up for success. "
            "The entrepreneurial spirit is alive and well in the Class of 2022, and you're leading the charge.\n\n"
            "We'd love to learn more about your journey and what you're building at Luminary Labs. "
            "The decision to go from a highly coveted consulting role to founding a startup is one that many Wharton students "
            "dream about but few execute on so early. What gave you the conviction to make the leap? "
            "What has surprised you most about the founder experience? Your candid perspective would resonate deeply "
            "with our current students who are weighing the entrepreneurship path.\n\n"
            "Wharton's Entrepreneurship Club and the Venture Lab would love to host you for a fireside chat this semester "
            "to share your story with current students. We're also exploring featuring Luminary Labs in our "
            "startup spotlight series as you emerge from stealth. Let's stay connected — we're rooting for you "
            "and can't wait to see what Luminary Labs becomes!\n\n"
            "Go Quakers!\nWharton Alumni & Entrepreneurship Office"
        ),
        "linkedin_msg": (
            "Marcus — founder life after McKinsey! "
            "Wharton is rooting for Luminary Labs. "
            "Would love to feature your entrepreneurship journey for our MBA students. Let's connect!"
        ),
        "newsletter": "Yes",
        "newsletter_reason": (
            "Consulting-to-founder story from a recent graduate is highly compelling for MBA students; "
            "entrepreneurship is a top career aspiration at Wharton and this narrative will generate strong engagement."
        ),
    },
    {
        "name": "Emily Rodriguez",
        "university": "Johns Hopkins School of Medicine",
        "grad_year": "2018",
        "old_title": "Resident Physician (Internal Medicine)",
        "old_company": "Johns Hopkins Hospital",
        "new_title": "Attending Physician",
        "new_company": "Mayo Clinic",
        "email": "e.rodriguez@alumni.jhmi.edu",
        "summary": (
            "Emily Rodriguez completed her residency training and transitioned to an Attending Physician role at Mayo Clinic, "
            "one of the most prestigious medical institutions in the world, eight years after starting her medical education at Johns Hopkins. "
            "This milestone marks the culmination of years of training and the beginning of her independent clinical career."
        ),
        "email_subject": "Dr. Rodriguez — Congratulations on Your Attending Role at Mayo Clinic!",
        "email_body": (
            "Dear Dr. Rodriguez,\n\n"
            "Congratulations on an extraordinary milestone — completing your residency and joining Mayo Clinic as an Attending Physician! "
            "After years of rigorous training that began right here at Johns Hopkins, you have earned the privilege of practicing "
            "independently at one of the most respected medical institutions in the world. "
            "This achievement is a testament to your perseverance, clinical excellence, and commitment to your patients. "
            "The entire Johns Hopkins Medicine community is incredibly proud of you.\n\n"
            "We would love to share your journey with current medical students who are just beginning the long road ahead. "
            "Your experience — from Hopkins medical student to resident to attending at Mayo Clinic — "
            "is an inspiring roadmap. Would you be willing to reflect on what sustained you through residency, "
            "what drew you to Mayo Clinic, and how you've grown as a clinician? "
            "Your story could be exactly what a struggling first-year student needs to hear.\n\n"
            "We'd also like to invite you to serve as a mentor in our MD Alumni Mentorship Program. "
            "Connecting with a Hopkins-trained attending at Mayo Clinic would be an incredible opportunity for our students "
            "interested in internal medicine and academic medicine careers. "
            "Even a single 30-minute call per semester can make a meaningful difference. "
            "We hope you'll consider it — and again, congratulations, Dr. Rodriguez. You've earned every bit of this.\n\n"
            "With pride and admiration,\nJohns Hopkins Medicine Alumni Affairs"
        ),
        "linkedin_msg": (
            "Dr. Rodriguez — attending physician at Mayo Clinic! "
            "What an incredible journey from Hopkins to one of the world's best hospitals. "
            "JHM alumni office would love to share your story with current students! 🏥"
        ),
        "newsletter": "Yes",
        "newsletter_reason": (
            "Residency completion and attending appointment at Mayo Clinic is a landmark medical career milestone; "
            "highly motivating for current medical students and a strong feature for the alumni newsletter's healthcare section."
        ),
    },
]


# ---------------------------------------------------------------------------
# HTML rendering helpers
# ---------------------------------------------------------------------------

CARD_CSS = """
<style>
  .tracker-wrap { font-family: 'Inter', 'Segoe UI', sans-serif; max-width: 860px; margin: 0 auto; padding: 4px 0; }
  .t-card {
    border-radius: 12px;
    padding: 16px 20px;
    margin-bottom: 14px;
    border: 1px solid;
  }
  .t-label {
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    margin-bottom: 6px;
  }
  .t-title { font-size: 18px; font-weight: 700; margin-bottom: 4px; }
  .t-sub   { font-size: 13px; opacity: 0.85; margin-bottom: 2px; }
  .t-body  { font-size: 14px; line-height: 1.65; white-space: pre-wrap; }
  .t-badge {
    display: inline-block;
    padding: 3px 10px;
    border-radius: 20px;
    font-size: 12px;
    font-weight: 600;
    margin-top: 4px;
  }
  .divider { border: none; border-top: 1px solid rgba(255,255,255,0.08); margin: 6px 0 12px; }
</style>
"""

def card(bg, border, label_color, label, content_html):
    return (
        f'<div class="t-card" style="background:{bg};border-color:{border};">'
        f'<div class="t-label" style="color:{label_color};">{label}</div>'
        f'{content_html}'
        f'</div>'
    )


def render_result(
    name, university, grad_year,
    old_title, old_company,
    new_title, new_company,
    summary, email_subject, email_body,
    linkedin_msg, newsletter, newsletter_reason,
):
    alumni_card = card(
        "rgba(59,130,246,0.15)", "rgba(96,165,250,0.4)", "#bfdbfe",
        "Alumni Profile",
        f'<div class="t-title" style="color:#e2e8f0;">{name}</div>'
        f'<div class="t-sub" style="color:#bfdbfe;">{university} &mdash; Class of {grad_year}</div>'
        f'<div class="t-sub" style="color:#93c5fd;">'
        f'<span style="opacity:0.7;">Previously:</span> {old_title} @ {old_company} &nbsp;&#8594;&nbsp; '
        f'<strong>{new_title} @ {new_company}</strong></div>',
    )

    change_card = card(
        "rgba(34,197,94,0.15)", "rgba(34,197,94,0.4)", "#86efac",
        "Job Change Summary",
        f'<div class="t-body" style="color:#dcfce7;">{summary}</div>',
    )

    email_card = card(
        "rgba(234,179,8,0.12)", "rgba(234,179,8,0.4)", "#fde047",
        "Outreach Email",
        f'<div class="t-sub" style="color:#fde047; font-weight:600; margin-bottom:8px;">Subject: {email_subject}</div>'
        f'<hr class="divider">'
        f'<div class="t-body" style="color:#fef9c3;">{email_body}</div>',
    )

    linkedin_card = card(
        "rgba(99,102,241,0.15)", "rgba(129,140,248,0.4)", "#c7d2fe",
        "LinkedIn Message",
        f'<div class="t-body" style="color:#e0e7ff;">{linkedin_msg}</div>',
    )

    badge_color = "#86efac" if newsletter == "Yes" else "#fca5a5"
    badge_bg    = "rgba(34,197,94,0.25)" if newsletter == "Yes" else "rgba(239,68,68,0.25)"
    newsletter_card = card(
        "rgba(168,85,247,0.15)", "rgba(196,181,254,0.4)", "#e9d5ff",
        "Newsletter Feature",
        f'<span class="t-badge" style="background:{badge_bg};color:{badge_color};">'
        f'{"✓ Feature in Newsletter" if newsletter == "Yes" else "✗ Skip Newsletter"}</span>'
        f'<div class="t-body" style="color:#f3e8ff; margin-top:8px;">{newsletter_reason}</div>',
    )

    html = (
        CARD_CSS
        + '<div class="tracker-wrap">'
        + alumni_card
        + change_card
        + email_card
        + linkedin_card
        + newsletter_card
        + '</div>'
    )
    return html


def error_card(message):
    return (
        CARD_CSS
        + '<div class="tracker-wrap">'
        + card(
            "rgba(239,68,68,0.15)", "rgba(239,68,68,0.4)", "#fca5a5",
            "Error",
            f'<div class="t-body" style="color:#fee2e2;">{message}</div>',
        )
        + '</div>'
    )


# ---------------------------------------------------------------------------
# Tab 1 — Live Demo handler
# ---------------------------------------------------------------------------

def show_demo(scenario_index):
    s = DEMO_SCENARIOS[scenario_index]
    return render_result(
        s["name"], s["university"], s["grad_year"],
        s["old_title"], s["old_company"],
        s["new_title"], s["new_company"],
        s["summary"], s["email_subject"], s["email_body"],
        s["linkedin_msg"], s["newsletter"], s["newsletter_reason"],
    )


# ---------------------------------------------------------------------------
# Tab 2 — Analyze Alumni (OpenAI GPT-4o-mini)
# ---------------------------------------------------------------------------

def analyze_alumni(
    name, university, grad_year,
    old_title, old_company,
    new_title, new_company,
    email, openai_key,
):
    key = openai_key.strip() if openai_key else ENV_OPENAI_KEY
    if not key:
        return error_card(
            "No OpenAI API key provided. Please enter your API key in the field above, "
            "or set the OPENAI_API_KEY environment variable."
        )

    if not name.strip():
        return error_card("Please enter the alumni's name.")
    if not new_title.strip() or not new_company.strip():
        return error_card("Please enter the new job title and new company.")

    try:
        from openai import OpenAI
        client = OpenAI(api_key=key)

        prompt = f"""You are an alumni relations AI assistant. Analyze this job change and produce outreach materials.

Alumni Information:
- Name: {name}
- University: {university}
- Graduation Year: {grad_year}
- Previous Role: {old_title} at {old_company}
- New Role: {new_title} at {new_company}
- Email: {email if email.strip() else 'not provided'}

Produce a JSON object with EXACTLY these keys:
{{
  "summary": "2-sentence summary of the career change and its significance",
  "email_subject": "personalized email subject line",
  "email_body": "full 3-paragraph outreach email: paragraph 1 = congratulations, paragraph 2 = ask for success story/insights, paragraph 3 = invite to mentor students",
  "linkedin_msg": "LinkedIn message under 300 characters",
  "newsletter": "Yes or No",
  "newsletter_reason": "1-2 sentence explanation of why or why not to feature in newsletter"
}}

Be warm, professional, and specific. Reference the university name and the specific career move."""

        response = client.chat.completions.create(
            model="gpt-4o-mini",
            response_format={"type": "json_object"},
            messages=[
                {"role": "system", "content": "You are an expert alumni relations assistant. Always respond with valid JSON."},
                {"role": "user", "content": prompt},
            ],
            temperature=0.7,
            max_tokens=1200,
        )

        data = json.loads(response.choices[0].message.content)

        return render_result(
            name, university, grad_year,
            old_title, old_company,
            new_title, new_company,
            data.get("summary", ""),
            data.get("email_subject", ""),
            data.get("email_body", ""),
            data.get("linkedin_msg", ""),
            data.get("newsletter", "No"),
            data.get("newsletter_reason", ""),
        )

    except ImportError:
        return error_card("The 'openai' package is not installed. Please run: pip install openai>=1.30.0")
    except Exception as exc:
        return error_card(f"OpenAI API error: {str(exc)}")


# ---------------------------------------------------------------------------
# How It Works content
# ---------------------------------------------------------------------------

HOW_IT_WORKS_MD = """
## How the n8n Job Placement Tracker Works

This Gradio app is the **demo & analysis front-end** for a fully automated n8n workflow that monitors alumni career changes and triggers personalized outreach.

---

### n8n Workflow Architecture

```
Daily Schedule Trigger
        │
        ▼
Get Alumni List (Google Sheets)
        │
        ▼
Fetch LinkedIn Profile (Apify Actor)
        │
        ▼
Detect Job Change (Code Node)
        │
        ├─── No Change ───► Log No Change (Google Sheets)
        │
        └─── Job Changed ►  Update Sheet (new role + timestamp)
                                │
                                ▼
                         Generate Outreach Email
                         (GPT-4o-mini via OpenAI)
                                │
                                ▼
                         Send Gmail to Alumni
                                │
                                ▼
                         Slack Notification
                         (#alumni-wins channel)
```

---

### What Triggers an Outreach?

| Change Type | Example | Priority |
|---|---|---|
| **Promotion at same company** | Associate → Partner | 🔴 High |
| **Industry switch** | Consulting → Startup Founder | 🔴 High |
| **Company upgrade** | Startup → Fortune 500 | 🟡 Medium |
| **Title jump (2+ levels)** | SWE → Director | 🔴 High |
| **Entrepreneurship** | Employee → Founder/CEO | 🔴 High |
| **Lateral move** | Same level, new company | 🟢 Low |

---

### Hugging Face Spaces Setup

Add your secret in **Settings → Repository secrets**:

| Secret Name | Value |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key (sk-...) |

---

### Local Development

```bash
git clone https://huggingface.co/spaces/YOUR_USERNAME/job-placement-tracker
cd job-placement-tracker
pip install -r requirements.txt
OPENAI_API_KEY=sk-... python app.py
```

---

### n8n Workflow Setup (5 Key Placeholders)

1. **Google Sheets Node** — Sheet ID: `YOUR_GOOGLE_SHEET_ID`
   Columns: Name, University, GradYear, CurrentTitle, CurrentCompany, LinkedInURL, Email, LastChecked

2. **Apify Actor Node** — Token: `YOUR_APIFY_API_TOKEN`
   Actor: `apify/linkedin-profile-scraper`

3. **Gmail Credential** — OAuth2 credential ID: `YOUR_GMAIL_CREDENTIAL_ID`

4. **Slack Webhook** — URL: `https://hooks.slack.com/services/YOUR_SLACK_WEBHOOK`

5. **LinkedIn Profile URLs** — Stored in Column F of the Google Sheet

---

### Tech Stack

- **n8n** — Workflow automation engine
- **Apify** — LinkedIn profile scraping
- **Google Sheets** — Alumni database
- **OpenAI GPT-4o-mini** — Email & content generation
- **Gmail** — Outreach delivery
- **Slack** — Internal team notifications
- **Gradio 5** — This demo interface
- **Hugging Face Spaces** — Hosting
"""


# ---------------------------------------------------------------------------
# Build Gradio app
# ---------------------------------------------------------------------------

def build_app():
    theme = gr.themes.Soft(primary_hue="blue", secondary_hue="indigo")

    with gr.Blocks(theme=theme, title="Job Placement Tracker") as demo:

        gr.Markdown(
            """
# 🎓 Job Placement Tracker
### AI-powered alumni job change detection and personalized outreach
*Powered by n8n + OpenAI GPT-4o-mini*
"""
        )

        with gr.Tabs():

            # ----------------------------------------------------------------
            # Tab 1: Live Demo
            # ----------------------------------------------------------------
            with gr.TabItem("🎓 Live Demo"):
                gr.Markdown(
                    """
### Pre-computed Alumni Scenarios
No API key needed. Click any scenario to see AI-generated outreach materials.
"""
                )

                scenario_labels = [
                    "1. Sarah Chen — Google PM → Meta Director of Product",
                    "2. James Okafor — Startup Engineer → Tesla Senior SWE",
                    "3. Priya Sharma — Associate → Partner at Kirkland & Ellis",
                    "4. Marcus Williams — McKinsey Consultant → Startup Founder",
                    "5. Emily Rodriguez — Resident → Attending at Mayo Clinic",
                ]

                demo_output = gr.HTML(label="Alumni Outreach Output")

                with gr.Row():
                    with gr.Column():
                        for i, label in enumerate(scenario_labels):
                            btn = gr.Button(label, variant="secondary", size="sm")
                            btn.click(
                                fn=lambda idx=i: show_demo(idx),
                                inputs=[],
                                outputs=[demo_output],
                            )

                gr.Markdown(
                    "> 💡 Each scenario shows: job change summary, personalized outreach email, "
                    "LinkedIn message, and newsletter recommendation."
                )

            # ----------------------------------------------------------------
            # Tab 2: Analyze Alumni
            # ----------------------------------------------------------------
            with gr.TabItem("🔍 Analyze Alumni"):
                gr.Markdown(
                    """
### Analyze a Real Alumni Career Change
Enter alumni details and your OpenAI key to generate live AI outreach materials.
"""
                )

                with gr.Row():
                    with gr.Column(scale=1):
                        inp_name = gr.Textbox(label="Alumni Name", placeholder="e.g. Alex Johnson")
                        inp_university = gr.Textbox(label="University", placeholder="e.g. MIT Sloan")
                        inp_grad_year = gr.Textbox(label="Graduation Year", placeholder="e.g. 2020")
                        inp_email = gr.Textbox(label="Alumni Email (optional)", placeholder="alex@alumni.mit.edu")

                    with gr.Column(scale=1):
                        inp_old_title = gr.Textbox(label="Previous Job Title", placeholder="e.g. Associate Consultant")
                        inp_old_company = gr.Textbox(label="Previous Company", placeholder="e.g. Bain & Company")
                        inp_new_title = gr.Textbox(label="New Job Title", placeholder="e.g. Senior Product Manager")
                        inp_new_company = gr.Textbox(label="New Company", placeholder="e.g. Stripe")

                inp_key = gr.Textbox(
                    label="OpenAI API Key",
                    placeholder="sk-... (or set OPENAI_API_KEY environment variable)",
                    type="password",
                    value=ENV_OPENAI_KEY,
                )

                analyze_btn = gr.Button("🔍 Analyze & Generate Outreach", variant="primary", size="lg")
                analyze_output = gr.HTML(label="Analysis Output")

                analyze_btn.click(
                    fn=analyze_alumni,
                    inputs=[
                        inp_name, inp_university, inp_grad_year,
                        inp_old_title, inp_old_company,
                        inp_new_title, inp_new_company,
                        inp_email, inp_key,
                    ],
                    outputs=[analyze_output],
                )

                gr.Markdown(
                    """
---
**What GPT-4o-mini generates:**
- 📝 2-sentence job change summary
- 📧 Personalized outreach email (subject + 3-paragraph body)
- 💼 LinkedIn message (< 300 characters)
- 📰 Newsletter feature recommendation with reasoning
"""
                )

            # ----------------------------------------------------------------
            # Tab 3: How It Works
            # ----------------------------------------------------------------
            with gr.TabItem("📖 How It Works"):
                gr.Markdown(HOW_IT_WORKS_MD)

    return demo


if __name__ == "__main__":
    app = build_app()
    app.launch()
