# Codex Manifest – Chat App Project

## 1. Project Overview

Project type: Real-time chat application.

### Goals

-   Build a modern, responsive chat application.
-   Support real-time messaging between users (1-to-1 and/or group chat).
-   Provide a clean, professional-grade codebase that is easy to maintain and extend.

### High-level Architecture

-   **Backend (API + Realtime)**
    -   FastAPI (Python) for REST endpoints and business logic.
    -   MongoDB as the main database.
    -   Beanie as the ODM (async models & queries).
    -   Motor as the async MongoDB driver where needed (low-level operations).
-   **Frontend**
    -   NextJS
    -   React TypeScript for the UI.
    -   Zustand for client-side state management.
    -   shadcn/ui as the UI component library (with Tailwind CSS).
-   **Infra**
    -   Local development with Docker and docker-compose.
    -   Containers for: MongoDB

---

## 2. Tech Stack Details

### Backend

-   **Language**: Python 3.x
-   **Framework**: FastAPI
-   **Database**: MongoDB
-   **ORM/ODM**: Beanie (async)
-   **Driver**: Motor (for low-level operations where needed)
-   **Auth**: JWT-based
-   **Testing**: pytest

### Frontend

-   **Framework**: Next JS with React Typescript
-   **State Management**: Zustand
-   **UI Library**: shadcn/ui + Tailwind CSS
-   **Build Tool**: Vite

### Infrastructure

-   **Docker**
    -   `docker-compose.yml` for local development.
    -   Volumes for MongoDB data.
    -   Network configuration allowing services to talk to each other via service names.

---

## 3. Coding Rules & Style Guidelines

These rules are **mandatory** for all code generated or modified.

### General Rules

-   **All identifiers and documentation must be in English**:
    -   Function names
    -   Variable names
    -   Class names
    -   Comments
    -   Docstrings
-   Code must be **clean, professional, and maintainable**.
-   Follow **SOLID** and **DRY** principles where applicable.
-   Avoid “magic values” and hard-coded strings; use constants or configuration.
-   Prefer explicit, readable code over clever but obscure tricks.

### Backend (FastAPI + MongoDB + Beanie/Motor)

-   Use **async/await** correctly for all IO-bound operations (DB, network).
-   Organize backend code into clear modules:
    -   `routers/` or `api/` for route definitions.
    -   `models/` or `schemas/` for Pydantic schemas.
    -   `db/` for database initialization & Beanie models.
    -   `services/` for business logic (no heavy logic inside route handlers).
-   Pydantic models must be clearly named (`UserCreate`, `UserRead`, `MessageCreate`, etc.).
-   Always validate input and return types with Pydantic models.
-   Handle errors gracefully with proper HTTP status codes and error responses.

### Frontend (React + Zustand + shadcn)

-   Prefer **functional components** with hooks.
-   Use **TypeScript**
-   State managed with Zustand:
    -   Stores must be split by domain (e.g., `useAuthStore`, `useChatStore`).
    -   Avoid overloading global state; keep local UI state in components when appropriate.
-   UI components:
    -   Reuse shadcn/ui components.
    -   Create `components/` for reusable UI blocks
-   Keep logic and view separated where possible:
    -   Complex logic → custom hooks (`useSomething`)
    -   UI-only components → presentational components.

---

## 4. Documentation & Comments

-   **All comments and documentation must be in English**.
-   Every public function, class, and important module should have a short docstring describing:
    -   What it does
    -   Inputs
    -   Outputs
-   Comments should explain **why**, not just **what**.
-   Keep README and high-level docs up to date when architecture or important behavior changes.

---

## 5. Expectations for Codex (AI Assistant Behaviour)

When working in this repository, you must:

1. **Respect this manifest** as the source of truth for:
    - Architecture
    - Tech stack
    - Coding rules
2. Before generating or refactoring code:
    - Check existing structure and follow established patterns.
3. Generate code that:
    - Compiles / runs logically within this stack.
    - Fits into the current directory structure.
4. Avoid:
    - Introducing new frameworks/libraries without a strong reason.
    - Rewriting large parts of the project without explicit permission.
5. When creating new features:
    - For backend: create routes, services, models, and tests where appropriate.
    - For frontend: create components, hooks, and integrate with Zustand state in a clean way.
6. Prefer small, focused changes over massive, mixed commits.

---

## 6. Quality & Testing

-   Every non-trivial backend feature should have at least one test (unit or integration).
-   Avoid tight coupling between components and services; design for testability.
-   When proposing significant changes, briefly explain:
    -   The reasoning
    -   Potential impact
    -   How to test them

---

## 7. Security & Data Considerations

-   Never log sensitive data (passwords, tokens, private messages).
-   For user accounts, passwords must be hashed (never stored in plain text).
-   For chat messages, ensure that access control is enforced (users cannot fetch conversations they are not part of).
