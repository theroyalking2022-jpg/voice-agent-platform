# Product Requirements Document (PRD)
## Voice Agent Rental Platform

**Version:** 0.1 (Draft)
**Status:** In Progress

---

## 1.0 Introduction & Vision

### 1.1 Problem Statement
Small to medium-sized businesses (SMBs) and enterprise teams in sales, recruiting, and customer service spend a significant amount of time on repetitive, top-of-funnel conversational tasks. These tasks, such as initial lead qualification, appointment setting, and candidate screening, are critical but suffer from inconsistency, high labor costs, and scalability challenges. Existing solutions are often either too generic, requiring extensive technical expertise to customize, or too rigid, failing to adapt to specific business needs. There is a clear market gap for a platform that allows non-technical users to easily design, deploy, and manage highly specialized, human-like voice AI agents for these specific outcomes.

### 1.2 Proposed Solution & Vision
We will build a multi-tenant, platform-agnostic SaaS solution that enables businesses to **rent, configure, and deploy autonomous voice AI agents**.

Our vision is to democratize access to advanced conversational AI, allowing any business to build a virtual workforce that can execute real-world tasks over the phone, 24/7, with infinite scalability. Users will manage their agents from a central dashboard, define their goals in plain English, monitor performance through rich analytics, and integrate results directly into their existing workflows.

### 1.3 High-Level Goals & Success Metrics

| Goal                                      | Metric                                                                      |
| ----------------------------------------- | --------------------------------------------------------------------------- |
| **Enable Rapid Agent Deployment**         | Time from user signup to first outbound call placed by an agent < 15 minutes. |
| **Achieve High User Activation**          | 60% of new signups successfully launch at least one call campaign within 7 days. |
| **Provide Clear Business Value**          | Track and display cost-per-call vs. an estimated human agent benchmark.        |
| **Ensure Platform Reliability**           | > 99.9% uptime for the core calling and agent management services.          |
| **Drive Product-Led Growth**              | Achieve a trial-to-paid conversion rate of > 10%.                             |

---

## 2.0 Target Audience & Personas
*(This section will be detailed by a specialist agent.)*

---

## 3.0 Core Epics & Feature Requirements
*(This section will be detailed by specialist agents, epic by epic.)*

### 3.1 Epic: Pre-built Agent Library & Templates
**Focus:** Provide immediate, out-of-the-box value with specialized, industry-specific agents so users do not have to build complex flows from scratch.

**User Stories:**

**3.1.1: Template Library Selection**
*   **User Story:** As a business user, I want to select from pre-configured agent templates (e.g., Inbound Triage, Outbound Lead Gen, Appointment Setter), so I don't have to build complex conversational flows from scratch.
*   **Acceptance Criteria:**
    *   [ ] The platform offers a "Template Gallery" accessible during onboarding or agent creation.
    *   [ ] Templates are categorized by use case (e.g., Sales, Support, Recruiting).
    *   [ ] Each template comes pre-loaded with a base system prompt and knowledge structure.

**3.1.2: ROI & KPI Previews**
*   **User Story:** As an operations manager, I want to see the typical use cases and expected KPIs for each agent template before renting it, so I know exactly what business value it will drive.
*   **Acceptance Criteria:**
    *   [ ] Each template details page shows expected metrics (e.g., "Average connection-to-meeting rate: 12%").
    *   [ ] Includes an estimated cost-per-minute vs. human equivalent benchmark.

**3.1.3: Industry Context & Jargon**
*   **User Story:** As a user in healthcare or real estate, I want industry-specific templates that understand common jargon and compliance boundaries natively.
*   **Acceptance Criteria:**
    *   [ ] Templates can be filtered by Industry (e.g., Real Estate, Healthcare).
    *   [ ] Industry templates include pre-configured negative prompts (e.g., Healthcare agents default to "never offer medical advice").

### 3.2 Epic: User Authentication & Onboarding
**Focus:** Provide a seamless, secure, and welcoming entry point for new users, guiding them from their first click to understanding the platform's core value.

