# Large-scale sentiment labeling | Understudy · Understudy

**URL:** https://understudylabs.com/use-cases/large-scale-sentiment-labeling
**Description:** Understudy use case for replacing high-volume frontier sentiment labeling with specialist open-model routes and explicit eval gates.

---

## Large-scale sentiment labeling

Run business-specific labels across warehouse-scale text without routing every row through a frontier model.

### Workflow

The task is high-volume text labeling where the business needs consistent labels across many rows, not a bespoke answer for each row.

### Quality contract

The label set, sparse intent fields, disagreement rows, and frontier control slice define whether a cheaper route is close enough to promote.

### Optimization path

Understudy uses the frontier model where it creates new information: hard cases, adjudication, rubric repair, and control sampling. The specialist handles the repeatable layer.

### Buyer fit

This is a fit when a team has warehouse-scale text, domain-specific labels, and enough volume for a specialist route to repay the optimization work.
