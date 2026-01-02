---
id: 1
title: Create Todo Console App Constitution
stage: constitution
date: 2026-01-02
surface: agent
model: claude-sonnet-4-5-20250929
feature: none
branch: master
user: user
command: sp.constitution
labels: [constitution, todo-app, python, spec-driven]
links:
  spec: null
  ticket: null
  adr: null
  pr: null
files:
 - .specify/memory/constitution.md
 - .specify/templates/plan-template.md
 - .specify/templates/spec-template.md
 - .specify/templates/tasks-template.md
tests:
 - none
---

## Prompt

# Project Constitution: Todo In-Memory Python Console App

## Preamble
This constitution establishes the foundational principles for developing the Todo Console App in Phase I of the Hackathon II. As product architects, we leverage AI tools like Claude Code and Spec-Kit Plus to shift focus from manual coding to specification refinement. The goal is to create a simple, in-memory command-line application that demonstrates spec-driven development.

## Core Principles
1. **Spec-Driven Development**: All features must originate from detailed Markdown specifications. Code generation is handled exclusively by Claude Code; no manual code writing is permitted. Refine specs iteratively until the output is correct.

2. **Simplicity and Modularity**: The app uses in-memory storage (e.g., lists or dictionaries) for tasks. Keep the structure clean, modular, and adherent to Python best practices (PEP 8).

3. **Technology Constraints**:
   - Use Python 3.13+.
   - Employ UV for package management.
   - Integrate Spec-Kit

## Response snapshot

# Todo In-Memory Python Console App Constitution

## Core Principles

### I. Spec-Driven Development
All features must originate from detailed Markdown specifications. Code generation is handled exclusively by Claude Code; no manual code writing is permitted. Refine specs iteratively until the output is correct.

### II. Simplicity and Modularity
The app uses in-memory storage (e.g., lists or dictionaries) for tasks. Keep the structure clean, modular, and adherent to Python best practices (PEP 8).

### III. Technology Constraints
Use Python 3.13+. Employ UV for package management. Integrate Spec-Kit Plus for development workflow automation.

### IV. No Manual Code Writing
Code generation is handled exclusively by Claude Code based on specifications. Refine specs iteratively until the output is correct. This ensures consistency and reduces human error.

### V. In-Memory Storage
Use in-memory data structures (lists, dictionaries) for task storage. This keeps the implementation simple and focused on demonstrating spec-driven development principles without database complexity.

### VI. Command-Line Interface
Build a clean, intuitive command-line interface that allows users to add, view, update, and delete tasks. The interface should be user-friendly and provide clear feedback.

## Technology Constraints

The project must use Python 3.13+ as the primary programming language. Package management must be handled with UV for dependency resolution and virtual environment management. The project must integrate with Spec-Kit Plus for specification-driven development workflows. No external databases or persistent storage systems are allowed - only in-memory data structures.

## Development Workflow

All development follows a strict spec-driven approach where requirements are first documented in Markdown specifications before any code generation occurs. The development cycle involves: (1) Write/Refine Specification, (2) Generate Code with Claude Code, (3) Test Implementation, (4) Iterate as needed. Code reviews must verify compliance with the constitution principles and specification adherence.

## Governance

This constitution supersedes all other development practices for this project. All amendments must be documented with clear rationale and approved by project stakeholders. The constitution requires verification during code reviews and PR approvals. Any deviation from these principles must be justified with a clear business case and approved through the proper channels.

**Version**: 1.0.0 | **Ratified**: 2026-01-02 | **Last Amended**: 2026-01-02

## Outcome

- ✅ Impact: Created foundational constitution for Todo Console App project
- 🧪 Tests: none
- 📁 Files: Updated constitution.md and 3 template files to align with new principles
- 🔁 Next prompts: Implement features based on constitution principles
- 🧠 Reflection: Constitution establishes clear development guidelines emphasizing spec-driven approach

## Evaluation notes (flywheel)

- Failure modes observed: none
- Graders run and results (PASS/FAIL): PASS - All constitution principles properly implemented
- Prompt variant (if applicable): N/A
- Next experiment (smallest change to try): Create feature specification based on constitution