# Adaptive Hotel Refund Agent

An AI-powered hotel refund decisioning system designed to automate refund evaluation, enforce business policies, minimize human intervention, and improve future decisions through authorized human feedback.

## Project Overview

Hotel refund requests often require manual verification of reservations, payments, guest stay status, and refund policies.

The aim is to automate these decisions through a hybrid architecture combining LLM reasoning, deterministic business rules, agent tools, persistent memory, and minimal human-in-the-loop workflows.

### Key Objectives

- Automate reservation and refund eligibility validation.
- Enforce hotel refund policies and financial authorization limits.
- Prevent unauthorized and duplicate refunds.
- Escalate exceptional scenarios to human reviewers.
- Learn from historical approvals and rejections.
- Reduce unnecessary human intervention.
- Maintain explainable and auditable decisions.

### Agent Skills

| Skill | Responsibility |
|-------|----------------|
| Reservation Validation | Verify reservation, payment, and guest stay information |
| Refund Policy Evaluation | Determine eligibility based on hotel policies |
| Refund Calculation | Calculate permissible refund amounts |
| Automated Refund Execution | Simulate eligible and authorized refunds |

The agent supports a configurable cumulative automatic refund authorization limit, policy-based escalation, and simulated refund processing.

## Refund Workflow

```mermaid
flowchart TD
    A[Refund Request] --> B[Reservation Validation]
    B --> C[Refund Policy Evaluation]
    C --> D[Refund Calculation]
    D --> E{Decision}
    E -->|Approved| F[Simulated Refund Execution]
    E -->|Rejected| G[Reject Request]
    E -->|Exception| H[Human Review]
    H --> I[Decision Feedback]
    F --> J[Decision History]
```

