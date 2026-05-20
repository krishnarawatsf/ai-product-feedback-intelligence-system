# API and Prioritization

## Backend API Structure

### Feedback
- `POST /feedback/import`
- `GET /feedback`
- `GET /feedback/{id}`
- `POST /feedback/{id}/analyze`

### Themes
- `GET /themes`
- `POST /themes/recluster`
- `GET /themes/{id}`

### Prioritization
- `GET /priorities`
- `POST /priorities/recalculate`
- `GET /priorities/{theme_id}`

### Recommendations
- `GET /recommendations`
- `POST /recommendations/{id}/accept`
- `POST /recommendations/{id}/reject`

### Reports
- `GET /reports/weekly`
- `POST /reports/generate`

### Roadmap
- `GET /roadmap`
- `POST /roadmap-items`
- `PATCH /roadmap-items/{id}`

### AI Utilities
- `POST /ai/classify`
- `POST /ai/cluster`
- `POST /ai/score-priority`
- `POST /ai/generate-report`

## Prioritization Engine

### Base Formula
Use RICE as the baseline.

$$
RICE = \frac{Reach \times Impact \times Confidence}{Effort}
$$

### Final Score
Blend product signals into one operational score.

$$
FinalScore = (RICE \times StrategicFit \times ChurnWeight \times RevenueWeight) - EffortPenalty
$$

### Inputs
- Reach: number of users/accounts affected
- Impact: severity of problem or upside of feature
- Confidence: evidence quality and AI certainty
- Effort: estimated engineering and design effort
- Strategic fit: alignment with company goals
- Churn weight: urgency from retention risk
- Revenue weight: value from enterprise or expansion accounts

### Recommendation Rules
- Repeated issues across high-value accounts should rank higher.
- Workflow blockers should outrank cosmetic requests.
- Strategic bets may override raw volume when leadership wants directional investment.
- PMs should be able to adjust scores manually with a recorded reason.

## AI Decision Policy
- AI should extract, summarize, and recommend.
- Final prioritization must remain explainable.
- Every recommendation should include source feedback examples and confidence.
- Human overrides should be stored and visible in audit history.

## Operational Endpoints for SaaS Feel
- Scheduled report generation
- Slack/email notification hooks
- Export to CSV and PDF
- Saved filters and dashboard presets
- Audit log queries
