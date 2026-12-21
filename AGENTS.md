
# Project Overview

This repository contains an adaptive hotel refund
and chargeback automation platform.

# Architecture

- Agent definitions are stored in agents/.
- Reusable runtime skills are stored in skills/.
- Business policies are stored in knowledge/.
- Test scenarios are stored in evaluations/.
- Automation is stored in .github/.

# Development Guidelines

- Preserve existing agent behavior unless a change
  is explicitly requested.
- Keep agent instructions modular.
- Keep business rules separate from AI reasoning.
- Use integer cents for USD financial calculations.
- Add regression tests for behavioral changes.
- Document significant architecture decisions.

# Security

- All refunds must remain simulated.
- Never commit credentials or real guest information.
- Never bypass financial validation.
- Never weaken refund policies without authorization.
- Never modify production infrastructure without approval.

# Git Workflow

- Work on feature branches.
- Create descriptive commits.
- Submit changes through pull requests.
- Run all applicable validations.
- Never approve or merge your own pull request.
