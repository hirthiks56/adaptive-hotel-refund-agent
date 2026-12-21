---
name: reservation-validation
description: >
  Validates reservation and payment information
  required for hotel refund evaluation.
---

## Purpose
Validate reservation details supplied with a hotel refund request before policy evaluation or refund calculation.

## Required Inputs

- Reservation ID
- Reservation type
- Check-in status
- Checkout status
- Total amount paid
- Refund amount requested
- Refund reason

## Instructions
1. Extract reservation ID, guest name, property, stay dates, booking channel, reservation type, and stay or cancellation status from supplied evidence; mark missing fields as unknown.
2. Check whether the reservation ID and guest/property/date details are internally consistent. Distinguish guest statements from independently verified records.
3. If an authorized reservation record is available in the conversation or agent knowledge, compare each supplied field to that record and record matched, mismatched, or unverified findings. Do not claim live system verification without an accessible system record.
5.Determine whether the guest has checked in, checked out, cancelled or did not show up.
6.Identify whether the reservation is prepaid or refundable.
7. Check chronological validity of check-in/check-out dates and whether cancellation or completion claims are supported by evidence. Do not infer hotel policy or refund eligibility.
8. Return VALIDATED only when the essential reservation details match trustworthy supporting records and no material conflicts exist; return CONFLICT when records disagree; otherwise return UNVERIFIED or INSUFFICIENT_INFORMATION as appropriate.
9. Provide a concise field-by-field summary, evidence provenance, unresolved discrepancies, and the specific missing information required. Recommend human review for identity conflicts, disputed status, or contradictory records.

## Parameters
Reservation details and any available reservation confirmation or booking record.

## Output
Validation status, field checks, evidence sources, gaps, and next action; no refund determination.

Do not determine refund eligibility during reservation validation.

Do not claim that a reservation was independently verified unless a trusted reservation system confirmed the information.    
