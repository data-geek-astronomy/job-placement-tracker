---
title: Job Placement Tracker
emoji: 🎓
colorFrom: blue
colorTo: indigo
sdk: gradio
sdk_version: 5.9.1
app_file: app.py
pinned: false
license: mit
short_description: AI alumni job change detection and outreach
python_version: "3.10"
---

# 🎓 Job Placement Tracker

AI-powered alumni career monitoring system that detects job changes and automatically generates personalized outreach emails, LinkedIn messages, and newsletter recommendations.

Built as the Gradio front-end for an n8n automation workflow that runs daily, scrapes LinkedIn profiles, detects career changes, and triggers multi-channel alumni outreach.

> 🔗 **[n8n Workflow](https://aravind5.app.n8n.cloud/workflow/vGT4ldrLKv4pbe7y)**

---

## n8n Workflow Architecture

```mermaid
flowchart TD
    A[⏰ Daily Schedule Trigger\n9:00 AM UTC] --> B[📊 Get Alumni List\nGoogle Sheets Node]
    B --> C[🔍 Fetch LinkedIn Profile\nApify Actor: linkedin-profile-scraper]
    C --> D[⚙️ Detect Job Change\nCode Node - compare titles & companies]
    D --> E{Job Changed?}

    E -->|NO| F[📝 Log No Change\nUpdate timestamp in Google Sheets]

    E -->|YES| G[📊 Update Sheet\nWrite new role + change date]
    G --> H[🤖 Generate Outreach Email\nOpenAI GPT-4o-mini]
    H --> I[📧 Send Gmail\nTo alumni email address]
    I --> J[💬 Slack Notification\n#alumni-wins channel]
```

---

## What Triggers an Outreach?

| Change Type | Example | Priority |
|---|---|---|
| **Promotion at same company** | Associate → Partner | 🔴 High |
| **Industry switch** | Consulting → Startup Founder | 🔴 High |
| **Company upgrade** | Startup → Fortune 500 | 🟡 Medium |
| **Title jump (2+ levels)** | SWE → Director of Engineering | 🔴 High |
| **Entrepreneurship** | Employee → Founder/CEO | 🔴 High |
| **Academic to industry** | PhD → Industry Researcher | 🟡 Medium |
| **Lateral move** | Same level, different company | 🟢 Low |

---

## App Features

### Tab 1: 🎓 Live Demo
Five pre-computed alumni scenarios requiring no API key:
- **Sarah Chen** (Stanford MBA) — Google PM → Meta Director of Product
- **James Okafor** (MIT CS) — Startup Engineer → Tesla Senior SWE
- **Priya Sharma** (Harvard Law) — Associate → Partner at Kirkland & Ellis
- **Marcus Williams** (Wharton MBA) — McKinsey Consultant → Startup Founder
- **Emily Rodriguez** (Johns Hopkins Medicine) — Resident → Attending at Mayo Clinic

Each scenario renders a full set of styled output cards:
- Alumni profile header
- Job change summary
- Personalized outreach email (subject + 3-paragraph body)
- LinkedIn message (under 300 characters)
- Newsletter feature recommendation

### Tab 2: 🔍 Analyze Alumni
Live analysis using OpenAI GPT-4o-mini. Enter any alumni's details and receive AI-generated outreach materials in seconds.

### Tab 3: 📖 How It Works
Full explanation of the n8n workflow architecture, node configuration, and setup instructions.

---

## Hugging Face Spaces Setup

Add your API key in **Settings → Repository secrets**:

| Secret Name | Description |
|---|---|
| `OPENAI_API_KEY` | Your OpenAI API key (starts with `sk-`) |

The app reads this automatically — no key entry needed on the Analyze tab when deployed.

---

## Local Development

```bash
# Clone the Space
git clone https://huggingface.co/spaces/YOUR_USERNAME/job-placement-tracker
cd job-placement-tracker

# Install dependencies
pip install -r requirements.txt

# Run with your API key
OPENAI_API_KEY=sk-your-key-here python app.py
```

The app will be available at `http://localhost:7860`.

---

## n8n Workflow Setup

### Prerequisites
- n8n instance (self-hosted or n8n.cloud)
- Google Sheets with alumni data
- Apify account for LinkedIn scraping
- Gmail account with OAuth2 set up in n8n
- Slack workspace with incoming webhook

### 5 Key Configuration Placeholders

**1. Google Sheets Node**
```
Sheet ID: YOUR_GOOGLE_SHEET_ID
```
Required columns: `Name`, `University`, `GradYear`, `CurrentTitle`, `CurrentCompany`, `LinkedInURL`, `Email`, `LastChecked`, `LastDetectedChange`

**2. Apify Actor Node**
```
API Token: YOUR_APIFY_API_TOKEN
Actor ID: apify/linkedin-profile-scraper
```
Passes `LinkedInURL` from the sheet into the actor input.

**3. Gmail Credential**
```
Credential ID: YOUR_GMAIL_CREDENTIAL_ID
```
Set up via n8n Credentials → New → Gmail OAuth2. Used to send outreach emails from your alumni relations address.

**4. Slack Webhook**
```
Webhook URL: https://hooks.slack.com/services/YOUR_SLACK_WEBHOOK
Channel: #alumni-wins
```
Sends a notification card whenever a job change is detected and email is sent.

**5. LinkedIn Profile URLs**
```
Column F of your Google Sheet: LinkedInURL
```
Format: `https://www.linkedin.com/in/firstname-lastname-abc123/`

### Code Node: Job Change Detection Logic

```javascript
// Detect Job Change Code Node
const currentTitle = $input.item.json.headline || '';
const currentCompany = $input.item.json.experiences?.[0]?.companyName || '';
const sheetTitle = $('Get Alumni List').item.json.CurrentTitle || '';
const sheetCompany = $('Get Alumni List').item.json.CurrentCompany || '';

const titleChanged = currentTitle.trim().toLowerCase() !== sheetTitle.trim().toLowerCase();
const companyChanged = currentCompany.trim().toLowerCase() !== sheetCompany.trim().toLowerCase();
const jobChanged = titleChanged || companyChanged;

return [{
  json: {
    ...$input.item.json,
    jobChanged,
    newTitle: currentTitle,
    newCompany: currentCompany,
    oldTitle: sheetTitle,
    oldCompany: sheetCompany,
  }
}];
```

---

## Tech Stack

| Component | Technology |
|---|---|
| Workflow Automation | n8n |
| LinkedIn Scraping | Apify (`apify/linkedin-profile-scraper`) |
| Alumni Database | Google Sheets |
| AI Generation | OpenAI GPT-4o-mini |
| Email Delivery | Gmail via n8n OAuth2 |
| Team Notifications | Slack Incoming Webhooks |
| Demo Interface | Gradio 5.9.1 |
| Hosting | Hugging Face Spaces |

---

## Project Structure

```
job-placement-tracker/
├── app.py              # Gradio 5 application
├── requirements.txt    # Python dependencies
└── README.md           # This file (HF Space metadata + docs)
```

---

## License

MIT License — see [LICENSE](LICENSE) for details.
