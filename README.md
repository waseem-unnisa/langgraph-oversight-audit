# Oversight Gaps in LangGraph Agentic Pipelines: An Empirical Audit

**Research Question:** Current human-in-the-loop (HITL) designs in LangGraph 
agentic pipelines provide output transparency but not process transparency. 
What is the gap between what human reviewers can currently observe and what 
AI governance frameworks require for meaningful oversight?

**Status:** Active research | August 2026  
**Author:** Waseem Unnisa  
**Contact:** waseem.unisa2184@gmail.com

---

## Motivation

As AI agents are increasingly deployed for consequential tasks — research, 
analysis, decision support — the question of human oversight becomes critical. 
Most current agentic frameworks include a "human-in-the-loop" step. But what 
does the human actually see?

This project audits a production 8-node LangGraph research pipeline to answer 
that question empirically. The system was built by the author and deployed on 
Streamlit Cloud, making it an ideal case study: a real, functional agentic 
system that includes an explicit human approval node.

The audit is grounded in the governance framework proposed by Chan et al. (2024) 
in "Visibility into AI Agents," which defines what information different 
stakeholders require for meaningful oversight of AI agents.

---

## Core Finding (Preliminary)

Of 8 nodes in the pipeline, the human reviewer has direct visibility into 
**1 node's output** before making an approval decision. Nodes 1–5 — covering 
planning, source selection, retrieval, analysis, and fact verification — are 
entirely opaque to the human reviewer.

This means a human approves or rejects a final report with zero access to:
- The planning assumptions that structured the research
- Which sources were retrieved vs. discarded and why
- Retrieval similarity scores that determined what evidence was used
- Intermediate analytical reasoning
- Fact-verification confidence scores for individual claims

This is not a flaw in this specific system. It reflects the current default 
design pattern in LangGraph agentic pipelines.

---

## Methodology

1. **Node-by-node audit** of a production LangGraph pipeline, documenting 
   state data available vs. exposed at each node
2. **Gap taxonomy** mapping invisible state against stakeholder oversight 
   requirements from Chan et al. (2024)
3. **Risk analysis** identifying what governance failures are enabled by 
   each gap
4. **Monitoring specification** proposing what a governance-compliant 
   LangGraph pipeline would log, in what format, and accessible to whom

---

## Repository Structure
├── audit/
│ ├── node_audit.py # Logging wrapper instrumenting each node
│ └── audit_results/ # Structured output from audit runs
├── taxonomy/
│ └── gap_taxonomy.md # Node-by-node gap analysis and risk mapping
├── specification/
│ ├── monitoring_spec.py # Proposed governance-compliant logging implementation
│ └── monitoring_spec.md # Policy document version of the specification
└── report/
└── research_report.md # Full research write-up of the audit results and findings, including the gap taxonomy and risk mapping, and the monitoring specification.

---

## Key Reference

Chan, A., Ezell, C., Kaufmann, M., et al. (2024). Visibility into AI Agents. 
*Proceedings of the 2024 ACM Conference on Fairness, Accountability, and 
Transparency (FAccT '24)*. https://arxiv.org/abs/2401.13138

---

## Related Work

- METR (2025). Measuring AI Ability to Complete Long Tasks. 
  https://arxiv.org/abs/2503.14499
- Greenblatt et al. (2023). AI Control: Improving Safety Despite Intentional 
  Subversion. https://arxiv.org/abs/2312.06942

---