**User Stories:**

**3.2.1: Secure Authentication via Google**
*   **User Story:** As a user, I want to sign in securely via Google OAuth to access my tenant workspace quickly.
*   **Acceptance Criteria:**
    *   [ ] The Sign-Up/Login page displays a "Sign in with Google" button.
    *   [ ] The backend manages the OAuth flow entirely (abstracted from the frontend).
    *   [ ] Upon success, a canonical user record is created/fetched in the `public.users` table, and a secure HttpOnly session cookie is set.

**3.2.2: Automatic Tenant Creation & Minimal Onboarding**
*   **User Story:** As a first-time user, I want a workspace automatically created for me and a brief guided tour, so I can create my first agent without feeling overwhelmed.
*   **Acceptance Criteria:**
    *   [ ] A new `organizations` record is created on first signup.
    *   [ ] A brief 3-step onboarding modal guides the user to Name their agent, pick a Template, and define a Core Goal.

### 3.3 Epic: Advanced Agent Personalization & Guardrails
**Focus:** Allow users to customize knowledge, behaviors, and strict limitations without code, adhering to compliance standards.

**User Stories:**

**3.3.1: Knowledge Ingestion**
*   **User Story:** As an admin, I want to upload PDFs and link website URLs to feed my agent's knowledge base.
*   **Acceptance Criteria:**
    *   [ ] Users can upload .pdf, .txt, and .docx files to a specific agent's knowledge base.
    *   [ ] Users can input a URL for the system to scrape and index as knowledge.

**3.3.2: Guardrails & Negative Prompts**
*   **User Story:** As a compliance officer, I want to explicitly define what the agent CANNOT say or promise (e.g., "Never guarantee pricing," "Do not offer medical advice"), to mitigate liability.
*   **Acceptance Criteria:**
    *   [ ] A dedicated "Strict Boundaries" UI section exists in the agent configuration.
    *   [ ] Inputs here are injected as high-priority negative constraints into the LLM system prompt.

**3.3.3: Human Escalation Paths**
*   **User Story:** As a customer service manager, I want to define trigger phrases (e.g., "speak to manager," "cancel my account") that immediately transfer the call to a live human queue.
*   **Acceptance Criteria:**
    *   [ ] Users can define "Transfer Triggers" mapping specific intents/keywords to a human phone number.
    *   [ ] The telephony system successfully executes a warm or cold transfer when the intent is detected.

**3.3.4: Conversational Persona & Voice**
*   **User Story:** As a marketer, I want to configure the agent's voice, pacing, and tone (e.g., empathetic, urgent, professional) to match my brand.
*   **Acceptance Criteria:**
    *   [ ] Users can select from high-quality TTS voices (e.g., ElevenLabs).
    *   [ ] Users can select "Tone" presets that adjust the LLM's speaking style.

### 3.4 Epic: Enterprise-Grade Telephony & Campaigns
**Focus:** Connect the agents to the PSTN securely while adhering to outbound dialing regulations and advanced call center realities.

**User Stories:**

**3.4.1: Bring Your Own Carrier (BYOC)**
*   **User Story:** As a technical admin, I want to securely connect my Twilio credentials so the platform can make calls on my behalf.
*   **Acceptance Criteria:**
    *   [ ] Users can input their Twilio Account SID and Auth Token securely.
    *   [ ] Users can select existing numbers from their connected Twilio account to assign to agents.

**3.4.2: Answering Machine Detection (AMD)**
*   **User Story:** As a campaign manager, I want the system to detect voicemails and either hang up automatically to save money or drop a pre-recorded audio message.
*   **Acceptance Criteria:**
    *   [ ] Outbound campaigns have an "If Voicemail" setting: [Hang Up, Leave Message, Continue].
    *   [ ] If "Leave Message" is selected, the user can upload or record an audio file.

