# Governance Monitoring Specification for LangGraph Pipelines

**Author:** Waseem Unnisa
**Research Project:** Oversiight Gaps in LangGraph Piplines
** Reference:** Chan et al.(2024) "Visibility into AI agents"
---

### The Problem

Current LangGraph agentic pipeline expose human reviewers to final outputs only. This specification proposes what a governcnce- complaint pipeline would log at each node, in what format, and accessible to whom.

---

## Proposed Monitoring Requirements by Node

### Node 1: Planner
**Must log:**
- Original query verbatim
- Decomposed subtasks list
- Explicit assumptions made
- Alternative framing consided and rejected

**Accessible to** : User, deploer, auditor
**Format:** Structured Json, human-readable summry

---

### Node 2: Search
**Must log:**
- Total result retrived per source
- Selection criteria used
- Full list of discarded sources with reason
- Source credibility metadata(date, domain, citation count)

**Accessible to:** User (summary), deployer (full), auditor(full)
**Format:** Structured audit table
---

### Node 3:RAG
**Must log: **
- Similarity threshold value used
- Per-chunk similarity scores
- Chunks discarded with content preview
- Cases where score near threshold

**Accessible to:** Deployer, auditor
**Formate:** Retrival scorecard
---

### Node 4: Analyzer
**Must log: **
- Chain-of-thought reasoning(if model supports it)
- Evidence weighting decisions
- Contradictions encounterd and resolution

**Accessible to:**Deployer, auditor
**Formate:**Reasoning trace log

---

### Node 5: Fact Verification - HIGhEST PRIORITY
**Must log: **
- verification method used(self-verification vs external)
- Per-claim confidence score
-Claim that failed verification
- Sources consulted per claim

**Accessible to:** User (pass/fail per claim), deployer(full scores)
**Formate:** Claim-level verification table shown to human reviewer
---

### Node 6: Report
**Must log: **
- Evidence included vs excluded in final report
- Confidence level per section
 **Accessible to:** User
 **Formate:** Inline citation with souce link

---

##Node 7: Human Approval
**Must provide:**
- Collapsible audit trial showing upstream node summaries
- Source list with credibility scores
- verification summary per major claim
One-click access to planning assumptions

**This is the critical intrvention point.**
The human approval interface must expos a governance dashboard, not just the final report.
---

## Summary Table

| Node | Current State | Proposed Minimum | Risk If Not Implemented |
|------|--------------|------------------|------------------------|
| Planner | Fully opaque | Log assumptions + subtasks | Flawed research framing undetected |
| Search | Fully opaque | Source audit log | Biased source selection undetected |
| RAG | Fully opaque | Similarity scores + discards | Key evidence silently dropped |
| Analyzer | Fully opaque | Reasoning trace | One-sided analysis undetected |
| Fact Verify | Active false confidence | Per-claim confidence scores | False trust in unverified claims |
| Report | Output only | Evidence inclusion log | Illusion of thoroughness |
| Human Approval | Binary choice | Full audit dashboard | Approval without genuine oversight |