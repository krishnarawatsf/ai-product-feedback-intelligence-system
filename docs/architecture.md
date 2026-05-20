# Architecture

## Product Vision
An AI product operations platform that turns customer feedback into prioritized roadmap intelligence for PMs, product ops, support, and leadership.

## Core Principles
- Multi-source feedback ingestion
- Traceable AI outputs with source attribution
- Human-in-the-loop decision making
- Deterministic scoring plus AI enrichment
- Enterprise-style auditability and reporting

## System Layers

### 1. Ingestion Layer
Accepts feedback from:
- Support tickets
- App reviews
- Feature requests
- Surveys
- Customer interviews

Responsibilities:
- Normalize source payloads
- Preserve raw text and metadata
- Tag source, customer, timestamp, channel, and product area

### 2. AI Analysis Layer
Runs asynchronous enrichment jobs for each feedback item.

Capabilities:
- Sentiment classification
- Complaint clustering
- Pain-point detection
- Feature extraction
- Urgency classification
- Churn-risk signal detection
- Theme assignment

### 3. Prioritization Layer
Combines AI signals with product logic.

Inputs:
- Reach
- Impact
- Confidence
- Effort
- Segment value
- Strategic fit
- Churn risk
- Repetition across accounts

Outputs:
- RICE score
- Final priority rank
- Recommendation category
- Roadmap placement suggestion

### 4. Insights Layer
Generates product-ops outputs.

Outputs:
- Weekly executive summaries
- Recurring issue reports
- Churn-risk watchlists
- High-value feature demand briefs
- Product area trend analysis

### 5. Presentation Layer
React dashboard for product teams.

Views:
- Overview
- Feedback inbox
- Theme explorer
- Priority queue
- Roadmap analytics
- Segment comparison
- Executive reports

## Suggested Runtime Topology
- React frontend on Vercel
- FastAPI backend on Railway or Render
- PostgreSQL for persistence
- Redis for queueing and job state
- OpenAI or Claude API for AI calls

## Operational Workflow
1. Ingest feedback.
2. Normalize and deduplicate.
3. Enrich with AI metadata.
4. Cluster into themes.
5. Score opportunities.
6. Generate recommendations.
7. Publish reports and dashboard updates.
8. Capture human feedback on AI decisions.

## Trust and Governance
- Store raw and AI-enriched data separately
- Version every AI result
- Record overrides and approvals
- Surface confidence scores in the UI
- Keep a full audit trail for decisioning
