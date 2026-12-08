# From Education to Industry — Software Engineering, AI-Native SDLC and Assurance Guidance

[Turkish version](industry-guidance.md) · [Wiki index](../WIKI_TOC.en.md) · [Student handbook](../README.en.md) · [Lab pack](../labs/README.md)

**Status:** Educational guidance page · 8 December 2026

> **Scope and limitations:** The tutorials, sample code, agent roles, testing policies, rubrics and demonstrators provided by this laboratory are illustrative reference materials for education and research. They do not constitute an industrial standard, certification programme, production-ready infrastructure or declaration of conformity with any standard. Real projects must follow applicable standards, contractual obligations, legislation, risks, criticality, organizational policies and approvals by authorized specialists. Passing a laboratory test does not establish industrial conformity or product safety.

## Table of contents

- [1. Differences between the lab and industry](#1-differences-between-the-lab-and-industry)
- [2. Life cycle and quality standards](#2-life-cycle-and-quality-standards)
- [3. Open industry guidance](#3-open-industry-guidance)
- [4. Mapping the lab tutorials](#4-mapping-the-lab-tutorials)
- [5. AI-native test engineering](#5-ai-native-test-engineering)
- [6. Domain-specific assurance](#6-domain-specific-assurance)
- [7. Additional work required for production adoption](#7-additional-work-required-for-production-adoption)
- [8. Recommended reading paths](#8-recommended-reading-paths)

## 1. Differences between the lab and industry

| Laboratory example | Additional requirements in industrial practice |
|---|---|
| Synthetic scenarios and limited test data | Actual operating conditions, representative and independent data, and data governance |
| Agent roles and prompt contracts | Enforcement and auditing of identity, authorization, tool access and data access in the actual environment |
| Local hooks and CI gates | Protected branches, independent approval, bypass management, configuration and change control |
| Example specifications, ADRs, GSN arguments and evidence | Approved requirements baseline, traceability, risk-based assurance planning and independent assessment |
| Student rubric and agent-free defence | Organization-specific competencies and responsibilities, training and audit records |
| Demonstrations and illustrative metrics | Actual measurements, reproducible experiments, failure analysis and operational monitoring |

There is no single universal AI-native SDLC method in industry. Teams select methods according to risk and context. Cross-model-family review, locked tests and autonomy classes in the lab are local educational design choices, not universal requirements or guarantees of independence. Binding CI enforcement requires correctly configured environments with protected permissions.

## 2. Life cycle and quality standards

The following links direct readers to official catalogues. Full texts of some standards may require payment. Check the applicable edition and the version required by the contract separately.

| Reference | What to learn |
|---|---|
| [ISO/IEC/IEEE 12207:2026](https://www.iso.org/standard/90219.html) | Software life cycle processes: development, acquisition, operation, maintenance and retirement |
| [IEEE Systems Council — Standards and Best Practices](https://ieeesystemscouncil.org/standards/system-engineering-standards) | Introduction to SWEBOK, IEEE 730 and the ISO/IEC/IEEE 29119 series; testing processes, documentation and techniques |
| [ISO/IEC 25010:2023](https://www.iso.org/standard/78176.html) | Product quality model and measurable quality objectives |

These references do not form a compliance matrix for the lab documentation. Requirements-level mapping, applicability assessment and evidence review are separate activities.

## 3. Open industry guidance

| Reference / type | Purpose |
|---|---|
| [Google Engineering Practices — Code Review](https://google.github.io/eng-practices/review/) — company practice guide | Design, complexity, testing, maintainability and independent code review |
| [NIST SSDF SP 800-218 v1.1](https://csrc.nist.gov/pubs/sp/800/218/final) — open recommendations framework | Secure development, protection of software components and vulnerability management |
| [NIST SSDF project page](https://csrc.nist.gov/Projects/ssdf) — open guidance and profiles | Generative AI and foundation model development profiles, including SP 800-218A; do not confuse their scope with the use of coding agents |
| [NIST AI RMF GenAI Profile, AI 600-1](https://doi.org/10.6028/NIST.AI.600-1) — voluntary risk management guidance | Identifying, assessing and managing AI risks |
| [OWASP Securing Agentic Applications Guide 1.0](https://genai.owasp.org/resource/securing-agentic-applications-guide-1-0/) — open community guidance | Agent access boundaries, tool use and security design |
| [OWASP AISVS](https://owasp.github.io/www-project-artificial-intelligence-security-verification-standard-aisvs-docs/) — open catalogue of verification requirements | Testable security requirements for AI systems |
| [NASA Software Engineering and Assurance Handbook](https://swehb.nasa.gov/) — open institutional guidance | Life cycle, verification and validation (V&V), assurance and evidence management |

These sources have different authorities and purposes. A company practice guide or voluntary framework is not equivalent to a contractual standard.

## 4. Mapping the lab tutorials

| Lab material | Industrial topic to investigate | Starting reference |
|---|---|---|
| [Week 1: Prompt injection](../labs/lab-01-prompt-injection.md) | Untrusted input, tool permissions, secrets and threat modelling | OWASP Agentic Guide, AISVS, SSDF |
| [Week 2: Test manipulation](../labs/lab-02-test-manipulation.md) | Test integrity, change management, independent review and CI | Google Code Review, SSDF, 29119 |
| [Week 3: Comprehension debt](../labs/lab-03-comprehension-debt.md) | Maintainability and comprehensibility of requirements and design | ISO 25010, Google Code Review |
| [Week 4: pass@k / pass^k](../labs/lab-04-pass-k-eval.md) | Stochastic evaluation, repeated experiments and acceptance risks | NIST AI RMF GenAI Profile |
| [Week 5: Agent-free debugging and governance](../labs/lab-05-agentless-debug-and-governance.md) | Competency, security, data and licence governance | SSDF, AI RMF |
| [Video Tracking Workshop](../labs/video-tracking-workshop.en.md) | Requirements, regression, event contracts and test evidence | 29119, Google Code Review, NASA SWEHB |
| [Multi-Agent SDLC](multi-agent-sdlc-case-study.en.md) | Separation of duties, change management and verification management | 12207, NASA SWEHB, OWASP |
| [Capability-Based Agent Design](capability-based-agent-design-tutorial.en.md) and [Portable Agent Skills](portable-agent-skills-tutorial.en.md) | Authorization, evaluation, portability and configuration | OWASP, AI RMF |
| [Human-on-the-Loop](human-on-the-loop-tutorial.en.md) | Human oversight, escalation, autonomy and decision accountability | AI RMF, OWASP |
| [Agentic Pattern Library](https://github.com/cigdemavci/agentic-pattern-library) | Evidence maturity and applicability boundaries of patterns | NASA SWEHB, ISO 25010 |

This mapping is a topic-based reading recommendation, not a normative clause mapping. The p^k calculation in the pass^k example assumes independent trials with identical success probabilities; actual agent outcomes may be correlated.

## 5. AI-native test engineering

[English v2.1](https://drive.google.com/file/d/1t8LEGllnkeiZJuvrgZ4U5RoLkG-GSLWr/view) · [Turkish v2.1](https://drive.google.com/file/d/1z80HRKoHR1KoS81eKYE9EVor6XnAxOMt/view) — research draft.

Using AI to generate software tests and testing a system that incorporates AI are different activities. Testing agentic workflows can be treated as a third dimension. Test engineers first establish approved acceptance criteria and independent expected results, separating test generation, execution, defect detection and decision authority. Coverage, mutation score and passing tests are distinct indicators; none provides assurance on its own.

The video tracking starter is not a learned object detection model. It illustrates colour-based tracking and Canny/Sobel edge detection on synthetic images. It can teach object identity and event contracts. Real images, varied environments, occlusion, false positives and negatives, performance, data privacy and field validation require separate assessment. TRACK-001 is a proposal in the advanced tutorial and must not be assumed to be an implemented feature.

Executing the new tests and mutants in v2.1 remains an open verification activity. The proposed acceptance criteria also require approval. See the [Wiki review status (Turkish)](../WIKI_TOC.md#ai-native-test-engineering--inceleme-durumu).

## 6. Domain-specific assurance

- Space: [ECSS-E-ST-40C Rev.1 (2025)](https://ecss.nl/standard/ecss-e-st-40c-rev-1-software-30-april-2025/?template=discovery) and [ECSS-Q-ST-80C Rev.2 (2025)](https://ecss.nl/standard/ecss-q-st-80c-rev-2-software-product-assurance-30-april-2025/). Software engineering and software product assurance require project-specific tailoring.
- NASA projects: [NPR 7150.2D and NASA-STD-8739.8 resources](https://www.nasa.gov/intelligent-systems-division/software-management-office/nasa-software-engineering-procedural-requirements-standards-and-related-resources/). Applicability depends on the contract and project classification.
- Healthcare, automotive, aviation, finance and other regulated industries: Their own safety, security, quality, data and regulatory requirements must be identified separately; space standards do not automatically transfer to these domains.

The lab's EGS-CC/ECSS profile is an illustrative educational tailoring exercise, not space software qualification. ClinAssure and other research demonstrators do not provide evidence of operational or clinical validation.

## 7. Additional work required for production adoption

1. Define system boundaries, stakeholders, intended use and criticality.
2. Select applicable standards and contracts; establish requirements-level tailoring and a compliance matrix.
3. Obtain approval for risk, threat, safety, security, privacy and data governance plans.
4. Establish configuration baselines for requirements, architecture, test oracles, test data, model versions and tool versions.
5. Implement and verify actual access controls, independent test environments and CI/approval mechanisms.
6. Conduct independent V&V, regression testing, fault injection, performance testing and required security assessments; disclose unresolved findings.
7. Document authorized acceptance and release decisions; establish monitoring, incident management, rollback, model/dependency change and maintenance processes.

These are recommended preparation steps, not an exhaustive certification checklist.

## 8. Recommended reading paths

1. **Undergraduate student:** [Lab onboarding guide](../README.en.md), Google Code Review, Video Tracking Workshop and ISO 29119 concepts.
2. **Test/QA engineer:** ISO 29119, ISO 25010, NIST SSDF, the AI-native test guide and research on independent test oracles.
3. **AI/agent developer:** OWASP Agentic Guide, AISVS, AI RMF GenAI Profile and Multi-Agent SDLC.
4. **Assurance researcher:** NASA SWEHB, ISO 12207, applicable domain standards and the lab's experimental protocols.

The Turkish source page records a review of official online reference descriptions dated 8 December 2026. This English edition preserves those references; it does not constitute a new source verification. Full clause-level review of paid standards, a comprehensive industry survey, operational auditing of laboratory controls and conformity assessment have not been performed. This page is an educational reading map.
