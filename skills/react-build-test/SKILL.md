---
name: react-build-test
description: Apply Azesp react build test practices.
---
# react build test

Trigger: React/TypeScript changes. Read engineering and CI skills; inspect package.json, lockfile, Node pin and adopted workflow. Use approved package manager and frozen lockfile (npm ci for npm). Run actual declared lint, typecheck, test and build scripts; do not invent scripts or silently install dependencies. Verify framework compatibility, licensing and security before changing versions. Use approved test runner and React Testing Library where adopted; test user-visible behavior, loading/error/empty states, accessibility and negative cases. Use Playwright for approved browser integration, isolated synthetic data and deterministic selectors. Document actual commands in testing README; verify nonzero discovery, real coverage and reports, negative fixture failure and recovery. Exclude node_modules, dist, coverage and caches; preserve lockfiles. Record exact head, runtime, commands and evidence.

## Provenance and validation
Governance #225; lessons from TestOps #13. Candidate guidance pending independent review and executable Sandbox validation. Existing approved standards and pins take precedence.
