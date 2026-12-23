# ADR 0001: Modular monolith for the backend

Date: 2026-12-23

Status: Accepted

## Context

Enterprise AI Assistant needs a backend foundation that can grow into multiple product features without introducing distributed deployment or unused abstractions during initialization.

## Decision

Use one FastAPI application with feature boundaries in `app/modules/` and a centralized, versioned API router under `/api/v1`. Keep shared configuration in `app/core/` and future shared adapters in `app/infrastructure/`.

Apply hexagonal and Clean Architecture patterns selectively. Complex modules may separate domain, application, infrastructure, and presentation concerns when real behavior requires them. Dependency injection and ports should be introduced with concrete use cases, not as empty interfaces.

## Consequences

The application can run and be tested as one process. Feature boundaries are visible without introducing microservices or external infrastructure. Future work must preserve the boundaries as modules gain behavior and decide when additional layers are justified.
