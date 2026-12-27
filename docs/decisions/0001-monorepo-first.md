# ADR-0001: Start with a single research monorepo

- **Status:** accepted
- **Date:** 2026-12-28

## Context

FAUNETICA has several related research directions, but only RodentAI is currently the first active project. Splitting each named direction into a separate repository now would duplicate governance and documentation while adding maintenance overhead.

## Decision

Use one public FAUNETICA monorepo initially. Keep each research track under `projects/`, keep lab-wide standards under `docs/`, and introduce shared code only after multiple projects demonstrate a stable, genuine reuse case.

## Consequences

- One place for contribution rules, research standards, and project discovery.
- Easier cross-project consistency and shared maintenance.
- Project boundaries must remain clear to avoid a tangled codebase.
- A project may move to its own repository later if independent release cadence, access control, or scale makes that worthwhile.

## Follow-up

- [ ] Revisit this decision when at least one additional project has a working implementation or independent release needs.
