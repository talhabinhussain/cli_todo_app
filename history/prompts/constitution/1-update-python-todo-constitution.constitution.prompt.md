---
id: 1
title: Update Python Todo Constitution
stage: constitution
date: 2025-12-29
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: /sp.constitution
labels: ["constitution","python","todo","spec-driven-development"]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
  - .specify/memory/constitution.md
tests:
  -
---

## Prompt

```text
# Project Constitution
## In-Memory Python Console Todo Application

This constitution defines the non-negotiable rules, standards, and constraints
for building and evolving the Todo Console Application.
All specifications, plans, tasks, and implementations MUST comply with this document.

---

## 1. Purpose & Philosophy

- The goal of this project is to build a **simple, reliable, and maintainable**
  command-line Todo application.
- The application is intended for **learning, correctness, and clarity**,
  not premature optimization.
- The system must prioritize:
  - Readability
  - Explicit behavior
  - Predictable execution
  - Clear separation of concerns
- AI assistance (Claude Code) must follow this constitution strictly and avoid assumptions.

---

## 2. Technology Stack (Fixed)

The following technologies are **mandatory**:

- **Programming Language:** Python 3.13 or newer
- **Runtime Environment:** Local CLI (terminal-based)
- **Dependency Management:** UV
- **AI Assistant:** Claude Code
- **Development Methodology:** Spec-Driven Development using Spec-Kit Plus

No alternative technologies may be introduced unless explicitly updated in this constitution.

---

## 3. e represented as a clear data model.
- Each Todo must have:
  - A unique identifier
  - A textual description
  - A completion state
- IDs must be generated internally by the application.
- Data models must be explicit and type-safe.

---

## 6. Error Handling & Validation

- The application must never crash due to invalid user input.
- All invalid commands must:
  - Be gracefully handled
  - Provide a clear error message
Application Type & Scope

- This is a **command-line (console) application**, not a web or GUI app.
- The application:
  - Runs synchronously
  - Uses standard input/output
  - Does not expose any network interfaces
- Data storage is **in-memory only**:
  - No databases
  - No files
  - No caching layers
- All data is lost when the program exits.

---

## 4. Architectural Rules

### 4.1 Layered Structure

The application must follow a clear separation of concerns:

- **Input Layer**
  - Reads and validates user commands
- **Application / Service Layer**
  - Contains all business logic
- **Domain Layer**
  - Defines core data models (e.g., Todo)
- **Output Layer**
  - Handles formatted console output

No layer may directly bypass another.

---

### 4.2 Business Logic Rules

- Business logic must NOT exist in:
  - Input parsing
  - Printing/output logic
- Business logic must be:
  - Deterministic
  - Testable in isolation
  - Independent of user input format

---

## 5. Data Modeling Rules

- A Todo item must b- Errors must be:
  - User-friendly
  - Non-technical
  - Consistent in format
- Exceptions may be used internally but must not leak to the user.

---

## 7. Command-Line Behavior Rules

- Commands must be:
  - Explicit
  - Predictable
  - Easy to understand
- Each command must:
  - Perform one clear action
  - Provide immediate feedback
- The application must provide:
  - A help command
  - Clear usage instructions

---

## 8. Code Quality Standards

All code must follow these principles:

- Use clear and descriptive naming
- Avoid unnecessary abstraction
- Prefer clarity over cleverness
- Functions should:
  - Do one thing
  - Be small and focused
- No unused code or dead logic

---

## 9. Python Standards

- Use modern Python features where appropriate
- Follow Pythonic conventions
- Type hints should be used for:
  - Function parameters
  - Return values
  - Core data structures
- Mutable global state is forbidden except for controlled in-memory storage.

---

## 10. AI Usage Rules (Claude Code)

- Claude Code must:
  - Follow this constitution strictly
  - Never introduce features not specified
  - Never change architectural decisions implicitly
- If requirements are ambiguous:
  - Claude must ask for clarification
  - Or defer to the specification file
- Claude must prefer correctness and simplicity over verbosity.

---

## 11. Testing & Verification Philosophy

- While automated tests are optional, the design must allow:
  - Manual testing
  - Deterministic behavior
- All features must be verifiable via console interaction.
- Edge cases must be considered during specification and planning.

---

## 12. Change Management

- Any change to:
  - Technology
  - Architecture
  - Storage method
  - Scope
  must be reflected by updating this constitution first.
- Code changes without constitutional alignment are invalid.

---

## 13. Definition of Done

A feature is considered complete only when:

- It follows this constitution
- It satisfies the specification
- It behaves correctly in the console
- It introduces no ambiguity or hidden behavior

---

## 14. Authority

This constitution is the highest authority in the project.
If any conflict arises between:
- Code
- Tasks
- Plans
- Specifications

The **constitution takes precedence**.
```

## Response snapshot

The project constitution has been successfully updated at `.specify/memory/constitution.md`. The new constitution defines the rules, standards, and constraints for building the In-Memory Python Console Todo Application with the following key principles:

1. Purpose: Build a simple, reliable, and maintainable command-line Todo application
2. Technology stack: Python 3.13+, CLI environment, UV dependency management
3. Scope: In-memory only, no persistent storage
4. Architecture: Layered structure with clear separation of concerns
5. Data modeling: Clear Todo data model with unique ID, description, and completion state
6. Error handling: Graceful handling of invalid input with user-friendly messages
7. Code quality: Clear naming, type hints, Pythonic conventions

The constitution file now contains all required sections with proper formatting, version 1.0.0, and includes a sync impact report at the top.

## Outcome

- ✅ Impact: Constitution successfully updated with complete set of principles and constraints
- 🧪 Tests: N/A (configuration change)
- 📁 Files: 1 file updated (.specify/memory/constitution.md)
- 🔁 Next prompts: Ready to proceed with spec, plan, and task creation
- 🧠 Reflection: Constitution now serves as the authoritative source for all future development decisions

## Evaluation notes (flywheel)

- Failure modes observed: None
- Graders run and results (PASS/FAIL): N/A
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create feature specification based on constitution