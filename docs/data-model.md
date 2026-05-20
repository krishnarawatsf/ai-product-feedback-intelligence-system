# Data Model

## Core Tables

### organizations
- id
- name
- plan
- created_at

### users
- id
- organization_id
- name
- email
- role
- created_at

### sources
- id
- organization_id
- source_type
- name
- external_id
- config JSONB
- created_at

### customer_accounts
- id
- organization_id
- external_account_id
- name
- tier
- industry
- arr_value
- created_at

### customer_segments
- id
- organization_id
- name
- definition
- created_at

### feedback_items
- id
- organization_id
- source_id
- customer_account_id
- raw_text
- normalized_text
- feedback_type
- language
- created_at
- imported_at

### feedback_metadata
- id
- feedback_item_id
- channel
- product_area
- persona
- severity
- sentiment_label
- urgency_label
- confidence

### themes
- id
- organization_id
- name
- description
- status
- created_at

### theme_memberships
- id
- theme_id
- feedback_item_id
- match_score
- created_at

### ai_analysis_results
- id
- feedback_item_id
- model_version
- sentiment_score
- urgency_score
- churn_risk_score
- complaint_summary
- extracted_features JSONB
- detected_entities JSONB
- confidence
- created_at

### priority_scores
- id
- theme_id
- reach
- impact
- confidence
- effort
- rice_score
- strategic_fit_score
- churn_weight
- revenue_weight
- final_priority_score
- created_at

### roadmap_items
- id
- organization_id
- title
- description
- linked_theme_id
- status
- owner
- target_release
- priority_rank
- ai_generated BOOLEAN
- created_at

### recommendations
- id
- organization_id
- recommendation_type
- title
- summary
- related_theme_id
- related_roadmap_item_id
- confidence
- accepted BOOLEAN
- created_at

### reports
- id
- organization_id
- report_type
- title
- content
- period_start
- period_end
- created_at

### annotations
- id
- user_id
- feedback_item_id
- theme_id
- note
- decision
- created_at

### audit_logs
- id
- organization_id
- actor_user_id
- action_type
- entity_type
- entity_id
- metadata JSONB
- created_at

## Modeling Notes
- Use raw JSONB for source payloads and model outputs that may evolve.
- Keep AI output rows versioned by model and prompt strategy.
- Index feedback text, theme names, and timestamps for dashboard performance.
- Partition large feedback tables by organization or time if needed later.
