# Intelli Path – Intelligent Education Planning System

An AI-powered education and career planning platform that unifies student profiling, explainable program/career recommendations (SHAP), weighted skill-gap diagnostics, prerequisite-aware DAG learning roadmaps, cross-field Pivot Mode analysis, an NLP CV Analyzer, and a RAG-based AI Career Counsellor grounded in verified O*NET, ESCO, and HEC datasets.

## Team Members (BSSE – F2023–S2027, UMT)
- **Ahmad Shehryar Feroz** (`S2023065076`) – Module 1: Adaptive Test & Hybrid Recommender
- **Muhammad Ahmad Farhan** (`F2023065201`) – Module 2: Skill-Gap, DAG Roadmap & Pivot Mode
- **Muhammad Ali** (`F2021065017`) – Module 3: AI Career Counsellor (RAG) & CV Analyzer
- **Muhammad Ali Asad** (`F2023065141`) – Module 4: Platform Core, Dashboards & Admin Governance

**Project Supervisor:** Dr. Amber Sultan (Department of Software Engineering, SST, UMT)

## Repository Structure
- `/frontend` – React + Chart.js responsive web portal (Student, Advisor, and Admin interfaces)
- `/backend` – FastAPI REST API, JWT authentication, RBAC, and PostgreSQL (`pgvector` + `JSONB`) models
- `/ai_engine` – Hybrid Recommender, SHAP Explainer, DAG Roadmap Generator, Pivot Mode, NLP CV Analyzer, and RAG Pipeline