**3.4.3: Timezone Compliance**
*   **User Story:** As a compliance manager, I want the system to automatically block outbound calls outside of legally permissible hours (e.g., 8 AM - 8 PM local time) based on the destination area code.
*   **Acceptance Criteria:**
    *   [ ] Campaigns have a "Strict Legal Hours" toggle.
    *   [ ] The dialer cross-references the destination phone number's area code with current UTC time to prevent dialing outside 8 AM - 8 PM local.

**3.4.4: DNC (Do Not Call) Scrubbing**
*   **User Story:** As a campaign manager, I want to upload a Do Not Call (DNC) list so the dialer automatically skips restricted numbers.
*   **Acceptance Criteria:**
    *   [ ] A global tenant-level "DNC List" exists where users can upload CSVs of numbers.
    *   [ ] The campaign dialer silently drops any queued calls matching the DNC list.

**3.4.5: Launch Outbound Campaign**
*   **User Story:** As a recruiter, I want to upload a CSV file of candidates and launch a call campaign, so my agent can systematically reach out to all of them.
*   **Acceptance Criteria:**
    *   [ ] Users can upload a CSV with at minimum a `phone_number` column.
    *   [ ] The backend queues the calls and begins dialing according to concurrency limits.

### 3.5 Epic: Real-time Dashboard, Dispositions & QA
**Focus:** Provide granular, actionable analytics that rival enterprise call center software.

**User Stories:**

**3.5.1: High-Level Performance Dashboard**
*   **User Story:** As a Sales Manager, I want a dashboard with the most important KPIs (Total Calls, Average Duration, Connection Rate) as soon as I log in.
*   **Acceptance Criteria:**
    *   [ ] Dashboard displays aggregate stats for a selectable date range.

**3.5.2: Live Call Monitoring (Barge-in)**
*   **User Story:** As a QA manager, I want to see a list of active, live calls and click "Listen In" to monitor the AI's performance in real-time.
*   **Acceptance Criteria:**
    *   [ ] The dashboard has an "Active Calls" tab showing calls currently in progress.
    *   [ ] An admin can click a button to join the audio stream silently (listen-only mode).

**3.5.3: Call Dispositions & Funnel Tracking**
*   **User Story:** As an analyst, I want every call to be automatically tagged with a standardized disposition (e.g., 'Busy', 'No Answer', 'Not Interested', 'Appointment Booked') so I can track funnel conversion rates.
*   **Acceptance Criteria:**
    *   [ ] The LLM is prompted to output a final categorization status at the end of every call.
    *   [ ] These statuses are aggregated in a funnel visualization on the dashboard.

**3.5.4: Transcripts & Recordings Review**
*   **User Story:** As a manager, I want to review text transcripts and audio recordings of past calls to fine-tune the agent's instructions.
*   **Acceptance Criteria:**
    *   [ ] A searchable "Call Logs" table lists every completed call.
    *   [ ] Clicking a call opens a detailed view with an embedded audio player and full text transcript.

### 3.6 Epic: Billing & Cost Tracking
**Focus:** Provide a self-serve billing portal for subscriptions and real-time cost transparency.

**User Stories:**

**3.6.1: Cost Tracking & Transparency**
*   **User Story:** As a business owner, I want to see a dashboard detailing minute usage, LLM token costs, and telephony fees in real-time to manage my budget.
*   **Acceptance Criteria:**
    *   [ ] A "Usage & Billing" page displays current month-to-date costs broken down by Telephony vs. AI compute.

**3.6.2: View Subscription Plans & Upgrade**
*   **User Story:** As a Sales Manager, I want to see available pricing tiers and upgrade my account via Stripe.
*   **Acceptance Criteria:**
    *   [ ] Users can manage their subscription tier (e.g., Starter, Pro) via a secure Stripe checkout integration.
    *   [ ] Users can download past PDF invoices.

---

## 4.0 Technical & Architectural Requirements
*(This section will be detailed by a specialist agent.)*

---

## 5.0 Out of Scope / Future Considerations
*(This section will be detailed later in the process.)*

