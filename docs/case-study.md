# Case study: AI Quotation & Estimate Agent

## Business scenario

A property maintenance contractor needs to turn customer requirements into a consistent quotation before dispatching a technician.

## Implementation

The intent model suggests a category from scope text. The chosen rate card is authoritative: installation $180/h, repair $120/h, maintenance $85/h. Material cost is user-provided. An explicit approval changes the quote status; a downloadable PDF contains the actual line items. Taxes and delivery fees are excluded. No emails are sent.

## Evaluation plan

- Run the positive sample locally, verify the expected result: **Draft**.
- Perform the explicit next action: **Approve estimate**. Verify the stored state becomes **Approved**.
- Exercise the negative case and replay an already-completed action. The API must reject unauthorized or duplicate state changes.
- Review false-positive and false-negative intent classifications before considering a real deployment.

## Measurable outcomes to evaluate in a pilot (not measured here)

Compare time per request, manual correction rate, task completion rate and operator review rate against a human baseline. No real customer outcomes, savings, compliance certifications or production reliability are asserted.

## Production checklist

Add authentication, authorization, encrypted persistence, a retention policy, audit infrastructure, monitoring, input and API rate limits, and a reviewed integration with the actual system of record. Replace the tiny sample model with a validated model and domain evaluation dataset. Do not expose the demo server to the public internet as-is.
