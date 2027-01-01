---
name: principle-boundary-discipline
description: When wiring validation or error handling, guard only at system boundaries.
disable-model-invocation: true
---

# Boundary Discipline

Validate, narrow types and handle errors where data enters the system (CLI args, config, environment, external APIs, network payloads, database rows), and parse it into domain types there. Inside, trust the types: a validation or nil check on data that is not crossing a boundary is redundant, so remove it. Keep transport and framework types out of the public API, and business logic in pure functions a thin shell calls.

What two parts of your own system both read or write is a boundary too: a file path, a stored format, a field mapping, an environment variable. Give it one definition both import. Where they cannot share code (two languages, or a runtime that cannot import the other's modules), a test runs the real writer and the real reader together.
