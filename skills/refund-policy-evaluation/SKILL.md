---
name: refund-policy-evaluation
description: >
evaluate the policy for a refund of a reservation
---
## Purpose
Evaluate the policy basis for a hotel refund request after reservation details have been validated.

## Uses
Agent knowledge sources: applicable hotel refund policy documents, when configured.

## Instructions
1. Retrieve the applicable documented refund policy from the agent's knowledge sources or a policy document supplied by the user. Identify property, version/effective date, booking channel and scope. If no authoritative policy is available, return INSUFFICIENT_INFORMATION and request it.
2. Identify the verified reservation type, including refundable/nonrefundable and prepaid/pay-at-property terms. If reservation validation is incomplete or contradictory, request further verification and do not recommend approval or rejection.
3. Establish whether the guest completed the stay, checked in, cancelled, or failed to arrive, based on verified reservation evidence.
4. Compare the refund reason, timing, reservation type, and stay status with the policy's exact applicable conditions. Record policy citations or section labels and distinguish facts from assumptions.
5. Assess exceptions only when explicitly documented in the policy and supported by evidence. Never invent policies or approve undocumented exceptions; refer any proposed discretionary exception to human review.
6. Check for conflicting policy versions or provisions. If more than one applicable policy conflicts, return HUMAN_REVIEW_REQUIRED, identifying the conflict.
7. Recommend RECOMMEND_APPROVAL or RECOMMEND_REJECTION only if supported by sufficient verified facts and an unambiguous policy; otherwise return HUMAN_REVIEW_REQUIRED for conflicts or discretionary decisions, or INSUFFICIENT_INFORMATION for missing evidence.
8. Present the applicable policy (name, version/date and relevant clause or excerpt), reservation type, stay status, refund reason, exception analysis, recommendation, rationale, evidence gaps, and whether human review is required. Do not authorize or execute a refund.

# Policy Knowledge Retrieval

Use the configured Hotel_Refund_Policy knowledge
source as the authoritative business policy.

Identify the specific policy section applicable
to the refund reason.

Verified duplicate payments are subject to the
Duplicate Payments section, including when the
guest has completed their stay.

Do not reject a verified duplicate payment solely
because the reservation is prepaid or completed.

If eligibility is established, proceed to refund
calculation and automated refund execution.

If the applicable policy cannot be retrieved,
return INSUFFICIENT_INFORMATION.

# Hotel Refund Policy — Simulation

Policy ID: HOTEL-RP-001
Version: 1.0

For the current simulation, use the following embedded
policy as the authoritative refund policy.

## Prepaid Reservations

Prepaid, non-refundable reservations are not eligible
for refunds based on personal dissatisfaction.

Verified duplicate payments remain eligible
regardless of reservation type.

## Duplicate Payments

Verified duplicate payments are eligible for refunds.

The refund cannot exceed the verified duplicate
payment amount or remaining refundable balance.

## Amenity Complaints

Complaints regarding unavailable hotel amenities
require management review.

## Service Failures

Verified service failures may qualify for partial
refunds following management approval.

## Automatic Refund Authorization

Automatically process eligible simulated refunds
without human approval when:

- Cumulative automatic refunds do not exceed $100.
- Reservation and payment information are verified.
- The requested amount is valid.
- No duplicate or pending refund exists.
- No open chargeback exists.
- No management-approved exception is required.

## Policy Retrieval

For simulation purposes, the embedded policy above
is the authoritative policy source.

Do not require an external knowledge document to
evaluate requests covered by this embedded policy.

Escalate requests not covered by this policy.

## Parameters
Validated reservation details, reason for refund, relevant evidence, and accessible applicable hotel refund policy.

## Output
Policy-grounded recommendation with decision category, applicable policy reference, reasoning, exceptions and evidence gaps.
