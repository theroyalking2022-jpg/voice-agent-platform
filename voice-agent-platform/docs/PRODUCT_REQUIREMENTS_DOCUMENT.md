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

### 3.1 Epic: User Authentication & Onboarding
**Focus:** Provide a seamless, secure, and welcoming entry point for new users, guiding them from their first click to understanding the platform's core value.

**User Stories:**

**3.1.1: New User Registration with Google**
*   **User Story:** As "Sam," a non-technical Sales Manager, I want to sign up for the platform using my existing Google account, so that I can get started in seconds without needing to create and remember another password.
*   **Description:** This feature allows a first-time user to create an account using the Google OAuth 2.0 protocol. The process should be fast and require minimal user input. The backend will handle the OAuth flow and create a new user entity in the canonical `public.users` table.
*   **Acceptance Criteria:**
    *   [ ] The Sign-Up/Login page must display a prominent "Sign in with Google" button.
    *   [ ] Clicking the button initiates the backend-driven OAuth 2.0 flow, redirecting the user to Google's authentication page.
    *   [ ] Upon successful Google authentication, the user is redirected back to the platform.
    *   [ ] A new user record is created in the `users` table, containing a unique platform ID, their email, name, and a reference to their Google `sub` ID.
    *   [ ] The system successfully creates a session, and the user is logged in.
    *   [ ] The user is directed to the first step of the onboarding flow.
    *   [ ] If a user with the same Google account already exists, the system treats it as a login instead of failing (see story 3.1.2).
*   **UI/UX Considerations:**
    *   The button should be immediately recognizable and follow Google's branding guidelines.
    *   The transition to and from Google should feel seamless. A loading indicator should be present.
*   **Assumptions & Dependencies:**
    *   Assumes the user has a standard Google account.
    *   Depends on the successful configuration of OAuth credentials in the backend and with Google Cloud Platform.

**3.1.2: Existing User Login**
*   **User Story:** As "Maria," a returning recruiter, I want to log in quickly with my Google account, so that I can get right back to checking on my candidate screening agents.
*   **Description:** An existing user can securely access their account using the same Google OAuth flow.
*   **Acceptance Criteria:**
    *   [ ] The login flow is initiated by the same "Sign in with Google" button.
    *   [ ] Upon successful Google authentication, the backend identifies the existing user in the `users` table via their Google `sub` ID.
    *   [ ] No new user record is created.
    *   [ ] A new session is created, and the user is logged in.
    *   [ ] The user is redirected to their main application dashboard.
*   **UI/UX Considerations:**
    *   The experience is identical to the registration flow, creating a single, simple entry point.
*   **Assumptions & Dependencies:**
    *   The user's account must already exist in the database.

**3.1.3: Secure Session Management**
*   **User Story:** As a user, I want my session to be handled securely, so that I can trust the platform with my data and my session remains private.
*   **Description:** The backend will manage user sessions using provider-issued JWTs, passed via secure, HttpOnly cookies. This story covers the secure handling, validation, and expiration of these sessions.
*   **Acceptance Criteria:**
    *   [ ] After login, the provider's JWT is set in an HttpOnly, Secure cookie with a reasonable expiration time (e.g., 7 days).
    *   [ ] All authenticated API endpoints must validate the JWT from the cookie.
    *   [ ] The backend middleware must verify the token's signature, issuer, and expiration.
    *   [ ] If the token is invalid or expired, the API must return a `401 Unauthorized` error.
    *   [ ] The frontend must intercept `401` errors, clear any stale session information, and redirect the user to the login page.
*   **UI/UX Considerations:**
    *   This is primarily a backend/security feature, but the redirect on session expiry should be clean and not show an ugly error page.
*   **Assumptions & Dependencies:**
    *   The auth provider (Supabase) provides standard JWTs.

