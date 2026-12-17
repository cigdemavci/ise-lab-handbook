# ISE Lab — Organizational Structure

**Status:** Proposed organizational structure

## Organizational diagram

```mermaid
flowchart TB
    PI["Dr. Çiğdem Avcı<br/>Principal Investigator"]
    subgraph TEAM["ISE Lab — Functional roles"]
        direction LR
        O["Ömer<br/>Lab Coordinator<br/>Telecom Assurance & Optimization"]
        A["Adil<br/>QA Lead<br/>Distributed Protocol Assurance"]
        S["Sualp<br/>Team Lead & Deputy Lab Coordinator<br/>Distributed Protocol Assurance"]
        M["Murat Can<br/>Systems Engineering Lead<br/>Design Assurance<br/>SW Engineering R&D Lead"]
        B["Berke<br/>AI R&D Lead<br/>Quantum Assurance"]
        E["Elif Naz<br/>Project Proposal Coordinator<br/>Quantum Assurance"]
    end
    subgraph GUEST["Guest Researchers"]
        direction LR
        H["Hande"]
        K["Berkay"]
    end
    PI ---|Academic oversight| TEAM
    TEAM ---|Research collaboration| GUEST
```

The Principal Investigator provides academic oversight. Core functional roles are shown as peers. Guest researchers are grouped separately below for visual clarity, not as subordinate staff. Distributed Protocol Assurance includes the Gossip Protocol research area. Coordination relationships are Ömer–Sualp (lab coordination), Berke–Murat Can (R&D), Adil–Sualp (Distributed Protocol Assurance), and Berke–Elif Naz (Quantum Assurance).

## Role register

| Member | Role | Functional responsibility |
|---|---|---|
| Dr. Çiğdem Avcı | Principal Investigator | Research direction, academic oversight and approval |
| Ömer | Lab Coordinator | Laboratory coordination; Telecom Assurance & Optimization |
| Adil | QA Lead | Quality Assurance; Distributed Protocol Assurance |
| Sualp | Team Lead & Deputy Lab Coordinator | Team coordination; Distributed Protocol Assurance |
| Murat Can | Systems Engineering Lead & SW Engineering R&D Lead | Systems engineering; Design Assurance; software engineering R&D coordination |
| Berke | AI R&D Lead | Artificial intelligence research and development coordination; Quantum Assurance |
| Elif Naz | Project Proposal Coordinator | Project proposal coordination; Quantum Assurance |
| Hande | Guest Researcher | Research collaboration |
| Berkay | Guest Researcher | Research collaboration |

## Student-led project teams

```mermaid
flowchart LR
    PI["Principal Investigator<br/>Academic oversight & membership approval"]
    subgraph PROJECTS["Autonomous research projects"]
        direction TB
        P1["Project Lead A · Approved project team"]
        P2["Project Lead B · Individual research"]
        P3["Project Lead C · Approved project team"]
    end
    I["Shared AI-Native Lab Infrastructure"]
    PI --- PROJECTS --- I
```

- Students may lead their own research projects individually or form teams by contacting other students.
- New team members require the Principal Investigator's approval before joining a project.
- Project Leads may coordinate tasks and project activities within approved scope.
- Laboratory functional roles and project leadership are distinct; functional roles do not confer academic authority over other students.
- Authorship is determined by actual scholarly contribution, not organizational title.
- Guest participation and access are subject to approval and applicable research and data governance requirements.

## Shared infrastructure

All approved projects use applicable common research procedures, AI-native engineering infrastructure, version control, traceability, quality assurance and research integrity practices.

## Open decisions

- Detailed role mandates, decision rights and deputies beyond those explicitly listed.
- Whether guest researchers may independently lead projects.
- Project-specific team membership and reporting arrangements.
