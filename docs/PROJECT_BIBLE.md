# Sherlock AI — Product Bible

**Document Version:** 1.0  
**Last Updated:** June 26, 2025  
**Status:** Draft  
**Audience:** Engineering, Product, Design, and Leadership  

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Product Vision](#2-product-vision)
3. [Problem Statement](#3-problem-statement)
4. [Target Users](#4-target-users)
5. [User Personas](#5-user-personas)
6. [User Stories](#6-user-stories)
7. [Functional Requirements](#7-functional-requirements)
8. [Non-Functional Requirements](#8-non-functional-requirements)
9. [MVP Scope](#9-mvp-scope)
10. [Future Scope](#10-future-scope)
11. [High-Level System Architecture](#11-high-level-system-architecture)
12. [AI Agent Overview](#12-ai-agent-overview)
13. [Security Considerations](#13-security-considerations)
14. [Privacy Considerations](#14-privacy-considerations)
15. [Risks and Limitations](#15-risks-and-limitations)
16. [Success Metrics](#16-success-metrics)
17. [Technology Stack](#17-technology-stack)
18. [Development Roadmap](#18-development-roadmap)

---

## 1. Executive Summary

Sherlock AI is an AI-powered Profile Intelligence Platform that aggregates, verifies, and synthesizes publicly available professional information about individuals. Users submit one or more inputs — a public profile URL, a resume PDF, or a screenshot — and the system returns a structured intelligence report including a professional summary, discovered public profiles, skills, experience, projects, confidence scores, and source attribution for every claim.

The platform is designed for teams that need fast, trustworthy context on professionals without manual research across fragmented sources. Unlike generic people-search tools or unstructured LLM chat, Sherlock AI enforces a **verification-first** policy: information is never fabricated. When data cannot be confirmed from public sources or authorized APIs, the system explicitly states that limitation rather than inventing results.

Sherlock AI will be delivered as a web application, a REST API, and a Chrome extension (Manifest V3) that enables in-context profile intelligence while users browse professional networks and candidate materials.

---

## 2. Product Vision

**Vision Statement**

> Make professional background research instant, transparent, and trustworthy — so every hiring, sales, and networking decision is informed by verified public intelligence, not guesswork.

**Strategic Goals**

| Goal | Description |
|------|-------------|
| **Trust by design** | Every output is traceable to a source with a confidence score. |
| **Speed at scale** | Reduce manual profile research from hours to minutes. |
| **Unified intelligence** | Consolidate fragmented public data into one coherent professional narrative. |
| **Responsible AI** | Use AI to synthesize and reason over data, not to invent it. |
| **Workflow integration** | Meet users where they work — browser, ATS, CRM, or standalone web app. |

**Long-Term Direction**

Sherlock AI evolves from a single-subject research tool into a platform for team-based intelligence workflows: saved reports, collaborative notes, bulk enrichment, API-driven integrations, and audit-ready compliance features for regulated industries.

---

## 3. Problem Statement

### Current State

Professionals and organizations routinely need to understand a person's background before hiring, partnering, selling, or networking. Today this work is:

- **Manual and slow** — Recruiters, sourcers, and sales reps open dozens of tabs across LinkedIn, GitHub, personal sites, and job boards.
- **Fragmented** — No single source holds a complete picture; each platform shows a partial view.
- **Inconsistent** — Different team members produce different summaries of the same person.
- **Unreliable when AI-assisted** — General-purpose LLMs hallucinate credentials, employers, and skills when asked to "research" someone.
- **Hard to audit** — When a claim is wrong, there is no clear provenance to investigate.

### Impact

| Stakeholder | Pain |
|-------------|------|
| Recruiters / sourcers | Low throughput; missed signals buried across sources |
| Hiring managers | Delayed decisions; inconsistent candidate briefs |
| Sales / BD teams | Wasted outreach on poor-fit contacts |
| Researchers / analysts | No structured output; difficult to cite sources |
| Compliance teams | Concern over unverified or scraped private data |

### Opportunity

Sherlock AI addresses this gap by combining automated public-source discovery, structured extraction, AI-assisted synthesis, and explicit confidence scoring — producing auditable intelligence reports that teams can act on with confidence.

---

## 4. Target Users

### Primary Users

| Segment | Use Case |
|---------|----------|
| **Recruiters & talent sourcers** | Pre-screen candidates; build structured candidate briefs before interviews |
| **Hiring managers** | Review consolidated professional background prior to interview loops |
| **Sales & business development** | Research prospects and partners before outreach |
| **Executive recruiters / headhunters** | Deep-dive on senior candidates across public footprints |

### Secondary Users

| Segment | Use Case |
|---------|----------|
| **People analysts & OSINT researchers** | Structured open-source intelligence on public figures |
| **Investors & due diligence teams** | Background context on founders and key hires |
| **Journalists & fact-checkers** | Verify publicly claimed credentials and employment |

### Non-Users (Out of Scope for MVP)

- Individuals seeking to monitor their own private data or remove information from the web
- Law enforcement or surveillance use cases requiring non-public data access
- End consumers performing casual social media lookups without a professional context

---

## 5. User Personas

### Persona 1: Maya — Technical Recruiter

| Attribute | Detail |
|-----------|--------|
| **Role** | Senior technical recruiter at a mid-size SaaS company |
| **Goal** | Qualify 30+ engineering candidates per week with accurate, shareable briefs |
| **Frustration** | Spends 20–30 minutes per candidate copying data from LinkedIn, GitHub, and resumes into spreadsheets |
| **Needs** | Fast synthesis, skills extraction, project history, source links she can paste into her ATS |
| **Success criteria** | Cuts research time to under 5 minutes per candidate with equal or better accuracy |

### Persona 2: James — Account Executive

| Attribute | Detail |
|-----------|--------|
| **Role** | Enterprise AE at a B2B software company |
| **Goal** | Personalize outreach to VP-level prospects |
| **Frustration** | Generic LinkedIn summaries don't reveal relevant career moves or shared connections |
| **Needs** | Career timeline, recent role changes, public speaking or writing, confidence that facts are real |
| **Success criteria** | Writes tailored emails in minutes with verifiable talking points |

### Persona 3: Dr. Patel — Hiring Manager

| Attribute | Detail |
|-----------|--------|
| **Role** | Engineering director hiring for a specialized ML team |
| **Goal** | Evaluate whether a candidate's public work matches resume claims |
| **Frustration** | Resume inflation; no easy way to cross-reference claimed projects with public artifacts |
| **Needs** | Side-by-side view of resume claims vs. discovered public evidence; explicit "unverified" flags |
| **Success criteria** | Enters interviews with a fact-checked brief and clear gaps identified |

### Persona 4: Alex — OSINT Analyst

| Attribute | Detail |
|-----------|--------|
| **Role** | Open-source intelligence analyst at a consulting firm |
| **Goal** | Produce citation-ready reports on public professional figures |
| **Frustration** | Manual source tracking; difficulty exporting structured data |
| **Needs** | Full source attribution, confidence scores, exportable reports, audit trail |
| **Success criteria** | Generates defensible reports without unverified claims |

---

## 6. User Stories

Stories are grouped by epic. Acceptance criteria should be defined per story during sprint planning.

### Epic A: Input & Submission

| ID | Story | Priority |
|----|-------|----------|
| A-1 | As a recruiter, I want to paste a LinkedIn or GitHub profile URL so that Sherlock AI can begin discovering public information about that person. | P0 |
| A-2 | As a hiring manager, I want to upload a resume PDF so that the system can extract claims and cross-reference them against public sources. | P0 |
| A-3 | As a sales rep, I want to upload a screenshot of a profile page so that the system can parse visible information when a direct URL is unavailable. | P1 |
| A-4 | As a user, I want to submit multiple inputs for the same subject so that the system merges them into one unified report. | P1 |

### Epic B: Intelligence Report

| ID | Story | Priority |
|----|-------|----------|
| B-1 | As a recruiter, I want a professional summary so that I can quickly understand a candidate's background. | P0 |
| B-2 | As a user, I want a list of discovered public profiles (LinkedIn, GitHub, Twitter/X, personal site, etc.) so that I can visit original sources. | P0 |
| B-3 | As a hiring manager, I want extracted skills with evidence so that I can assess technical fit. | P0 |
| B-4 | As a user, I want a structured experience timeline so that I can see career progression. | P0 |
| B-5 | As a user, I want discovered projects and public work so that I can evaluate hands-on contributions. | P1 |
| B-6 | As a user, I want confidence scores on each data point so that I know how reliable the information is. | P0 |
| B-7 | As an analyst, I want source attribution on every claim so that I can verify and cite findings. | P0 |
| B-8 | As a user, I want unverified or missing information explicitly labeled so that I am never misled by fabricated data. | P0 |

### Epic C: Chrome Extension

| ID | Story | Priority |
|----|-------|----------|
| C-1 | As a recruiter browsing LinkedIn, I want to trigger a Sherlock AI lookup from the current page so that I don't have to copy URLs manually. | P1 |
| C-2 | As a user, I want to see a summary panel in the extension so that I can review intelligence without leaving the page. | P1 |

### Epic D: Account & History

| ID | Story | Priority |
|----|-------|----------|
| D-1 | As a team user, I want to save and revisit past reports so that I don't repeat research. | P1 |
| D-2 | As a user, I want to export a report (PDF or JSON) so that I can share it with stakeholders. | P2 |

### Epic E: Administration

| ID | Story | Priority |
|----|-------|----------|
| E-1 | As an admin, I want to manage API keys and usage quotas so that I can control cost and access. | P2 |
| E-2 | As a compliance officer, I want an audit log of all lookups so that I can review platform usage. | P2 |

---

## 7. Functional Requirements

Requirements use **SHALL** for mandatory MVP behavior and **SHOULD** for post-MVP or best-effort behavior.

### 7.1 Input Processing

| ID | Requirement |
|----|-------------|
| FR-IN-01 | The system SHALL accept one or more public profile URLs as input. |
| FR-IN-02 | The system SHALL accept resume PDF uploads up to a configurable size limit. |
| FR-IN-03 | The system SHOULD accept screenshot uploads (PNG, JPEG, WebP) of profile pages. |
| FR-IN-04 | The system SHALL validate all inputs and reject malformed or unsupported formats with a clear error message. |
| FR-IN-05 | The system SHALL associate multiple inputs with a single research subject when submitted together. |

### 7.2 Source Discovery & Extraction

| ID | Requirement |
|----|-------------|
| FR-SD-01 | The system SHALL discover publicly accessible professional profiles linked to the subject. |
| FR-SD-02 | The system SHALL extract structured data from authorized APIs and publicly accessible web pages. |
| FR-SD-03 | The system SHALL parse resume PDFs to extract claims (name, employers, titles, skills, education, projects). |
| FR-SD-04 | The system SHALL use OCR/vision capabilities to extract text and structure from screenshot inputs. |
| FR-SD-05 | The system SHALL cross-reference resume claims against discovered public evidence. |

### 7.3 Report Generation

| ID | Requirement |
|----|-------------|
| FR-RP-01 | The system SHALL generate a professional summary synthesized from verified sources. |
| FR-RP-02 | The system SHALL return a list of discovered public profiles with URLs. |
| FR-RP-03 | The system SHALL return a structured skills list with supporting evidence where available. |
| FR-RP-04 | The system SHALL return a chronological experience timeline. |
| FR-RP-05 | The system SHOULD return a projects and public work section. |
| FR-RP-06 | The system MAY include publicly available contact information only when verifiably public. |
| FR-RP-07 | The system SHALL assign a confidence score (e.g., 0.0–1.0 or Low/Medium/High) to each data field. |
| FR-RP-08 | The system SHALL attach source attribution (URL, API name, document reference) to every data point. |
| FR-RP-09 | The system SHALL mark fields as **Unverified** or **Not Found** when evidence is insufficient — never substitute fabricated data. |

### 7.4 User Interface

| ID | Requirement |
|----|-------------|
| FR-UI-01 | The web application SHALL provide an input form for URLs, PDFs, and screenshots. |
| FR-UI-02 | The web application SHALL display the intelligence report in a structured, readable layout. |
| FR-UI-03 | The web application SHALL visually distinguish verified, unverified, and not-found data. |
| FR-UI-04 | The web application SHALL allow users to click through to original sources from attribution links. |
| FR-UI-05 | The web application SHOULD show real-time progress while a report is being generated. |

### 7.5 Chrome Extension

| ID | Requirement |
|----|-------------|
| FR-EX-01 | The extension SHALL detect supported profile pages and offer a lookup action. |
| FR-EX-02 | The extension SHALL send the current page URL to the Sherlock AI backend API. |
| FR-EX-03 | The extension SHALL display a summary panel with key report fields. |
| FR-EX-04 | The extension SHALL comply with Chrome Manifest V3 requirements. |

### 7.6 API

| ID | Requirement |
|----|-------------|
| FR-API-01 | The system SHALL expose a REST API for submitting research jobs and retrieving reports. |
| FR-API-02 | The system SHALL authenticate API requests via API keys or OAuth (post-MVP). |
| FR-API-03 | The system SHALL return structured JSON conforming to a documented schema. |
| FR-API-04 | The system SHOULD support asynchronous job processing with status polling or webhooks. |

### 7.7 Data Management

| ID | Requirement |
|----|-------------|
| FR-DM-01 | The system SHALL persist completed reports for authenticated users. |
| FR-DM-02 | The system SHALL retain source snapshots or metadata sufficient to reconstruct attribution. |
| FR-DM-03 | The system SHOULD support report export in JSON and PDF formats. |

---

## 8. Non-Functional Requirements

### 8.1 Performance

| ID | Requirement | Target |
|----|-------------|--------|
| NFR-PF-01 | Report generation latency (URL-only input, P50) | ≤ 60 seconds |
| NFR-PF-02 | Report generation latency (URL + PDF, P50) | ≤ 120 seconds |
| NFR-PF-03 | API response time for cached reports | ≤ 500 ms |
| NFR-PF-04 | Web application initial page load (LCP) | ≤ 2.5 seconds |
| NFR-PF-05 | Concurrent research jobs per instance | ≥ 50 |

### 8.2 Reliability & Availability

| ID | Requirement | Target |
|----|-------------|--------|
| NFR-RL-01 | Service uptime (MVP) | 99.5% |
| NFR-RL-02 | Data durability for persisted reports | 99.999% |
| NFR-RL-03 | Graceful degradation when a source is unavailable | Required |
| NFR-RL-04 | Automatic retry with backoff for transient failures | Required |

### 8.3 Scalability

| ID | Requirement |
|----|-------------|
| NFR-SC-01 | Architecture SHALL support horizontal scaling of API and worker tiers independently. |
| NFR-SC-02 | Job queue SHALL absorb traffic spikes without data loss. |
| NFR-SC-03 | Database SHALL support partitioning or archiving for report history at scale. |

### 8.4 Security

| ID | Requirement |
|----|-------------|
| NFR-SE-01 | All data in transit SHALL be encrypted via TLS 1.2+. |
| NFR-SE-02 | Secrets SHALL be stored in environment variables or a secrets manager — never in source code. |
| NFR-SE-03 | API endpoints SHALL implement authentication and rate limiting. |
| NFR-SE-04 | Uploaded files SHALL be scanned and stored in isolated, access-controlled storage. |

### 8.5 Maintainability

| ID | Requirement |
|----|-------------|
| NFR-MN-01 | Codebase SHALL follow Clean Architecture with clear separation of concerns. |
| NFR-MN-02 | Code SHALL adhere to SOLID principles. |
| NFR-MN-03 | Modules SHALL be small, reusable, and free of duplicated logic. |
| NFR-MN-04 | All public API contracts SHALL be versioned and documented. |

### 8.6 Observability

| ID | Requirement |
|----|-------------|
| NFR-OB-01 | System SHALL emit structured logs for all research jobs. |
| NFR-OB-02 | System SHALL expose metrics for job duration, success rate, and source availability. |
| NFR-OB-03 | System SHALL support distributed tracing across API, workers, and AI agents. |
| NFR-OB-04 | Alerts SHALL fire on elevated error rates or queue backlog thresholds. |

### 8.7 Compliance & Accessibility

| ID | Requirement |
|----|-------------|
| NFR-CO-01 | Web UI SHOULD meet WCAG 2.1 AA accessibility standards. |
| NFR-CO-02 | Platform SHALL comply with applicable data protection regulations (see Section 14). |
| NFR-CO-03 | Terms of service SHALL prohibit use for harassment, stalking, or discrimination. |

---

## 9. MVP Scope

### In Scope (MVP)

| Area | MVP Deliverable |
|------|-----------------|
| **Inputs** | Public profile URLs; resume PDF upload |
| **Core report** | Professional summary, public profiles, skills, experience, confidence scores, source attribution |
| **Verification policy** | Explicit unverified/not-found labels; zero fabrication tolerance |
| **Web app** | Input form, report view, source linking, job progress indicator |
| **Backend API** | Async job submission, status polling, JSON report retrieval |
| **AI pipeline** | Multi-agent LangGraph workflow for discovery, extraction, synthesis, and verification |
| **Persistence** | PostgreSQL for reports and metadata; Redis for job queue and caching |
| **Authentication** | Basic user accounts with API key support |
| **Chrome extension** | URL capture and basic summary panel on supported profile pages |

### Out of Scope (MVP)

| Area | Rationale |
|------|-----------|
| Screenshot input | Deferred; requires vision pipeline hardening |
| Bulk / batch enrichment | Post-MVP enterprise feature |
| Team workspaces & sharing | Post-MVP collaboration |
| CRM / ATS integrations | Post-MVP; API-first approach prepares for this |
| OAuth SSO & RBAC | Post-MVP; basic auth sufficient for early adopters |
| Mobile applications | Web-responsive design covers mobile browsers |
| Real-time monitoring / alerts on profile changes | Post-MVP |
| Custom AI model fine-tuning | Use GPT-5.5 via API for MVP |

### MVP Definition of Done

- A user can submit a LinkedIn URL and receive a structured report within 60 seconds (P50).
- Every field in the report has a confidence score and source attribution, or is marked Unverified/Not Found.
- No field contains fabricated data (validated by QA test suite and manual audit sample).
- Chrome extension successfully triggers a lookup from a supported profile page.
- API documentation published; one end-to-end integration test passes.

---

## 10. Future Scope

### Phase 2 — Enhanced Inputs & Outputs

- Screenshot and image-based input support
- Public contact information discovery (strictly public-only, with consent-aware policies)
- Report export (PDF, JSON, CSV)
- Report comparison (resume claims vs. public evidence side-by-side view)
- Saved searches and report history with full-text search

### Phase 3 — Team & Enterprise

- Team workspaces with shared report libraries
- Role-based access control (RBAC) and SSO (SAML/OIDC)
- Bulk enrichment API (upload CSV of URLs; receive batch reports)
- Usage analytics dashboard and quota management
- Audit logs and compliance reporting

### Phase 4 — Integrations & Intelligence

- ATS integrations (Greenhouse, Lever, Ashby)
- CRM integrations (Salesforce, HubSpot)
- Slack / Microsoft Teams notifications for completed reports
- Profile change detection and alerting
- Custom scoring models (e.g., "fit score" against a job description)
- Multi-language support for reports and source discovery

### Phase 5 — Platform

- Public API marketplace with tiered pricing
- Webhook-driven event system
- Plugin architecture for custom source connectors
- On-premise / VPC deployment option for enterprise customers

---

## 11. High-Level System Architecture

Sherlock AI follows a **Clean Architecture** with distinct layers: presentation, application, domain, and infrastructure. Components communicate asynchronously where long-running AI and scraping tasks are involved.

### 11.1 Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────────────┐
│                           CLIENT LAYER                                  │
│  ┌──────────────────┐  ┌──────────────────┐  ┌──────────────────────┐ │
│  │   Web App        │  │ Chrome Extension │  │  External API Clients  │ │
│  │  (Next.js 15)    │  │  (Manifest V3)   │  │  (REST / future SDK)   │ │
│  └────────┬─────────┘  └────────┬─────────┘  └──────────┬───────────┘ │
└───────────┼──────────────────────┼───────────────────────┼──────────────┘
            │                      │                       │
            ▼                      ▼                       ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                           API GATEWAY LAYER                             │
│  ┌────────────────────────────────────────────────────────────────────┐ │
│  │  FastAPI Application                                               │ │
│  │  - Authentication & rate limiting                                │ │
│  │  - Input validation                                                │ │
│  │  - Job submission & status endpoints                               │ │
│  │  - Report retrieval endpoints                                      │ │
│  └──────────────────────────────┬─────────────────────────────────────┘ │
└─────────────────────────────────┼───────────────────────────────────────┘
                                  │
                                  ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                        APPLICATION / DOMAIN LAYER                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐  ┌─────────────┐ │
│  │ Research     │  │ Report       │  │ Verification │  │ User &      │ │
│  │ Orchestrator │  │ Aggregator   │  │ Engine       │  │ Account     │ │
│  │ Service      │  │ Service      │  │ Service      │  │ Service     │ │
│  └──────┬───────┘  └──────┬───────┘  └──────┬───────┘  └─────────────┘ │
└─────────┼──────────────────┼──────────────────┼───────────────────────────┘
          │                  │                  │
          ▼                  ▼                  ▼
┌─────────────────────────────────────────────────────────────────────────┐
│                         AI AGENT LAYER (LangGraph)                      │
│  ┌────────────┐ ┌────────────┐ ┌────────────┐ ┌────────────┐           │
│  │ Discovery  │ │ Extraction │ │ Synthesis  │ │ Verification│          │
│  │ Agent      │ │ Agent      │ │ Agent      │ │ Agent      │          │
│  └────────────┘ └────────────┘ └────────────┘ └────────────┘           │
└──────────────────────────────┬──────────────────────────────────────────┘
                               │
          ┌────────────────────┼────────────────────┐
          ▼                    ▼                    ▼
┌──────────────────┐ ┌─────────────────┐ ┌──────────────────────────────┐
│  Job Queue       │ │  PostgreSQL     │ │  External Services           │
│  (Redis)         │ │  (SQLAlchemy)   │ │  - LLM API (GPT-5.5)        │
│  - Task dispatch │ │  - Reports      │ │  - Public web sources        │
│  - Result cache  │ │  - Users        │ │  - Authorized APIs           │
│  - Rate tokens   │ │  - Job metadata │ │  - Object storage (PDFs)     │
└──────────────────┘ └─────────────────┘ └──────────────────────────────┘
```

### 11.2 Core Components

| Component | Responsibility |
|-----------|---------------|
| **Web App** | User-facing interface for input submission, report viewing, and account management |
| **Chrome Extension** | In-browser profile detection, lookup trigger, and inline summary display |
| **API Gateway (FastAPI)** | HTTP entry point; validates requests, enqueues jobs, serves reports |
| **Research Orchestrator** | Manages the lifecycle of a research job from input to final report |
| **AI Agent Pipeline (LangGraph)** | Coordinates specialized agents for discovery, extraction, synthesis, and verification |
| **Verification Engine** | Enforces the no-fabrication policy; assigns confidence scores and attribution |
| **Job Queue (Redis)** | Decouples API from long-running research tasks; enables retries and scaling |
| **Report Store (PostgreSQL)** | Persists structured reports, job metadata, and source references |
| **Object Storage** | Stores uploaded PDFs and screenshots with access controls |

### 11.3 Data Flow (Single Research Job)

1. User submits input(s) via web app, extension, or API.
2. API validates input, creates a research job record, and enqueues work.
3. Research Orchestrator dispatches the job to the LangGraph agent pipeline.
4. **Discovery Agent** identifies publicly linked profiles and sources.
5. **Extraction Agent** pulls structured data from sources and parses uploaded documents.
6. **Synthesis Agent** generates the professional summary and unified timeline.
7. **Verification Agent** cross-references claims, assigns confidence scores, and flags unverified fields.
8. Report Aggregator assembles the final structured report.
9. Report is persisted and cached; client is notified (poll or push).
10. User views the report with full source attribution.

### 11.4 Deployment Topology (MVP)

| Service | Deployment |
|---------|------------|
| Web App | Static/SSR deployment (e.g., Vercel or container) |
| API + Workers | Containerized services (e.g., AWS ECS, GCP Cloud Run, or Kubernetes) |
| PostgreSQL | Managed database instance |
| Redis | Managed cache/queue instance |
| Object Storage | S3-compatible storage |
| Chrome Extension | Chrome Web Store distribution |

---

## 12. AI Agent Overview

Sherlock AI uses a **multi-agent architecture** orchestrated by LangGraph. Each agent has a narrow responsibility; the orchestrator manages state, handoffs, and termination conditions. PydanticAI is used for structured output validation at agent boundaries.

### 12.1 Design Principles

| Principle | Description |
|-----------|-------------|
| **Specialization** | Each agent performs one task well rather than one monolithic prompt |
| **Structured I/O** | All agent outputs conform to Pydantic models for type safety and validation |
| **Verification gate** | No data reaches the final report without passing through the Verification Agent |
| **Source grounding** | Agents must cite source references; unsourced claims are rejected or flagged |
| **Graceful failure** | Agent failures degrade to partial reports, not hallucinated completions |

### 12.2 Agent Definitions

#### Discovery Agent

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Identify publicly accessible profiles and sources related to the subject |
| **Inputs** | Seed URL, parsed resume data, subject name/identifiers |
| **Outputs** | List of candidate profile URLs with platform type and discovery method |
| **Constraints** | Only public sources; respects robots.txt and platform terms where applicable |

#### Extraction Agent

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Extract structured professional data from discovered sources and uploaded documents |
| **Inputs** | Source URLs, raw HTML/text, parsed PDF content |
| **Outputs** | Structured records: employment, skills, education, projects, bio text |
| **Constraints** | Extract only what is present in the source; no inference beyond explicit content |

#### Synthesis Agent

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Generate a coherent professional summary and unified timeline from extracted data |
| **Inputs** | Verified structured records from Extraction Agent |
| **Outputs** | Professional summary (narrative), merged timeline, deduplicated skills list |
| **Constraints** | Must reference underlying extracted records; cannot introduce new facts |

#### Verification Agent

| Attribute | Detail |
|-----------|--------|
| **Purpose** | Cross-reference claims, assign confidence scores, enforce the no-fabrication policy |
| **Inputs** | Synthesized report draft, raw extracted records, resume claims (if provided) |
| **Outputs** | Final report with per-field confidence scores, source attribution, and Unverified/Not Found labels |
| **Constraints** | Any field without adequate evidence is marked Unverified or removed — never invented |

### 12.3 LangGraph Workflow

```
[Start] → Input Parsing → Discovery Agent → Extraction Agent → Synthesis Agent → Verification Agent → [Report Output]
                ↑                                                                      |
                └──────────── Retry / partial re-run on source failure ───────────────┘
```

**State Management:** LangGraph maintains a shared state object across agents containing: subject identifiers, discovered sources, extracted records, draft synthesis, and verification results.

**Termination Conditions:**
- Verification Agent approves the report → success
- Maximum retry count reached → return partial report with explicit gap annotations
- Critical failure (e.g., no sources found) → return empty report with explanatory message

### 12.4 Model Usage

| Task | Model | Rationale |
|------|-------|-----------|
| Discovery reasoning | GPT-5.5 | Strong reasoning for entity resolution and source prioritization |
| Structured extraction | GPT-5.5 | High accuracy on structured output with PydanticAI schemas |
| Summary synthesis | GPT-5.5 | Quality narrative generation from structured data |
| Verification & scoring | GPT-5.5 | Nuanced judgment for evidence matching and confidence assignment |

### 12.5 AI Safety Guardrails

- System prompts explicitly prohibit fabrication and require source grounding.
- PydanticAI output schemas reject free-form text where structured fields are expected.
- Verification Agent runs as a mandatory final step — no bypass path to the user.
- All LLM calls are logged with inputs, outputs, and token usage for audit.
- Rate limiting and cost caps per job prevent runaway agent loops.

---

## 13. Security Considerations

### 13.1 Threat Model Summary

| Threat | Mitigation |
|--------|------------|
| Unauthorized API access | API key authentication; rate limiting; IP allowlisting (enterprise) |
| Data exfiltration via reports | Access controls on persisted reports; encryption at rest |
| Malicious file uploads (PDF/screenshot) | File type validation; size limits; sandboxed parsing; malware scanning |
| SSRF via user-supplied URLs | URL allowlist/blocklist; no internal network access from workers |
| Prompt injection via scraped content | Input sanitization; agent isolation; output validation via Pydantic schemas |
| Secret leakage | Environment variables and secrets manager; no secrets in code or logs |
| Denial of service | Rate limiting; job queue backpressure; per-user quotas |
| Extension privilege abuse | Minimal permissions (Manifest V3); content script isolation |

### 13.2 Authentication & Authorization

- MVP: Email/password authentication with secure session tokens; API keys for programmatic access.
- Post-MVP: OAuth 2.0 / OIDC SSO; RBAC with admin, member, and viewer roles.
- All authenticated endpoints require valid credentials; report access is scoped to the owning user/team.

### 13.3 Data Protection

- TLS 1.2+ for all client-server and service-service communication.
- Encryption at rest for PostgreSQL, object storage, and Redis (where supported by provider).
- Uploaded files stored in private buckets with pre-signed URL access; auto-expiry policies for temporary files.

### 13.4 Infrastructure Security

- Principle of least privilege for all service IAM roles.
- Network segmentation: workers have no public ingress; only API gateway is exposed.
- Regular dependency scanning and container image vulnerability checks.
- Secrets rotation policy for API keys and database credentials.

### 13.5 Secure Development Practices

- No hardcoded secrets; environment variables only.
- Input validation on all API endpoints.
- Parameterized database queries via SQLAlchemy ORM.
- Structured exception handling — no stack traces exposed to clients in production.

---

## 14. Privacy Considerations

### 14.1 Data Philosophy

Sherlock AI processes **publicly available professional information** and user-uploaded documents. It is not designed to access private accounts, bypass authentication walls, or collect data from non-public sources.

### 14.2 Data Categories

| Category | Examples | Handling |
|----------|----------|----------|
| **User-provided inputs** | Profile URLs, resume PDFs, screenshots | Stored securely; associated with user account; deletable on request |
| **Discovered public data** | LinkedIn public profile, GitHub repos, personal site content | Cached for report generation; attribution preserved |
| **Generated reports** | Structured intelligence output | Persisted per user; exportable; deletable |
| **System metadata** | Job IDs, timestamps, token usage | Retained for observability and billing |

### 14.3 Regulatory Considerations

| Regulation | Relevance | Approach |
|------------|-----------|----------|
| **GDPR** | Users and subjects may be in the EU | Lawful basis documentation; data subject access and deletion requests; DPA for enterprise |
| **CCPA/CPRA** | California residents | Do-not-sell policy; consumer rights portal (post-MVP) |
| **FCRA** | If used for employment screening | Sherlock AI is a research tool, not a consumer reporting agency — legal review required before marketing for background checks |

### 14.4 User & Subject Rights

- **Users** can delete their account, uploaded files, and generated reports.
- **Data subjects** (individuals profiled) can submit removal requests for cached data — evaluated against public availability and legal obligations.
- Privacy policy and terms of service clearly describe data sources, retention periods, and prohibited uses.

### 14.5 Prohibited Uses

The platform SHALL NOT support or facilitate:

- Stalking, harassment, or doxxing
- Discrimination based on protected characteristics
- Accessing or inferring private/non-public personal data
- Circumventing platform authentication or paywalls
- Bulk scraping for resale of personal data

### 14.6 Data Retention

| Data Type | MVP Retention | Configurable (Enterprise) |
|-----------|---------------|---------------------------|
| Generated reports | 12 months | Yes |
| Uploaded PDFs/screenshots | 90 days after report generation | Yes |
| Source cache metadata | 30 days | Yes |
| Audit logs | 24 months | Yes |

---

## 15. Risks and Limitations

### 15.1 Technical Risks

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Source unavailability (site blocks, API changes) | Incomplete reports | High | Multi-source discovery; graceful degradation; cached data |
| LLM hallucination despite guardrails | Incorrect data in reports | Medium | Mandatory Verification Agent; confidence scoring; QA audit sampling |
| Slow report generation | Poor user experience | Medium | Async job queue; caching; agent pipeline optimization |
| PDF parsing failures (complex layouts) | Missing resume claims | Medium | Multiple parsing strategies; user feedback on failures |
| Chrome extension store rejection | Delayed extension launch | Low | Early compliance review; minimal permissions |

### 15.2 Legal & Compliance Risks

| Risk | Impact | Likelihood | Mitigation |
|------|--------|------------|------------|
| Platform ToS violations (LinkedIn, etc.) | Cease-and-desist; API revocation | Medium | Use authorized APIs where available; respect robots.txt; legal review |
| GDPR/CCPA complaints from data subjects | Fines; reputational damage | Low | Clear privacy policy; deletion workflow; legal counsel |
| Misuse for harassment or discrimination | Reputational and legal liability | Medium | ToS enforcement; usage monitoring; report abuse mechanism |

### 15.3 Product Limitations

| Limitation | Description |
|------------|-------------|
| **Public data only** | Sherlock AI cannot access private profiles, gated content, or authenticated-only data. |
| **Coverage gaps** | Individuals with minimal public footprints will yield sparse reports — correctly labeled as Not Found. |
| **Freshness** | Reports reflect data at time of generation; no real-time sync in MVP. |
| **Language** | MVP optimized for English-language sources and reports. |
| **Accuracy ceiling** | Confidence scores reflect evidence quality, not guaranteed truth; users must exercise judgment. |
| **Not a background check service** | Sherlock AI is not FCRA-compliant and should not be marketed or used as a formal background screening tool without legal review. |

### 15.4 Dependency Risks

| Dependency | Risk | Mitigation |
|------------|------|------------|
| GPT-5.5 API | Pricing changes, rate limits, model deprecation | Abstract LLM provider interface; monitor usage costs |
| Public platform APIs | Access restrictions, policy changes | Modular source connectors; fallback to public web extraction |
| Chrome Web Store | Policy changes for data-related extensions | Web app as primary channel; extension as enhancement |

---

## 16. Success Metrics

### 16.1 North Star Metric

**Verified Reports Generated per Week** — the count of completed reports where ≥ 80% of fields are verified (confidence ≥ 0.7) with source attribution.

### 16.2 Product Metrics

| Metric | MVP Target | Measurement |
|--------|------------|-------------|
| Report completion rate | ≥ 90% | Jobs completed / jobs submitted |
| P50 report generation time (URL-only) | ≤ 60 seconds | Job queue timestamps |
| Verified field ratio | ≥ 70% | Fields with confidence ≥ 0.7 / total fields |
| User-return rate (7-day) | ≥ 40% | Users with ≥ 2 sessions in 7 days |
| Fabrication incident rate | 0% | QA audits + user-reported errors |

### 16.3 Business Metrics

| Metric | MVP Target | Measurement |
|--------|------------|-------------|
| Registered users | 500 in first 90 days | Auth system |
| Weekly active users (WAU) | 100 by day 90 | Analytics |
| Reports per active user per week | ≥ 5 | Job metadata |
| Chrome extension installs | 200 by day 90 | Chrome Web Store analytics |

### 16.4 Technical Metrics

| Metric | Target | Measurement |
|--------|--------|-------------|
| API uptime | ≥ 99.5% | Uptime monitoring |
| P99 API latency (cached reports) | ≤ 1 second | APM |
| Job queue backlog (P95) | ≤ 30 seconds wait | Redis metrics |
| Error rate | ≤ 2% of jobs | Structured logs |
| LLM cost per report | ≤ $0.50 (URL-only) | Token usage tracking |

### 16.5 Qualitative Metrics

- User satisfaction score (CSAT) ≥ 4.0 / 5.0 collected after report generation
- Net Promoter Score (NPS) survey at 30 and 90 days post-launch
- Quarterly manual audit of 50 random reports for accuracy and attribution quality

---

## 17. Technology Stack

### 17.1 Frontend

| Technology | Purpose |
|------------|---------|
| **Next.js 15** | React framework with SSR/SSG, routing, and API routes |
| **React** | Component-based UI |
| **TypeScript** | Type-safe frontend development |
| **Tailwind CSS** | Utility-first styling |
| **shadcn/ui** | Accessible, composable UI component library |

### 17.2 Backend

| Technology | Purpose |
|------------|---------|
| **FastAPI** | High-performance async Python API framework |
| **PostgreSQL** | Primary relational database for reports, users, and metadata |
| **Redis** | Job queue, caching, and rate-limit token storage |
| **SQLAlchemy** | ORM for database access and migrations |

### 17.3 AI & Agents

| Technology | Purpose |
|------------|---------|
| **GPT-5.5** | Large language model for discovery, extraction, synthesis, and verification |
| **LangGraph** | Multi-agent workflow orchestration and state management |
| **PydanticAI** | Structured output validation and agent I/O schemas |

### 17.4 Browser Extension

| Technology | Purpose |
|------------|---------|
| **Chrome Manifest V3** | Extension platform with service worker architecture |
| **TypeScript** | Shared type safety with web frontend |

### 17.5 Infrastructure (Recommended)

| Technology | Purpose |
|------------|---------|
| **Docker** | Containerization for API and worker services |
| **S3-compatible storage** | Uploaded file storage (PDFs, screenshots) |
| **GitHub Actions** | CI/CD pipeline |
| **Managed PostgreSQL & Redis** | Database and queue hosting (e.g., AWS RDS, ElastiCache, or equivalents) |

### 17.6 Engineering Standards

- Production-quality code only.
- Clean Architecture with SOLID principles.
- Modular files; no duplicated logic.
- Async/await throughout backend services.
- Environment variables for all configuration and secrets.
- Architecture and implementation strategy documented before code generation.
- Comprehensive input validation and structured exception handling.

---

## 18. Development Roadmap

### Phase 0 — Foundation (Weeks 1–2)

| Deliverable | Details |
|-------------|---------|
| Repository scaffolding | Monorepo or multi-repo structure; CI/CD pipeline; linting and formatting |
| Database schema design | Reports, jobs, users, source references |
| API skeleton | FastAPI project with health check, auth stub, and job endpoints |
| Web app skeleton | Next.js 15 project with auth pages and layout |
| Agent pipeline prototype | LangGraph workflow with mock agents; end-to-end proof of concept |
| Architecture documentation | ADRs for key decisions; API schema draft |

**Exit criteria:** A hardcoded demo report flows from API submission to web display.

### Phase 1 — Core Pipeline (Weeks 3–6)

| Deliverable | Details |
|-------------|---------|
| Discovery Agent | Public profile discovery from seed URL |
| Extraction Agent | Structured data extraction from at least 2 source types (e.g., LinkedIn public, GitHub) |
| Synthesis Agent | Professional summary and timeline generation |
| Verification Agent | Confidence scoring, source attribution, unverified labeling |
| Resume PDF parsing | Upload, parse, and cross-reference pipeline |
| Job queue | Redis-backed async processing with status polling |
| Report persistence | Full CRUD for reports in PostgreSQL |

**Exit criteria:** Real URL input produces a verified, attributed report end-to-end.

### Phase 2 — Web Application (Weeks 5–8)

| Deliverable | Details |
|-------------|---------|
| Input form | URL and PDF upload with validation |
| Report view | Structured display with confidence indicators and source links |
| Job progress UI | Real-time status updates during generation |
| User authentication | Registration, login, session management |
| Report history | List and revisit past reports |

**Exit criteria:** Authenticated user can submit, track, and view reports entirely through the web app.

### Phase 3 — Chrome Extension (Weeks 7–9)

| Deliverable | Details |
|-------------|---------|
| Extension scaffold | Manifest V3 with minimal permissions |
| Profile detection | Identify supported pages and show action button |
| API integration | Submit current page URL; poll for report |
| Summary panel | Inline display of key report fields |

**Exit criteria:** Extension triggers a lookup from LinkedIn and displays results in-panel.

### Phase 4 — Hardening & Launch (Weeks 9–12)

| Deliverable | Details |
|-------------|---------|
| QA & accuracy audit | Manual review of 100 reports; fabrication test suite |
| Performance optimization | Latency targets met; caching tuned |
| Security review | Penetration testing; dependency audit; secrets audit |
| Observability | Logging, metrics, alerting, and dashboards |
| Documentation | API docs, user guide, privacy policy, terms of service |
| Beta launch | Invite-only release to 50 early users |
| Public launch | Open registration; Chrome Web Store submission |

**Exit criteria:** MVP Definition of Done (Section 9) met; beta feedback incorporated.

### Post-MVP Roadmap Summary

| Phase | Timeline | Focus |
|-------|----------|-------|
| Phase 5 | Weeks 13–18 | Screenshot input, report export, side-by-side comparison |
| Phase 6 | Weeks 19–26 | Team workspaces, RBAC, SSO, bulk enrichment |
| Phase 7 | Weeks 27–36 | ATS/CRM integrations, profile change alerts, API marketplace |
| Phase 8 | Weeks 37+ | Enterprise on-premise, custom scoring, multi-language |

---

## Appendix A: Glossary

| Term | Definition |
|------|------------|
| **Profile Intelligence** | Structured, sourced professional information about an individual derived from public data |
| **Confidence Score** | A numeric or categorical rating indicating how strongly a data point is supported by evidence |
| **Source Attribution** | A reference to the origin of a data point (URL, API, document) |
| **Verification** | The process of cross-referencing claims against evidence and labeling unverified fields |
| **Research Job** | An asynchronous task that processes inputs and produces an intelligence report |
| **Fabrication** | Presenting AI-generated or inferred data as verified fact without supporting evidence — strictly prohibited |

## Appendix B: Document History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-06-26 | Engineering | Initial Product Bible draft |

---

*This document is the authoritative product reference for Sherlock AI. It should be updated as scope, architecture, or requirements evolve. All engineering work should align with the verification-first principles and technology decisions defined herein.*