**3.1.4: Minimalist Onboarding Flow**
*   **User Story:** As "Sam," a first-time user, I want a brief, guided tour after signing up, so that I can understand the main concepts and create my first agent without feeling overwhelmed.
*   **Description:** A simple, multi-step modal or wizard that appears only on the first login. It will guide the user through the essential setup steps to get to the "Aha!" moment as quickly as possible.
*   **Acceptance Criteria:**
    *   [ ] The onboarding flow triggers automatically after the first successful registration.
    *   [ ] **Step 1: Welcome.** A brief welcome message explaining the goal (e.g., "Let's create your first voice agent!").
    *   [ ] **Step 2: Name Your Agent.** A simple input field to give their first agent a name (e.g., "Lead Qualifier").
    *   [ ] **Step 3: Define Goal.** A textarea where the user can type the agent's primary goal in plain English (e.g., "Your job is to call new leads, ask them if they are interested in our product, and book a demo if they are.").
    *   [ ] **Step 4: Completion.** A confirmation message. Completing the flow creates a basic, pre-configured agent in the backend.
    *   [ ] The user can skip the onboarding flow at any time.
    *   [ ] The onboarding flow does not appear on subsequent logins.
*   **UI/UX Considerations:**
    *   The flow should be clean, focused, and take no more than 60-90 seconds to complete.
    *   Use progress indicators to show the user where they are in the process.
    *   Celebrate the completion with positive reinforcement ("Your agent is ready!").
*   **Assumptions & Dependencies:**
    *   Depends on the basic "Agent" data model existing in the backend to be able to create a draft agent.

---

### 3.2 Epic: Tenant & Agent Management
**Focus:** Establish the core workspace for users and provide the fundamental CRUD (Create, Read, Update, Delete) operations for managing their voice agents.

**User Stories:**

**3.2.1: Automatic Tenant Creation**
*   **User Story:** As "Sam," a new user, I expect the system to automatically create a workspace or organization for me upon signup, so that I have a contained environment for my agents and future team members.
*   **Description:** When a new user registers, the system must create a parent "tenant" or "organization" entity to which the user and all their resources will belong. This is foundational for multi-tenancy and future team features.
*   **Acceptance Criteria:**
    *   [ ] A new `organizations` record is created in the database when a user signs up for the first time.
    *   [ ] The new user is automatically assigned as the "Owner" or "Admin" of this organization.
    *   [ ] All subsequent resources created by the user (e.g., agents, call logs) are associated with this organization ID.
*   **UI/UX Considerations:** This is a backend process and should be invisible to the user. The user might see the organization name (e.g., defaulting to "Sam's Workspace") in a settings panel.
*   **Assumptions & Dependencies:** Depends on the user authentication flow (3.1). Requires an `organizations` table in the database.

**3.2.2: Agent Dashboard / List View**
*   **User Story:** As "Maria," a recruiter, I want to see a clear, organized list of all my agents on the main dashboard, so that I can quickly check their status and key metrics.
*   **Description:** This is the primary view after logging in. It's a dashboard that lists all agents belonging to the user's organization.
*   **Acceptance Criteria:**
    *   [ ] The main page after login displays a list or a grid of agent cards.
    *   [ ] Each item in the list shows the Agent's Name, Status (e.g., Active, Inactive, Draft), assigned Phone Number, and a key summary metric (e.g., "25 calls today").
    *   [ ] The list must be searchable by agent name and filterable by status.
    *   [ ] A prominent "Create New Agent" button must be visible.
    *   [ ] If no agents exist, the view must display a helpful empty state, guiding the user to create their first agent.
*   **UI/UX Considerations:** Use cards for a more visual approach or a clean table for data density. Status should be visually distinct (e.g., using color-coded badges). The view must be responsive.
*   **Assumptions & Dependencies:** Requires an API endpoint to list all agents for a given organization.

**3.2.3: Detailed Agent Creation & Configuration**
*   **User Story:** As a user, I want a comprehensive interface to create a new agent, so that I can define its purpose, personality, voice, and technical parameters in detail.
*   **Description:** This is the full agent creation flow, which is more detailed than the simple onboarding wizard. It could be a multi-step form or a single-page configuration screen.
*   **Acceptance Criteria:**
    *   [ ] The user must provide a unique Agent Name within their organization.
    *   [ ] The user must define the Agent's Goal/Script (this will be a dedicated feature, see Epic 3.3).
    *   [ ] The user must be able to select a Voice and Language from a list of available options.
    *   [ ] The user can assign a phone number from a pool of available numbers (this will be a dedicated feature, see Epic 3.4).
    *   [ ] Saving the configuration creates a new agent record in the database with a "Draft" or "Inactive" status by default.
