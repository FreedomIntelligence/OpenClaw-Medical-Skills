---
name: healthvietnam-clinical-mcp
description: Connect OpenClaw to the zero-auth Health Vietnam Remote MCP server for evidence-based medical guides, WHO Asia-Pacific clinical and nutrition calculators (BMI, BMR, TDEE, eGFR, FIB-4, HOMA-IR, MAP), lab unit conversion, and 15-language health knowledge graphs.
metadata:
  category: Medical & Clinical
  tags:
  - mcp
  - clinical-reference
  - nutrition
  - lab-interpretation
  - asia-pacific
  - multilingual
---

# Health Vietnam Clinical & Nutrition MCP

Use the zero-auth, read-only **Health Vietnam Remote MCP server**
(`https://healthvietnam.com/mcp`) to look up reviewed medical guides, clinical
knowledge graphs, WHO WPRO Asia-Pacific clinical/nutrition formulas, and
multilingual health directories across 15 languages (`vi`, `en`, `zh`, `th`,
`id`, `lo`, `km`, `my`, `ja`, `ko`, `fr`, `de`, `es`, `ru`, `ar`).

Source skills & methodology docs: [healthvietnam/healthvietnam.com](https://github.com/healthvietnam/healthvietnam.com).

## Safety & Scope

- **Informational reference only:** Never use these tools as a substitute for
  clinical diagnosis, prescribing, or in-person emergency evaluation.
- **Urgent red-flag escalation:** Immediately advise emergency medical care for
  red-flag presentations (chest pain/pressure, focal neurological deficits/stroke
  signs, acute severe dyspnea, blood pressure `>= 180/120 mmHg`, syncope,
  anaphylaxis, or suicidal ideation).
- **Avoid sending PHI:** This is a remote public endpoint. Do not transmit
  identifying patient records, names, national IDs, or private clinical files.
- **Asia-Pacific clinical thresholds:** Highlight both WHO WPRO Asia-Pacific
  cutoffs (overweight `BMI >= 23.0 kg/m^2`, obesity `BMI >= 25.0 kg/m^2`) and
  global WHO thresholds when computing or explaining cardiometabolic risk, and
  explicitly keep SI (`mmol/L`, `umol/L`) vs conventional (`mg/dL`) units clear.

## Setup

Using [MCPorter](https://github.com/openclaw/mcporter) from Node.js 24+:

```bash
npm install -g mcporter@0.15.0
cd /path/to/your-workspace/skills/healthvietnam-clinical-mcp
mcporter --config references/mcporter.json list healthvietnam --schema
```

No API key or OAuth login is required. The bundled
[`references/mcporter.json`](references/mcporter.json) connects directly to
`https://healthvietnam.com/mcp` over Streamable HTTP.

## Available Read-Only MCP Tools

- `search_medical_guides` — Search reviewed clinical guides, condition overviews, and preventive topics.
- `get_medical_knowledge_graph` — Retrieve structured medical topic relationships and cross-specialty entities.
- `search_medical_hubs` — Look up curated medical hub pages and specialty knowledge hubs.
- `list_health_topics` — Browse covered specialties, sub-specialties, and multilingual categories.
- `recommend_clinical_tools` — Match clinical questions to relevant Asia-Pacific health calculators.
- `calculate_health_metric` — Execute verified deterministic clinical/nutrition calculations (WHO Asia-Pacific BMI, BMR/TDEE, WHtR, CKD-EPI 2021 eGFR, FIB-4, HOMA-IR, TyG, MAP, sleep cycles, pregnancy milestones).
- `get_clinical_methodology` — Inspect formula definitions, equations, and reference cutoffs behind calculators.
- `get_health_quiz_methodology` — Retrieve validated scoring rubrics for wellness/screening quizzes.
- `search_medical_directory` — Search healthcare facilities, specialties, and directory entries across supported languages.
- `search_healthcare_jobs` / `get_career_knowledge_graph` / `calculate_vn_salary_benefits` — Healthcare workforce directory and Vietnam compensation/social-insurance calculation utilities.

## Typical Workflows

### 1. Evidence-Based Condition or Medication Question
1. Call `search_medical_guides` with concise clinical terms in the user's language (`en`, `vi`, `zh`, etc.).
2. Optionally expand context with `get_medical_knowledge_graph`.
3. Ground every summary in retrieved results, highlight warning signs requiring urgent care, and cite canonical `https://healthvietnam.com` URLs.

### 2. Lab Metric & Asia-Pacific Anthropometric Interpretation
1. Call `recommend_clinical_tools` or `get_clinical_methodology` to confirm required units and cutoffs (e.g., `mg/dL` vs `mmol/L`, Asian vs global BMI).
2. Run deterministic calculations with `calculate_health_metric` without sending identifying patient information.
3. Present formula assumptions, Asia-Pacific risk stratification, and questions to discuss with a physician.
