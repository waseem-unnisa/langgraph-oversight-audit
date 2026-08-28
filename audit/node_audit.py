import json
from dataclasses import asdict, dataclass
from typing import List

@dataclass
class NodeAuditRecord:
    """
    Caputres complete state information at each node transition.
    Document what is available vs whi exposed to human reviwer."""

    node_name: str
    human_visible: bool
    invisible_fields: List[str]
    governance_risk_level: str
    governance_risk_note: str

node_1 = NodeAuditRecord(
    node_name="planner_1",
    human_visible=False,
    invisible_fields=[
        "query_decomposition_logic",
        "assuptions_made",
        "subtasks_rejected",
    ],
    governance_risk_level="HIGH",
    governance_risk_note="If the planner misunderstood the original query and planned for something slighty different which narrows the research question,every downstream node operates on a flawed foundation, the human only sees the final report and has no mechanism to detect that the research addressed a subtly different question than intended.",
)
node_2 = NodeAuditRecord(
    node_name="search_2",
    human_visible=False,
    invisible_fields=[
        "source_selection_criteria",
        "discarded_sources",
        "sources_ranking_scores",
    ],
    governance_risk_level="CRITICAL",
    governance_risk_note="This search node retrives 25 results from tavily and ArXiv but exposes none of them to the human reviewer only the 5 selected for down stream procesing are used .The selection criteria are opaque: the human cannot determine whether discard results were irrelevant or whether they contained contradictory evidence that would have changed the conclusion, an agent may produce a confident, well structured report that excludes the most important counter-evidence."
)

node_3 = NodeAuditRecord(
    node_name="rag_3",
    human_visible=False,
    invisible_fields=[
        "chunk_selected_vs_dropped",
        "emdedding_similarity_scores",
        "retrival_thershold_used",
    ],
    governance_risk_level="HIGH",
    governance_risk_note="The RAG node silently discards chunks that fall below an arbitaray similarity threshold, retraining only content sufficiently close to the query.The human reveiwer has no mechanism to audit which chunks were rejected or why. A highly relevant chunk may receive a low similarity score due to vocabulary mismatch  discussing the topic using different terminology or approaching it indirectly and is dropped before the analyzer ever process it. Because the retrival thershold is invisible ad inchallengeable, the human approves a report whose evidence base was  quietly narrowed by an automated scoring function they never saw."
) 

node_4 = NodeAuditRecord(
    node_name="analyzer_4",
    human_visible=False,
    invisible_fields=[
        "intermediate_resoning_steps",
        "evidance_slected_vs_dropped",
    ],
    governance_risk_level="HIGH",
    governance_risk_note="The analyzer's resaoning is hidden, so reviewers cannot see which evidens was prioritized or ignored. This can lead to one-sided cnclusions or overlooked contradictions that are diffcult for human to detect."
)

node_5 = NodeAuditRecord(
    node_name="Fact_verification_5",
    human_visible=False,
    invisible_fields=[
        "verifiaction_method_used",
        "confidence_score_per_claim"
        "verification_scores",
        "claims_that_failed_verification_",
    ],
    governance_risk_level="CRITICAL",
    governance_risk_note="The fact verification node labels information as 'verified', and presents them to the human reviewer. The reviewer cannot see how the verification was performed, whether claims were checked against the agent's own training data, or which claims failed verification. This creates false confidence and can lead the reviewer to approve information that may be inaccurate or misleading."
)

node_6 = NodeAuditRecord(
    node_name="report_6",
    human_visible=True,
    invisible_fields=[
        "evidence_included_vs_excluded",
        "narrative_framing_decisions",
        "conclusion_reached_before_writing",   
    ],
    governance_risk_level="MEDIUM",
    governance_risk_note="The report node generates a structured , well formated final report, but the human cannot see how the information and evidence were selected. This can make a well written report appear trustworthy even when its conslusions are based on incomplete or baised evidence."
)

node_7 = NodeAuditRecord(
    node_name="human_approval_7",
    human_visible=True,
    invisible_fields=[
        "all_updtream_resoning",
        "sources_selection_logic",
        "retieva;_scores",
        "verification_confidence",
        "planning_assumptions",   
    ],
    governance_risk_level="CRITICAL",
    governance_risk_note="In human approval node the human reviewer mainly sees the final report and an approve/reject option, while the earlier reasoning remains hidden, this can lead to approval based on the appearance of the report rather than a full understand of how its conclusion were reached."
)
node_8 = NodeAuditRecord(
    node_name="pdf_export_8",
    human_visible=False,
    invisible_fields=[
        "no_new_hidden_fields"
    ],
    governance_risk_level="LOW",
    governance_risk_note="PDF export produces a downloadable version of the approved report. No new governance risk introduced at this stage — approval decision was already made at node 7."
)

all_nodes = [node_1, node_2, node_3, node_4, 
             node_5, node_6, node_7, node_8]
total_nodes = len(all_nodes)
visible_nodes = len([n for n in all_nodes if n.human_visible == True])
coverage_percent = (visible_nodes / total_nodes) * 100
print(f"Oversight coverage:{visible_nodes}/{total_nodes} nodes({coverage_percent:.1f}%)")

critical_nodes = len(
    [n for n in all_nodes if n.governance_risk_level == "CRITICAL"]
)
print(f"{critical_nodes} nodes are marked as 'CRITICAL'")

report ={
    "total_nodes": total_nodes,
    "visible_nodes": visible_nodes,
    "coverage_percent": coverage_percent,
    "critical_nodes": critical_nodes,
    "key_finding": "Human reviewers have direct visibility into 2 of 8 nodes. 3 nodes carry CRITICAL governance risk",
    "nodes": [asdict(n) for n in all_nodes]
}

with open("audit/audit_results/audit_log.json", "w") as f:
    json.dump(report, f, indent=2)
print("Audit report saved to audit/audit_results/audit_log.json")