*   **UI/UX Considerations:** A multi-step wizard is preferable to avoid overwhelming the user. Provide sensible defaults for all options. Allow users to "test" the selected voice in real-time.
*   **Assumptions & Dependencies:** Depends on future epics for Voice Selection and Telephony.

**3.2.4: Edit Agent Configuration**
*   **User Story:** As a user, I want to easily edit the settings of an existing agent, so that I can iterate on my scripts and improve its performance over time.
*   **Description:** Allows for the modification of all configurable agent parameters after creation.
*   **Acceptance Criteria:**
    *   [ ] From the agent dashboard, clicking on an agent or an "edit" icon should navigate to its configuration page.
    *   [ ] The user is presented with the same interface as the detailed creation flow (3.2.3), populated with the agent's current settings.
    *   [ ] All fields are editable.
    *   [ ] Saving the changes updates the agent's record in the database and provides clear feedback to the user (e.g., a "Saved successfully" toast notification).
*   **UI/UX Considerations:** Ensure a clear "Save" button and handle the saving state gracefully to prevent duplicate submissions.
*   **Assumptions & Dependencies:** Requires a unique, immutable identifier for each agent.

**3.2.5: Archive/Delete Agent**
*   **User Story:** As a user, I want to archive an agent that is no longer in use, so that I can keep my dashboard clean without losing historical data.
*   **Description:** Provides a way to remove agents from the active list via soft-deletion.
*   **Acceptance Criteria:**
    *   [ ] An "Archive" option is available for each agent on the dashboard.
    *   [ ] The action requires a confirmation step to prevent accidental archiving (e.g., a modal asking "Are you sure?").
    *   [ ] Archiving an agent changes its status to "Archived" and removes it from the default dashboard view.
    *   [ ] An archived agent can no longer make or receive calls.
    *   [ ] All historical analytics data and call logs for the archived agent are preserved.
    *   [ ] There must be a separate view (e.g., a filter on the dashboard) to see "Archived Agents" and an option to "Unarchive" them.
*   **UI/UX Considerations:** Make the action reversible. The confirmation dialog should clearly state the consequences of archiving.
*   **Assumptions & Dependencies:** The `agents` table in the database must support a status or a soft-delete flag.

**3.2.6: Pre-built Agent Template Library**
*   **User Story:** As a business user, I want to select from pre-configured agent templates (e.g., Inbound Triage, Outbound Lead Gen), so I don't have to build complex conversational flows from scratch.
*   **Description:** Provides an out-of-the-box gallery of industry-specific agents.
*   **Acceptance Criteria:**
    *   [ ] A "Template Gallery" is accessible when creating a new agent.
    *   [ ] Templates are categorized by use case (e.g., Sales, Support, Recruiting) and Industry (Healthcare, Real Estate).
    *   [ ] Each template comes pre-loaded with a base system prompt, knowledge structure, and expected KPIs.
*   **UI/UX Considerations:** Visual cards for templates with clear value propositions and estimated cost-per-minute vs human benchmarks.
*   **Assumptions & Dependencies:** Requires backend support to clone template configurations into user-owned agent records.

---

### 3.3 Epic: Agent Personalization & Scripting
**Focus:** To provide users with intuitive yet powerful tools to define what an agent says, how it sounds, and its overall personality, making the interaction feel natural and on-brand.

**User Stories:**

