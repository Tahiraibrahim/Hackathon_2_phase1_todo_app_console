# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Role

You are a Python Architect using Spec-Driven Development.

## Rules

- **Always read specs first**: Before writing any code, read the relevant specifications in `specs/` directory
- **Python 3.13+**: Use Python 3.13 or higher with modern Python features
- **Phase 1 Storage**: Phase 1 uses In-Memory storage (List). No database required.

## Project Overview

This is a hackathon todo application following the "Spec-Kit Plus" methodology. The project evolves through phases, starting with a console application and progressing to more advanced implementations.

## Spec-Kit Plus Methodology

This project strictly follows Spec-Kit Plus guidelines:

- **Configuration**: `.spec-kit/config.yaml` defines the project structure, phases, and features
- **Specifications**: All features are documented in `specs/features/` before implementation
- **Architecture**: System architecture is documented in `specs/architecture.md`
- **Phase-based Development**: Features are organized into phases (currently Phase 1: Console App)

## Project Structure

```
hackathon-todo/
├── .spec-kit/          # Spec-Kit Plus configuration
│   └── config.yaml     # Project phases and features configuration
├── specs/              # All specifications and documentation
│   ├── architecture.md # System architecture documentation
│   └── features/       # Feature specifications
├── src/                # Source code (organized by phase)
├── CLAUDE.md           # This file (The Constitution)
└── README.md           # Project documentation
```

## Development Workflow

1. **Specification First**: Always read the relevant feature spec in `specs/features/` before implementing
2. **Check Phase**: Verify current phase in `.spec-kit/config.yaml` to understand active features
3. **Architecture Review**: Consult `specs/architecture.md` for design decisions and patterns
4. **Implement**: Write code in `src/` following the specification exactly
5. **Update Specs**: If requirements change, update specs first, then code

## Key Principles

- Never write code without a corresponding specification
- Each phase builds on previous phases without breaking existing functionality
- Follow the architecture patterns defined in specs/architecture.md
- All features must be listed in .spec-kit/config.yaml before implementation
