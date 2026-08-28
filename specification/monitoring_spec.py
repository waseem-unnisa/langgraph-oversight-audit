import json

with open ("audit/audit_results/audit_log.json", "r") as f:
    data = json.load(f)

print(data["key_finding"])

def generate_governance_dashboard(data):
    print("Generating Governance Dashboard")
    print(f"OVERSIGHT COVERAGE: {data['visible_nodes']}/{data['total_nodes']} nodes({data['coverage_percent']}%)")
    print(f"CRITICAL NODES: {data['critical_nodes']}")
    
    print("Risk Warnings")
    for node in data['nodes']:
        print(f"Node:{node['node_name']} | Visible: {node['human_visible']} | Risk: {node['governance_risk_level']}")

    print("Governance Recommendations")
    print("Planning assumptions from Node 1")
    print("Sources used vs discarded from Node 2")
    print("Verifcation confidence scores form Node 5")
    print("Risk warnings for CRITICAL Nodes")

    print("\n INVISIBLE FIELDS PER NODES")
    for node in data['nodes']:
        if node['human_visible'] == False:
            print(f" {node['node_name']}: {node['invisible_fields']}")

generate_governance_dashboard(data)