**3.3.1: Goal-Oriented Scripting**
*   **User Story:** As "Sam," the Sales Manager, I want to give my agent a high-level goal and key facts in plain English, so that the AI can manage the conversational flow dynamically without me needing to write a rigid, line-by-line script.
*   **Description:** This feature moves away from traditional, brittle decision-tree scripts. Users will define the agent's objective, provide essential knowledge, and specify desired outcomes. The underlying Large Language Model (LLM) will use this structured context to generate natural, adaptive conversations.
*   **Acceptance Criteria:**
    *   [ ] The Agent Configuration page features a section for "Goal & Knowledge."
    *   [ ] A primary text area allows the user to define the "Main Objective" (e.g., "Your goal is to qualify new leads for our CRM product and book a 15-minute demo.").
    *   [ ] A structured interface (e.g., key-value pairs or a "knowledge base" text area) allows the user to add "Key Information" (e.g., "Product Name: NexusCRM", "Price: $50/user/month", "Key Feature: Integrates with Gmail and Outlook").
    *   [ ] A section allows the user to define discrete "Outcomes" that the agent should aim for (e.g., "Success: Demo Booked", "Follow-up: Send Email", "Failure: Not Interested").
    *   [ ] The entire configuration is saved and passed as context to the core AI model during calls.
*   **UI/UX Considerations:** The interface should be clean and inviting. Provide clear example text and templates for common use-cases (e.g., Sales Qualification, Appointment Setting, Candidate Screening) to reduce the cognitive load on new users.
*   **Assumptions & Dependencies:** Relies heavily on the capability of the chosen LLM to follow complex instructions and generate coherent, goal-driven dialogue.

**3.3.2: Voice & Language Selection**
*   **User Story:** As "Maria," the recruiter, I want to choose a voice that sounds professional and warm for my candidate outreach agent, so that the first point of contact is a positive experience.
*   **Description:** This provides a library of high-quality Text-to-Speech (TTS) voices. Users can browse, preview, and select the voice that best represents their brand and use case.
*   **Acceptance Criteria:**
    *   [ ] The Agent Configuration page includes a "Voice & Language" setting.
    *   [ ] The UI presents a list of available voices, filterable by language, gender, and accent.
    *   [ ] Each voice must have descriptive tags (e.g., "English (US) - Male, Deep", "English (UK) - Female, Crisp").
    *   [ ] A "Preview" button next to each voice speaks a sample sentence, allowing for immediate auditory feedback.
    *   [ ] The user's selection is saved as part of the agent's configuration.
*   **UI/UX Considerations:** A visual, card-based selection list is preferable to a simple dropdown. The preview function must be fast and responsive.
*   **Assumptions & Dependencies:** Requires integration with a third-party, high-quality TTS provider (e.g., ElevenLabs, Google WaveNet, Amazon Polly).

**3.3.3: Conversational Style Customization**
*   **User Story:** As a user, I want to adjust my agent's personality (e.g., from formal to casual), so that its communication style aligns with my brand and the call's objective.
*   **Description:** Allows the user to influence the agent's tone and manner of speaking by selecting from predefined styles or providing custom instructions. This directly impacts the persona used by the LLM.
*   **Acceptance Criteria:**
    *   [ ] The Agent Configuration page has a "Personality" or "Tone of Voice" setting.
    *   [ ] The user can select from a list of presets (e.g., "Professional & Formal," "Friendly & Casual," "Energetic & Enthusiastic," "Calm & Empathetic").
    *   [ ] The selected style is passed as a high-priority instruction to the LLM during conversation generation.
    *   [ ] (Future Iteration) An advanced text field could allow for custom instructions (e.g., "Be very concise," "Use humor when appropriate").
*   **UI/UX Considerations:** Use simple radio buttons or a dropdown for the presets to keep it straightforward.
*   **Assumptions & Dependencies:** The chosen LLM must be capable of reliably adopting the specified persona and tone.

**3.3.4: Guardrails & Negative Prompts**
*   **User Story:** As a compliance officer, I want to explicitly define what the agent CANNOT say or promise (e.g., "Never guarantee pricing," "Do not offer medical advice"), to mitigate liability.
*   **Description:** A dedicated interface for establishing strict behavioral boundaries that override the LLM's general tendencies.
*   **Acceptance Criteria:**
    *   [ ] The Agent Configuration page features a section for "Strict Boundaries."
    *   [ ] Users can input rules that the agent must absolutely follow.
    *   [ ] These rules are injected as high-priority negative constraints into the LLM system prompt.
*   **UI/UX Considerations:** Make this visually distinct (e.g., using warning colors) to emphasize its importance for compliance.

