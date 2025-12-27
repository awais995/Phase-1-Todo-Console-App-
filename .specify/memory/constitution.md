<!--
Sync Impact Report:
Version change: N/A → 1.0.0
Modified principles: N/A (new constitution)
Added sections: All principles and sections (new constitution)
Removed sections: N/A
Templates requiring updates:
  - .specify/templates/plan-template.md (Constitution Check section needs to reference new principles) - ⚠ pending
  - .specify/templates/spec-template.md (may need alignment with spec-driven development principle) - ⚠ pending
  - .specify/templates/tasks-template.md (may need alignment with principles) - ⚠ pending
Follow-up TODOs: None
-->
# Phase I – In-Memory Python Console Todo Application Constitution

## Core Principles

### Spec-driven development
All application behavior must be fully defined in specifications before any code is generated

### No manual coding
All source code must be generated exclusively by Claude Code

### Simplicity
A console-first design focused on clarity and ease of use

### Deterministic behavior
Identical inputs must always result in identical outputs

### Clean structure
Clear separation of responsibilities across the project

## Key Standards
Every feature must have its own dedicated Markdown specification file. Specifications must clearly define:
- User interactions
- State changes
- Expected outputs
- Edge case handling

Console interaction must be menu-driven and continuously interactive. Todo items must be uniquely identified by an ID. All application data must exist only in memory during runtime.

## Constraints
- Language: Python 3.13+
- Dependency management: UV
- Interface: Command-line / console only

## Governance
Spec-driven development: All application behavior must be fully defined in specifications before any code is generated. No manual coding: All source code must be generated exclusively by Claude Code. Simplicity: A console-first design focused on clarity and ease of use. Deterministic behavior: Identical inputs must always result in identical outputs. Clean structure: Clear separation of responsibilities across the project.

**Version**: 1.0.0 | **Ratified**: 2025-12-26 | **Last Amended**: 2025-12-26