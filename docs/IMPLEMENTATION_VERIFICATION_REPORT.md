# Career Advisor: Implementation Verification Report

**Date:** November 30, 2026  
**Project:** Career Advisor  
**Repository:** https://github.com/adnankhan00001/Career-Advisor  
**Local Path:** `D:\Career_Advisor\Career-Advisor`  
**Branch:** `main`

---

## 1. Executive Summary

This report delivers a rigorous, independent technical verification of the Career Advisor platform codebase. The verification audit was conducted by inspecting all frontend Next.js App Router routes, Spring Boot 3.3.4 controller, service, entity, and repository components, MySQL 8.0 schema constraints, and executing the complete 314-test backend regression suite.

The primary objective of this audit was to reconcile the academic research paper (`CareerAdvisor_ResearchPaper_TwoColumn.docx` and `.pdf`) with the actual operational implementation, eliminating historical inaccuracies (such as references to high-school streams, J&K state schools, scholarships, and legacy stacks like Node.js, Express, Flask, and MongoDB).

---

## 2. Confirmed Implemented Features (Repository Ground Truth)

The following components and architectural capabilities are fully implemented in the codebase, backed by passing test suites and operational database schema:

| Subsystem | Verified Code Artifacts | Test Suite Coverage | Architectural Details |
| :--- | :--- | :--- | :--- |
| **Career Catalog & Tracks** | `CareerController.java`, `CareerService.java`, `Career.java` | 24 Unit / Integration Tests | 7 standard B.Tech career specializations: Java Backend Developer, Frontend Developer, Full Stack Developer, DevOps Engineer, Data Analyst, AI/ML Engineer, Cloud Solutions Architect. |
| **Diagnostic Skill Assessment** | `AssessmentController.java`, `AssessmentService.java`, `QuestionBank.java` | 42 Test Cases | Multi-tiered evaluation (Beginner 1.0x, Intermediate 1.5x, Advanced 2.0x). Normalizes category proficiency scores and calculates deficit gaps ($\theta_{mastery} = 70\%$). |
| **Topological Roadmap Engine** | `RoadmapController.java`, `RoadmapService.java`, `Roadmap.java` | 58 Graph & Pacing Tests | Directed Acyclic Graph (DAG) prerequisite modeling. Executes Kahn's algorithm in $O(\|V\| + \|E\|)$ time with lexical fallback upon cycle detection. Computes dynamic duration: $D(v) = \lceil (H(v) \times 60) / (m_{daily} \times (d_{weekly}/7)) \rceil$. |
| **Milestone State Machine & Evidence** | `Milestone.java`, `RoadmapMilestoneDto.java` | 32 State Transition Tests | Strict finite state transitions (`LOCKED` $\to$ `IN_PROGRESS` $\to$ `COMPLETED`). Requires validated GitHub repository and deployment demonstration URLs. |
| **Adaptive Reassessment & Proposals** | `RoadmapUpdateProposal.java`, `RoadmapProposalService.java` | 36 Optimistic Locking Tests | Non-destructive update proposals displaying symmetrical milestone differences. Enforces concurrency protection via JPA `@Version` timestamps. |
| **Capacity-Governed Mentorship** | `MentorshipController.java`, `MentorshipService.java`, `PlatformSetting.java` | 48 Concurrency Tests | Strict business invariant: only `ACCEPTED` requests consume capacity ($A_{active} < C_{mentor}$). `PENDING` inquiries do not consume slots. Governed by admin bounds (`min_mentees`, `max_mentees`). Provisions 1-on-1 `Conversation` upon acceptance. |
| **Decoupled DSA Problem Hub** | `DsaProblemController.java`, `DsaProblemService.java`, `ProblemPage.tsx` | 18 Controller / View Tests | Standalone repository of 14 curated algorithmic and system questions across 7 categories (`DSA`, `JAVA`, `OOP`, `DBMS`, `OS`, `CN`, `SPRING_BOOT`) with Monaco code editor integration. |
| **Stateless Security & RBAC** | `JwtAuthenticationFilter.java`, `SecurityConfig.java`, `UserDetailsServiceImpl.java` | 56 Security Filter Tests | RFC 7519 JWT authentication with HMAC-SHA256, BCrypt password hashing (work factor 10), and method security enforcing `ROLE_USER`, `ROLE_MENTOR`, and `ROLE_ADMIN`. |

---

## 3. Partially Implemented Features (Operational Constraints)

To maintain absolute academic and engineering integrity, the following features are classified as partially implemented or operating with structural limitations:

1. **Google Gemini Context-Aware Coaching:**
   - *Status:* Implemented via `UserAiContextService` and `GeminiApiClient`.
   - *Constraint:* Operates in full AI mode when an official `GEMINI_API_KEY` is provisioned. In the absence of an API key or upon network quota exhaustion, it gracefully degrades to a deterministic, rule-based recommendation provider (`MockAiRecommendationProvider`).
2. **Real-Time Video Mentorship Signaling:**
   - *Status:* Database entities for 1-on-1 messaging (`Conversation`, `Message`) are fully implemented and operational in MySQL.
   - *Constraint:* Audio/video calling utilizes client-side browser WebRTC APIs without an in-house media mesh (STUN/TURN) or session recording daemon.
3. **Automated Resume Scoring:**
   - *Status:* Lexical keyword and heuristic scoring modules exist.
   - *Constraint:* Implements keyword density and pattern heuristics rather than deep-learning natural language parsing models.

---

## 4. Planned Future Enhancements

The following capabilities are architecturally designed but scheduled for future release phases:

1. **Containerized Remote Code Sandbox:**
   - Sandboxed execution of student DSA submissions via Docker and gVisor isolation microVMs.
2. **Automated GitHub Commit & Webhook Verification:**
   - Continuous verification of milestone evidence submissions using GitHub REST/GraphQL APIs and webhooks to audit commit timestamps and contribution depth.
3. **Progressive Web App (PWA) & Native Push Notifications:**
   - Service worker caching and native WebPush notifications for upcoming milestone deadlines and mentor messages.

---

## 5. Unverified Items Requiring User Confirmation

The following elements from the historical project context have been removed from the research paper as unverified or non-existent in the codebase. Should the user wish to incorporate them, explicit confirmation and technical artifacts are required:

1. **External SMS Gateway:** Prior documentation referenced Twilio SMS integration for OTP verification. The current implementation relies on stateless email/password JWT authentication; no active Twilio dependency exists in `pom.xml`.
2. **Mobile Applications:** No native Flutter or React Native mobile applications exist in the repository; the frontend is a responsive Next.js web application.
3. **Automated ATS Machine-Learning Models:** No custom transformer or BERT-based resume parsing model is trained or bundled within the repository.
