# Architecture Decisions

This document records the high-level architectural decisions for the platform.

## 1. Authentication Flow (Refined)

The authentication system is designed to be vendor-agnostic. Our primary goal is to ensure that the core application logic is completely decoupled from the specific authentication provider (e.g., Supabase, Auth0, etc.).

### Principles:
- **No Direct Frontend-to-Auth-Provider Communication:** The frontend will **never** use a provider's client-side SDK for authentication logic (e.g., `supabase-js`). All authentication operations are orchestrated by our backend.
- **Backend as Auth Gateway:** The backend manages the OAuth flow, validates tokens, and is the single source of truth for user identity within the application.
- **Provider Token Re-use:** We will re-use the JWT provided by the auth provider for session management to keep the flow simple.
- **Standardized Internal Session:** While we use the provider's *token*, our backend will map it to a *standardized internal session object*. The rest of our application will only ever interact with this clean, consistent object, not the raw token claims.

### Refined Flow:

1.  **Login Request:** The frontend redirects the user to a backend endpoint (e.g., `/auth/google/login`).
2.  **OAuth Redirect:** The backend initiates the OAuth 2.0 flow with the configured provider (e.g., Supabase), which in turn redirects the user to Google's authentication screen.
3.  **Callback and Provider Token:** After the user authenticates with Google, Google redirects back to a callback URL on our backend (e.g., `/auth/google/callback`) with an authorization code.
4.  **Token Exchange:** The backend exchanges this code with the provider for a provider-specific JWT (access token).
5.  **Session Creation:** The backend sends this provider JWT to the frontend, typically stored in a secure, HttpOnly cookie.
6.  **Authenticated API Requests:** For every subsequent request to our API, the frontend includes the provider JWT (e.g., via the cookie, which the browser sends automatically).
7.  **Backend Middleware: Validation & Session Mapping:** This is the most critical step for decoupling. For every incoming API request, a middleware layer will:
    a. Extract the JWT from the request.
    b. Validate the JWT's signature and claims against the provider's public keys. This ensures the token is authentic and not expired.
    c. Extract the provider-specific user identifier (e.g., the `sub` claim).
    d. Use this identifier to fetch the canonical user profile from our `public.users` table.
    e. Construct a **standardized, internal session object** (e.g., a Pydantic model) with a consistent structure, like: `{ "user_id": "...", "email": "...", "roles": ["..."] }`.
    f. Attach this standardized session object to the request context for use by the application's business logic.

This flow ensures that if we ever migrate away from Supabase, we only need to change the token validation and user lookup logic within the auth middleware. The frontend and all downstream backend services remain completely unchanged as they only depend on our internal session model.

## 2. Database Connectivity

### Backend (`Python`)
- **Library:** We will use `asyncpg` for all interactions with the PostgreSQL database.
- **Connection Method:** Connection will be established using the direct database URL provided by Supabase.
- **No Supabase Client:** We will **not** use the `supabase-py` client library for database operations. This ensures that the data access layer is not tied to Supabase's specific tools and can be easily pointed to any other PostgreSQL instance in the future.

### Frontend
- **No Direct DB Access:** The frontend will **never** connect directly to the database. All data will be fetched and modified via the backend's REST/GraphQL API, using the session cookie for authorization.
