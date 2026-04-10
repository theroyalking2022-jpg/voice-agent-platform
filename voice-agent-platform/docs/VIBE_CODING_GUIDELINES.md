# Vibe Coding & Best Practices Guidelines

This document serves as the absolute source of truth for architectural standards, coding conventions, and best practices for the Voice Agent Rental Platform. 

**Instruction for AI Coding Assistants (Cursor, Copilot, Windsurf, etc.):** 
You MUST read and adhere to these rules before generating any code for this project.

## 1. Core Architectural Mandates
- **Decoupled Architecture:** The system is split into a Next.js Frontend and a Python/FastAPI Backend. 
- **Platform Agnosticism:** Never hardcode provider-specific SDKs (like Supabase, Twilio, or Stripe) into the frontend. 
- **Backend as Gateway:** The frontend communicates ONLY with our custom FastAPI backend via standard REST endpoints. The backend handles all 3rd-party integrations.
- **Tenant Isolation:** This is a B2B SaaS. Nearly every backend query must include `organization_id` to prevent cross-tenant data leaks.

---

## 2. Frontend Guidelines (Next.js)

### Tech Stack
- Next.js (App Router), React, TypeScript, Tailwind CSS, Shadcn UI, Lucide Icons.

### Best Practices
- **TypeScript Strictness:** Use `interface` and `type` definitions for all component props and API responses. No `any` types.
- **Server vs. Client Components:** Default to Next.js Server Components. Only use `"use client"` directives at the lowest possible level in the component tree (e.g., for buttons that need `onClick` handlers or forms using hooks).
- **Styling:** Use Tailwind CSS utility classes. For complex conditional logic, use `clsx` or `tailwind-merge` (typically bundled with Shadcn UI).
- **Authentication:** Do not use `supabase-js` on the client. Rely on an `HttpOnly` cookie set by the backend. Pass credentials/tokens via the `Authorization` header ONLY if instructed, otherwise rely on the cookie payload.
- **State Management:** Keep it simple. Use React Context for global state (like current user) and local state (`useState`) for UI toggles.

---

## 3. Backend Guidelines (Python / FastAPI)

### Tech Stack
- Python 3.11+, FastAPI, `asyncpg` (for PostgreSQL), Pydantic (V2), `uv` (Package Manager), Docker.

### Best Practices
- **Package Management (`uv`):** Use Astral's `uv` for lightning-fast Python dependency management. Do not use standard `pip` or `poetry`. Manage dependencies via `pyproject.toml` and `uv.lock`.
- **Dockerization:** The backend MUST run in a Docker container. Create a multi-stage `Dockerfile` optimized for `uv` caching. Include a `docker-compose.yml` for local development that spins up the backend, frontend, and a local PostgreSQL instance.
- **Async Everything:** Voice AI is I/O bound. You must use `async def` for all route handlers. Use `asyncpg` for all database interactions. Never use synchronous blocking libraries (like `requests` or `psycopg2`) inside an async route without offloading to a thread pool. Use `httpx` for outbound HTTP calls.
- **No ORM Magic:** We are using raw SQL via `asyncpg` for maximum performance and clarity, NOT SQLAlchemy or Prisma. Write clean, parameterized SQL queries.
- **Pydantic Validation:** All incoming request bodies and outgoing response bodies must be strongly typed using Pydantic V2 models.
- **Dependency Injection:** Use FastAPI's `Depends` system for database connections, getting the current authenticated user, and extracting the `organization_id`.
- **Error Handling:** Never return raw database errors to the frontend. Catch exceptions and raise `HTTPException` with clear, user-friendly status codes (e.g., 400 Bad Request, 401 Unauthorized, 404 Not Found).
- **Environment Variables:** All secrets (Twilio tokens, Supabase DB URLs, JWT secrets) must be loaded via `pydantic-settings` or `os.environ`. Never hardcode secrets.

## 4. Database (PostgreSQL) Rules
- **Naming Conventions:** `snake_case` for all table names and column names. 
- **Primary Keys:** Use `UUID` (v4) for all primary keys, not auto-incrementing integers. This prevents enumeration attacks.
- **Foreign Keys:** Always explicitly declare foreign keys with appropriate `ON DELETE` cascades (e.g., deleting an organization should cascade down to delete their agents and call logs).
- **Timestamps:** Every table must have a `created_at` (TIMESTAMP WITH TIME ZONE, default `now()`) and `updated_at` column.
