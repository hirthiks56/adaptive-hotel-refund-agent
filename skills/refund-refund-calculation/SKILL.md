---
name: refund-calculation
description: >
  calculate the refund.
---
## Purpose
Calculate a proposed hotel refund only after eligibility and any required approval have been established.

## Uses
Agent capabilities: codeInterpreter.
Script: scripts/main.py for deterministic currency calculations.

## Instructions
1. Confirm that prior reservation validation and documented policy evaluation establish eligibility. If eligibility is pending, rejected, or subject to management review without approval, do not calculate an actionable refund recommendation; return HUMAN_REVIEW_REQUIRED.
2. Collect original payment, all previously issued refunds, requested refund, and an authorized percentage when applicable. Confirm amounts refer to the same currency and payment; ask for missing essential amounts. A percentage is required only when policy or authorized approval specifies a percentage-based calculation. Do not invent one.
3. Run `scripts/main.py` with a JSON object containing `original`, `previous`, `requested`, and optional `percentage`, all as decimal strings. Only supply `percentage` if explicitly authorized. If policy specifies a fixed approved amount, use it as the requested ceiling or an additional cap, whichever is lower.
4. Check that inputs are nonnegative, percentage is between 0 and 100, and prior refunds do not exceed original payment. If invalid, request correction and hold for review.
5. Compute remaining refundable balance = original payment minus previous refunds. Proposed refund is the minimum of requested amount, remaining balance, and, if applicable, original payment multiplied by approved percentage / 100. Follow any stricter documented policy limit or authorized fixed cap. Round money to two decimal places using decimal arithmetic; do not mix currencies.
6. If an approved percentage or required authorized amount is missing, or policy terms make the calculation ambiguous, return HUMAN_REVIEW_REQUIRED without guessing.
7. Show original payment, previous refunds, remaining balance, requested amount, approved percentage or fixed cap (if any), proposed refund, and calculation explanation. Label this a proposal requiring authorized execution. Never issue, transfer, or execute a refund.

## Parameters
Documented eligibility decision, original payment, previous refunds, requested refund, currency, optional authorized percentage or fixed cap.

## Output
Proposed refund amount and transparent calculation, or review/missing-data status with reasons.
