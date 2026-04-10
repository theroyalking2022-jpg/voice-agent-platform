# Voice Bot Agent Rental Platform

This project is a multi-tenant, platform-agnostic solution for renting specialized, pre-trained, and highly configurable voice bot agents.

## Core Principles

- **Platform Agnostic:** The system is designed to avoid vendor lock-in. Initial dependencies (like Supabase for auth and DB) are implemented behind abstraction layers to allow for easier migration in the future.
- **Backend-Driven Logic:** The frontend is a presentation layer. All business logic, authentication, and data access is handled by the backend API.
- **Scalable Architecture:** The project will be built with scalability in mind from day one.

## Directory Structure

- `/backend`: Python backend application (FastAPI/Quart).
- `/frontend`: Web frontend application (Framework TBD).
- `/docs`: Project documentation, including user stories and architectural decisions.
- `/scripts`: Utility and deployment scripts.