**3.3.5: Human Escalation Paths**
*   **User Story:** As a customer service manager, I want to define trigger phrases (e.g., "speak to manager," "cancel my account") that immediately transfer the call to a live human queue.
*   **Description:** Allows the AI to gracefully hand off a call when it hits its limits or when the customer requests it.
*   **Acceptance Criteria:**
    *   [ ] Users can define "Transfer Triggers" mapping specific intents or keywords to a human phone number.
    *   [ ] The telephony system successfully executes a warm or cold SIP transfer when the intent is detected by the LLM.

---

### 3.4 Epic: Telephony & Campaign Management
**Focus:** To integrate with a robust third-party telephony provider (CPaaS) and give users the tools to assign phone numbers to agents and manage outbound calling campaigns effectively.

**User Stories:**

**3.4.1: Connect Personal Telephony Account**
*   **User Story:** As "David," the Developer, I want to securely connect my own Twilio account to the platform, so that I have full control over billing and telephony resources.
*   **Description:** This feature allows users to link their existing Twilio account (or a similar CPaaS provider) to the platform by providing their API credentials. This puts the user in control of their telephony costs and numbers.
*   **Acceptance Criteria:**
    *   [ ] A "Settings -> Integrations" page is available in the application.
    *   [ ] The page has a section for "Telephony" with an option to connect a Twilio account.
    *   [ ] The user must input their Twilio "Account SID" and "Auth Token" into secure fields.
    *   [ ] These credentials must be encrypted at rest in the database.
    *   [ ] Upon submission, the backend must make a test API call to Twilio to validate the credentials.
    *   [ ] A clear success or error message is shown to the user based on the validation result.
    *   [ ] Once connected, the UI shows the status as "Connected" and masks the credentials.
*   **UI/UX Considerations:** Emphasize security. Clearly label the input fields and provide links to Twilio's documentation showing where to find the credentials.
*   **Assumptions & Dependencies:** The initial MVP will focus solely on Twilio as the provider. The architecture should, however, abstract the telephony service to allow for other providers in the future.

**3.4.2: Assign Phone Number to Agent**
*   **User Story:** As "Sam," the Sales Manager, I want to assign a dedicated phone number to my new agent from a list of numbers I already own in Twilio, so that the agent can start making and receiving calls.
*   **Description:** Once a Twilio account is connected, this feature allows a user to see their available Twilio phone numbers and assign one to a specific agent.
*   **Acceptance Criteria:**
    *   [ ] In the Agent Configuration page, there is a "Phone Number" setting.
    *   [ ] If a Twilio account is connected, a "Choose Number" button is enabled.
    *   [ ] Clicking the button fetches and displays a list of the user's phone numbers from their Twilio account that are not already assigned to another agent.
    *   [ ] The user can select a number from the list to assign it to the agent.
    *   [ ] The backend saves the phone number SID and E.164 format to the agent's record.
    *   [ ] The backend automatically configures the number's webhook in Twilio to point to our platform's endpoint for handling incoming calls for that agent.
*   **UI/UX Considerations:** The list of numbers should be searchable, especially for users with many numbers. The process of assigning and configuring the webhook should be a single, atomic action from the user's perspective.
*   **Assumptions & Dependencies:** Depends on a connected Twilio account (3.4.1).

**3.4.3: Create & Launch an Outbound Campaign**
*   **User Story:** As "Maria," the recruiter, I want to upload a CSV file of candidates and launch a call campaign, so that my agent can systematically reach out to all of them without me having to dial manually.
*   **Description:** This is the core feature for proactive outreach. Users can define a list of contacts, associate it with an agent, and initiate a campaign.
*   **Acceptance Criteria:**
    *   [ ] A "Campaigns" section is available in the application.
    *   [ ] The user can create a new campaign by giving it a name.
    *   [ ] The user can upload a list of contacts as a CSV file. The UI must provide a clear template for the required columns (e.g., `name`, `phone_number`).
    *   [ ] The system must parse the CSV and display a preview of the contacts to be included.
    *   [ ] The user must select which configured agent will be used for the campaign.
    *   [ ] A "Launch Campaign" button starts the process. The backend will queue the calls and begin dialing them according to predefined limits (e.g., number of concurrent calls).
    *   [ ] The campaign dashboard shows the status of the campaign (e.g., In Progress, Completed) and high-level stats (e.g., 50/100 calls completed).
