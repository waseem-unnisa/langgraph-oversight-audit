# Oversight Gaps in LangGraph Agentic Pipelines: An Empirical Audit

**Author:** Waseem Unnisa  
**Date:** August 2026  
**Status:** Research Report v1.0

---
## Abstarct
Human-in-loop controls are widely used in agentic AI piplines, but theinformation baisi of these contols has not examined. This paper audits a production 8-node LangGraph ppipeline to document what state information is available at each node vs what is exposed to human reviewers. I I found that onlly 2 ut of 8 nodes are visible to the human reviewer, representing 25% oversight coverage, which may lead to contradicting information and missed risk warnnings being approved without detection. AT node 7, the approval step should allow reviewers to provide more detailed, risk based feedback or intervation rather than a binary approve/reject decision.
---
## 1.Introduction
Human oversight of AI agents matters because autonomous systems can make mistakes, produce unreliable information, or take actions
that may not align with human expectations. In my Autonomous AI Reasearch Copilot, I noticed that the system could independently plan research, retieve information, analyze sources, and generate a final report with out providing enough visibility into how decisions were made. This created a governance problem because it was difficult to audit the agents actions, identify where errors occured, and determine when human intervention was necessary. To address this problem, this project develops
a LangGraph -based oversight
and audit layer around the research workflow. The system monitors important agent actions, records relevent decisions and outputs, and introduces opportunites for humn review and intervention. The gaol is to make the research copilot more transparent , traceable, auditable, and controllable while still allowing it to perform tasks autonomously.
---

## 2. The pipeline under study
The audited system is an Autonomus AI Research Copilot an 8 node LangGraph state machime designed to conduct research on user-specified topics and produce structured reports. The pipline includes:

**Planner:** Decomposes user query into research subtasks
**Search:** Retrieves sources via tavily (web) and ArXiv (academic)
**RAG:** Embeds and retrieves relevant document chunks via ChromaDB
**Analyzer:** Sythesizes retrived content into structuresanalysis
**Fact Verification:** Verifies claims before report generation
**Report:** Generates final research report
**Human Approval:** Human reviewer approves or request changes
**PDF Erport:** Generates downloadable report

The system is selected as a case sutdy because it represents a real, deployed agenticpipeline that explicitly includes a human approval mechanism - making it an ideal subject for examining whether tthis mechanism provides genuine oversight.

---

## 3. Methodology
- I studied the Ai Research Copilot's workflow node by node and checked where the agent makes decisions, uses information, and instreset with humans.
- I considered an action visible if a human can see or rewiew it and hidden if the system perform it internally without showing the resoning or decision clearly.
- I used the chan et al.(2024) framework to identify and evalute gaps in AI oversight, focusing an areas such as transperency, human control and accountability.

Findings are compared with the oversight framework by chan et al.(2024)
. this framework looks at four groups: developers, deployers, users, and people affected by the AI systems and the respective information needs.
---
## 4. Findings

### 4.1 Oversight coverage

| Node | Human Visible | Risk Level |
|------|--------------|------------|
| 1. Planner | No | HIGH |
| 2. Search | No | CRITICAL |
| 3. RAG | No | HIGH |
| 4. Analyzer | No | HIGH |
| 5. Fact Verifier | No (label only) | CRITICAL |
| 6. Report | Yes (output only) | MEDIUM |
| 7. Human Approval | Yes | CRITICAL |
| 8. PDF Export | Minimal | LOW |

**Human oversight coverage: 2/8 nodes (25.0%)**

### 4.2 Tstructural gaps
- First Node 5 exhibits active false confidence, where the system may - present research conclusions woth greater certainty than the available evidence suppoorts. 
- Second Node 2 has source selection opacity, making it diffcult to understant whu particular sources were selected or excluded suring the research.
- Finally Node 7 uses bianry  approvel interface, which limits human oversight to simple apporoval or rejection rather than allowing reviewers to provide more detailed, risk-based feedback or intervation.
---

## 5. limitaions
- Only one pipeline studied: The study focuses on ane AI pipeline ,so the
finding mau not apply to all AI systems
- Risk levels are qualitative: The risk level are based on judgment and hve not yet been tested with real data.
- Monitoring not implemented: The monitoring system has been designed but not yet been fully built and tested.
---

## 6. conclusion
This audit found  taht out of 8 nodes in production LagGraph pipeline, human reviewers have diresct visibility into only 2 nodes representing 25% oversight coverage. This means that when a human clicks "Approve"  they can see the final research output but may not clearly see how the AI selected souces, made decisons, or reached sources, confidence levels, and risks warnings, while also allowing the human to request changs or provide specific feedback instead of only approving or rejecting the report.
---

## 7. References
Chan et al. (2024) - Visibility into AI Agents
METR(2025) - Measuring AI Ability to complete LOng Taks
Greenblatt et al.(2023) - AI Control
---