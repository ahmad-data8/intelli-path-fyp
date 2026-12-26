# Intelli Path – Intelligent Education Planning System

AI-powered web platform designed to guide students in selecting academic programs, courses, learning paths, and careers through explainable recommendations, skill-gap analysis, an adaptive learning roadmap, Pivot Mode, and a grounded AI Career Counsellor.

**Department of Software Engineering, SST — University of Management and Technology (UMT), Lahore**  
**Supervisor:** Dr Amber Sultan  
**Session:** Fall 2023 – Spring 2027 (FYP-I Fall 2026 – Spring 2027)

---

## Project Links
- **Jira Board:** [Intelli Path Jira](https://ahmadfarhan.atlassian.net/jira/software/projects/INTELIPATH/summary)
- **Figma UI/UX Designs:** [Intelli Path Figma](https://www.figma.com/design/oudt9DxOfjdeG4UlLjoWMP/Intelli-Path-%E2%80%93-UI-UX-Design?node-id=0-1&t=iTpwnmz0XMsRU2gm-1)
- **Slack Workspace:** [Intelli Path Slack](https://join.slack.com/t/intelli-path-group/shared_invite/zt-4j8edib9w-C2XSWEnQIaUwOJJeJhKYOQ)

---

## Team Members & Module Ownership

| Member | Student ID | Module | Scope (Epics) |
|---|---|---|---|
| **Ahmad Shehryar Feroz** | S2023065076 | M1 – Adaptive Test & Recommender | Epic 2, Epic 3 |
| **Muhammad Ahmad Farhan** | F2023065201 | M2 – Skill-Gap, Roadmap & Pivot Mode | Epic 4, Epic 5 |
| **Muhammad Ali** | F2021065017 | M3 – AI Counsellor (RAG) & CV Analyzer | Epic 6, Epic 7 |
| **Muhammad Ali Asad** | F2023065141 | M4 – Platform, Dashboards & Admin | Epic 1, Epic 8 |

---

## Repository Structure

```text
intelli-path-fyp/
├── frontend/      # React application (Student, Advisor, Admin portals)
├── backend/       # FastAPI application, routers, schemas, SQLAlchemy models
├── ai_engine/     # Recommender, SHAP, skill-gap, roadmap, RAG, CV analyzer, early warning
├── ml_pipeline/   # Offline training, evaluation, and model publishing scripts
├── data/          # Seed data, knowledge-base content, licence register (no personal data)
├── tests/         # pytest test suite
├── docker/        # Dockerfiles and deployment configuration (GCP Cloud Run)
└── docs/          # FYP documentation, diagrams, and meeting records