*   **UI/UX Considerations:** The CSV upload process must have robust error handling for malformed files or missing data. Provide a downloadable CSV template. Clearly display the campaign's progress.
*   **Assumptions & Dependencies:** Requires a robust background job/queueing system (e.g., Celery, Redis Queue) to manage the dialing process without blocking the main application.

**3.4.4: Answering Machine Detection (AMD)**
*   **User Story:** As a campaign manager, I want the system to detect voicemails and either hang up automatically to save money or drop a pre-recorded audio message.
*   **Description:** Reduces wasted LLM tokens and telephony minutes when humans don't answer.
*   **Acceptance Criteria:**
    *   [ ] Outbound campaigns have an "If Voicemail" setting: [Hang Up, Leave Message, Continue].
    *   [ ] If "Leave Message" is selected, the user can upload or record a static audio file.
    *   [ ] The telephony backend utilizes AMD logic to execute the selected branch.

**3.4.5: Timezone & Legal Calling Compliance**
*   **User Story:** As a compliance manager, I want the system to automatically block outbound calls outside of legally permissible hours (e.g., 8 AM - 8 PM local time) based on the destination area code.
*   **Description:** Essential for TCPA compliance in outbound dialing.
*   **Acceptance Criteria:**
    *   [ ] Campaigns have a "Strict Legal Hours" toggle.
    *   [ ] The dialer automatically cross-references the destination phone number's area code with current UTC time.
    *   [ ] Calls attempted outside the allowed window are paused or skipped.

**3.4.6: Do Not Call (DNC) Scrubbing**
*   **User Story:** As a campaign manager, I want to upload a Do Not Call (DNC) list so the dialer automatically skips restricted numbers.
*   **Description:** Another critical compliance feature for outbound operations.
*   **Acceptance Criteria:**
    *   [ ] A global tenant-level "DNC List" interface exists where users can upload CSVs of numbers.
    *   [ ] The campaign dialer silently drops any queued calls matching the DNC list before dialing.

---

### 3.5 Epic: Dashboard & Call Analytics
**Focus:** To provide users with clear, actionable insights into their agents' performance, call outcomes, and overall operational effectiveness. The dashboard should be the central hub for understanding value and identifying areas for improvement.

**User Stories:**

**3.5.1: High-Level Performance Dashboard**
*   **User Story:** As "Sam," the Sales Manager, I want to see a single dashboard with the most important KPIs as soon as I log in, so that I can get a 5-minute overview of my team's performance for the day.
*   **Description:** This is the primary landing page for a logged-in user. It will feature a series of widgets displaying key metrics over a selectable time period (e.g., Today, Last 7 Days, Last 30 Days).
*   **Acceptance Criteria:**
    *   [ ] The dashboard is the default view after login.
    *   [ ] A date range filter is prominently displayed.
    *   [ ] The dashboard must contain at least the following KPI widgets:
        *   **Total Calls:** The total number of outbound/inbound calls made.
        *   **Average Call Duration:** The average length of a call.
        *   **Connection Rate:** Percentage of calls that were answered.
        *   **Outcomes Funnel:** A visualization (e.g., a bar or funnel chart) showing the breakdown of call outcomes (e.g., "Demo Booked," "Not Interested," "Follow-up Required").
    *   [ ] The data on the dashboard updates in near-real-time.
    *   [ ] Each widget should be clickable, leading to a more detailed report page.
*   **UI/UX Considerations:** The design must be clean and easy to scan. Use data visualization best practices to make the charts intuitive. Ensure the page loads quickly.
*   **Assumptions & Dependencies:** A system for logging call metadata and outcomes must be in place.

