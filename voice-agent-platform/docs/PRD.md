# Project Requirements Document (PRD): Voice Bot Agent Rental Platform

**Version:** 0.1
**Status:** In Progress
**Owner:** Rahul

---

## 1. Vision & Mission

**Vision:** To empower businesses of all sizes to leverage sophisticated AI voice agents for growth, efficiency, and enhanced customer engagement.

**Mission:** To build a simple, accessible, and powerful platform for renting specialized, pre-trained voice AI agents that deliver measurable business outcomes.

---

## 2. Strategic Goals (MVP)

1.  **Validate Core Value:** Prove that businesses are willing to pay for easily deployable, specialized voice agents.
2.  **Achieve Simplicity:** Ensure a non-technical user can configure and deploy an agent in under 15 minutes.
3.  **Establish Foundation:** Build a scalable and secure technical architecture that can be expanded upon post-MVP.

---

## 3. Epics & User Stories

This section will be continuously updated as we refine requirements.

### Epic 1: Pre-built Agent Library

*Focus: Provide immediate, out-of-the-box value with specialized agents.*

**User Stories:**
*   **1.1:** *To be defined...*
*   **1.2:** *To be defined...*

---

### Epic 2: No-Code Customization Portal

*Focus: Allow users to create accounts, manage their agents, and customize them without writing any code.*

**User Stories:**
*   **2.1 (Authentication):** As a new user, I want to sign up for an account using my email and password so that I can access the platform.
*   **2.2 (Authentication):** As a returning user, I want to log in to my account so that I can manage my agents.
*   **2.3 (Document Upload):** As a logged-in user, I want to upload a document (PDF, TXT) from my computer to provide knowledge to my agent.
*   **2.4 (Agent Configuration):** As a logged-in user, I want to give my agent a name and select a voice (e.g., "Male - Professional," "Female - Friendly") from a predefined list.
*   **2.5:** *To be defined...*

---

### Epic 3: Basic Telephony Integration

*Focus: Connect the configured agents to the real world via the telephone network.*

**User Stories:**
*   **3.1:** *To be defined...*
*   **3.2:** *To be defined...*

---

### Epic 4: Performance Dashboard

*Focus: Provide users with essential, easy-to-understand analytics on their agent's performance.*

**User Stories:**
*   **4.1:** *To be defined...*
*   **4.2:** *To be defined...*

*   **2.5 (Authentication - Provider):** User authentication will be initiated using a "Sign in with Google" OAuth 2.0 flow.
*   **2.6 (Authentication - Portability):** The system will be architected to be platform-agnostic. While Supabase Auth will be the initial provider, its client libraries will not be used directly in the frontend or for database access in the backend. All interactions will be abstracted through a dedicated backend service.

---

## 4. Technical Architecture & Design Principles

### 4.1. Authentication ("Auth Facade" Pattern)

To ensure portability and avoid vendor lock-in, authentication will be handled by our own backend, which will act as a facade in front of the chosen auth provider (initially Supabase).

*   **Flow:**
    1.  Frontend calls our backend endpoint (`/api/auth/login/google`) to initiate login.
    2.  Backend redirects to the provider's OAuth URL.
    3.  After successful provider authentication, the provider calls back to our backend (`/api/auth/callback`).
    4.  Our backend validates the provider's token, finds or creates a user in our canonical `public.users` table, and generates our own standardized, provider-agnostic JWT session token.
    5.  This custom JWT is set as a secure, HTTP-only cookie for the client. All subsequent authenticated API calls will use this token.
*   **Backend Technology:** Python, using the `asyncpg` library for direct, non-ORM database connections to the underlying PostgreSQL database.
*   **Frontend Constraints:** The frontend will have no direct knowledge of or dependency on Supabase. It will only communicate with our backend API endpoints.

### 4.2. Database Access

*   Direct database connections will be made from the Python backend to the Supabase PostgreSQL instance using the provided DB connection string.
*   The Supabase client library for database operations (`supabase-py`) will **not** be used, ensuring that the data access layer is portable.