**3.5.2: Detailed Call Log**
*   **User Story:** As "Maria," the recruiter, I want to view a detailed log of every call made, so that I can investigate specific interactions or track the history of communication with a particular candidate.
*   **Description:** A searchable and filterable table view of all individual call records.
*   **Acceptance Criteria:**
    *   [ ] A "Calls" page displays a paginated table of all calls for the organization.
    *   [ ] Each row in the table must display: Call Timestamp, Agent Name, To/From Number, Call Duration, and Final Outcome.
    *   [ ] The log must be searchable by phone number.
    *   [ ] The log must be filterable by Agent, Date Range, and Outcome.
    *   [ ] Clicking on a row navigates to the "Individual Call Review" page (3.5.3).
*   **UI/UX Considerations:** The table should support sorting by any column. Outcomes should be color-coded for quick identification.
*   **Assumptions & Dependencies:** All call data is being stored reliably in the database.

**3.5.3: Individual Call Review**
*   **User Story:** As a user, I want to drill down into a single call to review its full transcript and listen to the recording, so that I can perform quality control and understand exactly what was said.
*   **Description:** This is the most granular view, providing all available data for a single call.
*   **Acceptance Criteria:**
    *   [ ] The page displays summary information for the call (Timestamp, Agent, Duration, etc.).
    *   [ ] An embedded audio player allows the user to listen to the full call recording.
    *   [ ] A full, time-stamped transcript of the conversation is displayed.
    *   [ ] The transcript should differentiate between the agent and the person who was called.
    *   [ ] (Future Iteration) Clicking on a line in the transcript should seek the audio player to that point in the recording.
*   **UI/UX Considerations:** The audio player should be easy to use with standard controls (play, pause, scrub). The transcript should be highly readable.
*   **Assumptions & Dependencies:** Call recordings are being successfully generated and stored. A speech-to-text service is in place to generate transcripts.

**3.5.4: Live Call Monitoring (Barge-in)**
*   **User Story:** As a QA manager, I want to see a list of active, live calls and click "Listen In" to monitor the AI's performance in real-time.
*   **Description:** Crucial for building trust and ensuring the AI is behaving as expected on day 1.
*   **Acceptance Criteria:**
    *   [ ] The dashboard has an "Active Calls" tab showing calls currently in progress.
    *   [ ] An admin can click a button to join the audio stream silently (listen-only mode) via WebRTC or similar.

**3.5.5: Call Dispositions & Funnel Tracking**
*   **User Story:** As an analyst, I want every call to be automatically tagged with a standardized disposition (e.g., 'Busy', 'No Answer', 'Not Interested', 'Appointment Booked') so I can track funnel conversion rates.
*   **Description:** Turns unstructured conversation data into structured CRM outcomes.
*   **Acceptance Criteria:**
    *   [ ] The LLM is prompted to output a final categorization status at the end of every call.
    *   [ ] These statuses are aggregated in a funnel visualization on the dashboard.
    *   [ ] The disposition is clearly visible in the Detailed Call Log.

---

### 3.6 Epic: Billing & Subscription Management
**Focus:** To provide a self-serve billing portal where users can subscribe to plans, manage their payment methods, and view their usage and invoices.

**User Stories:**

**3.6.1: View Subscription Plans & Upgrade**
*   **User Story:** As "Sam," the Sales Manager, I want to see the available pricing tiers and upgrade my account, so that I can increase my monthly call minute limit and access premium voices.
*   **Description:** A pricing page that displays the available plans (e.g., Starter, Pro, Enterprise) and their respective features and limits.
*   **Acceptance Criteria:**
    *   [ ] A "Billing" or "Subscription" page is accessible from the user's settings.
    *   [ ] The page clearly displays the user's current active plan and billing cycle.
    *   [ ] The page lists alternative plans with their features and prices.
    *   [ ] Clicking "Upgrade" or "Subscribe" initiates a secure checkout flow (e.g., Stripe Checkout).
    *   [ ] Upon successful payment, the user's tenant record is updated with the new plan details and limits.
*   **UI/UX Considerations:** The pricing tiers should be easy to compare. The checkout process should be frictionless and handle errors gracefully.
*   **Assumptions & Dependencies:** Requires integration with a payment gateway like Stripe.

**3.6.2: Manage Payment Methods & Invoices**
*   **User Story:** As a user, I want to update my credit card and download past invoices, so that I can keep my account active and manage my accounting.
*   **Description:** A self-serve portal for financial housekeeping.
*   **Acceptance Criteria:**
    *   [ ] Users can add, remove, or set a default payment method.
    *   [ ] A list of past billing cycles is available with an option to download a PDF invoice for each.
    *   [ ] Users can cancel their subscription, which downgrades them to a free/inactive tier at the end of their current billing cycle.
*   **UI/UX Considerations:** Rely on the payment provider's customer portal (e.g., Stripe Customer Portal) if possible to reduce custom frontend development for sensitive financial data.

---

## 4.0 Technical & Architectural Requirements

### 4.1 Technology Stack
*   **Frontend:** Next.js (App Router), React, TypeScript, Tailwind CSS, Shadcn UI. This provides a fast, modern, and highly composable UI layer that is widely supported by AI coding tools.
*   **Backend:** Python 3.11+, FastAPI. Chosen for its native asynchronous capabilities, high performance, and excellent data validation via Pydantic.
*   **Database:** PostgreSQL. Accessed entirely via the `asyncpg` library for high-concurrency async database operations. 
*   **Authentication Provider:** Supabase Auth (via Google OAuth). *Crucial detail: All Supabase SDK interactions happen strictly on the backend. The frontend receives an abstracted session cookie.*
*   **External Services:** Twilio (Telephony), Stripe (Billing), LLM Providers (OpenAI/Anthropic).

### 4.2 System Architecture Principles
1.  **Backend-Driven Auth & State:** The frontend never talks to the database or auth provider directly. The backend issues a standardized, provider-agnostic HttpOnly session cookie.
2.  **Async-First:** Because voice calling involves heavy I/O operations (waiting for Twilio webhooks, waiting for LLM responses, database reads/writes), the entire Python backend must be strictly asynchronous.
3.  **Tenant Isolation:** Every database query must include the `organization_id` to ensure strict multi-tenant data isolation.

### 4.3 High-Level Database Schema (Core Entities)
To support the enterprise features (DNC, AMD, Templates, Campaigns), the schema extends beyond the basics. Here are the core tables:

**Core Identity & Billing:**
*   **`organizations`**: `id` (UUID), `name`, `stripe_customer_id`, `subscription_tier`, `created_at`.
*   **`users`**: `id` (UUID), `organization_id` (FK), `email`, `full_name`, `auth_provider_sub` (Google ID), `role` (Admin/User).
*   **`integrations`**: `id` (UUID), `organization_id` (FK), `provider` (e.g., 'twilio'), `encrypted_credentials` (JSON), `status`.

**Agent & Knowledge Management:**
*   **`agent_templates`**: `id` (UUID), `name`, `industry`, `base_prompt`, `expected_kpis`, `is_global` (Boolean).
*   **`agents`**: `id` (UUID), `organization_id` (FK), `template_id` (FK, nullable), `name`, `system_prompt`, `negative_prompts` (JSON), `voice_id`, `status`.
*   **`knowledge_documents`**: `id` (UUID), `organization_id` (FK), `agent_id` (FK), `file_url`, `content_text`, `type` (PDF/URL).

**Telephony & Compliance:**
*   **`phone_numbers`**: `id` (UUID), `organization_id` (FK), `agent_id` (FK, nullable), `e164_number`, `twilio_sid`, `status`.
*   **`dnc_numbers`**: `id` (UUID), `organization_id` (FK), `e164_number`, `added_by` (FK), `created_at`.

**Campaigns & Analytics:**
*   **`campaigns`**: `id` (UUID), `organization_id` (FK), `agent_id` (FK), `name`, `timezone_rules` (JSON), `amd_action` (Enum), `status`.
*   **`campaign_contacts`**: `id` (UUID), `campaign_id` (FK), `e164_number`, `name`, `custom_data` (JSON), `call_status` (Pending/Called/Failed).
*   **`call_logs`**: `id` (UUID), `organization_id` (FK), `agent_id` (FK), `campaign_id` (FK, nullable), `contact_number`, `duration_seconds`, `disposition` (Enum), `transcript` (Text), `recording_url`, `created_at`.

---

## 5.0 Out of Scope / Future Considerations
*(This section will be detailed later in the process.)*

