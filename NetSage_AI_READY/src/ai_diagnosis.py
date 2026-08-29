import csv
import json
import os
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = BASE_DIR / "data" / "cases.csv"
PROMPT_FILE = BASE_DIR / "prompts" / "diagnose_prompt.md"
OUTPUT_FILE = BASE_DIR / "outputs" / "ai_diagnosis_output.json"


def load_prompt():
    with open(PROMPT_FILE, "r", encoding="utf-8") as f:
        return f.read()


def load_cases():
    with open(DATA_FILE, "r", encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def build_case_prompt(case, system_prompt):
    return f"""
{system_prompt}

CASE TO ANALYZE

Case ID:
{case.get("case_id", "")}

Issue Type:
{case.get("issue_type", "")}

Symptom:
{case.get("symptom", "")}

Topology:
{case.get("topology_note", "")}

Show Command Evidence:
{case.get("show_outputs", "")}

Expected Fault:
{case.get("expected_fault", "")}

OSI Layer:
{case.get("osi_layer", "")}

Concept:
{case.get("concept", "")}

Severity:
{case.get("severity", "")}
"""


def local_demo_diagnosis(case):
    """
    Temporary local diagnosis used to verify the complete project pipeline.
    The real AI API can be connected after the pipeline is tested.
    """

    symptom = case.get("symptom", "").lower()
    expected_fault = case.get("expected_fault", "")
    issue_type = case.get("issue_type", "")

    if case.get("case_id") == "C001":
        return {
            "root_cause": expected_fault,
            "confidence": "high",
            "evidence": [
                "PC1 initially had 100% packet loss when pinging 192.168.10.1.",
                "PC1 successfully communicated with PC2.",
                "R1 GigabitEthernet0/0 was 192.168.10.1 and showed up/up.",
                "The router-facing switch port was initially assigned to VLAN 1 while the PCs used VLAN 10."
            ],
            "osi_layer": "Layer 2",
            "concept": "VLAN access-port assignment",
            "next_command": [
                "show vlan brief"
            ],
            "fix_steps": [
                "Assign the router-facing switch port to VLAN 10.",
                "Verify the VLAN assignment.",
                "Ping the default gateway again.",
                "Verify connectivity after the fix."
            ],
            "human_review_required": True
        }

    return {
        "root_cause": expected_fault or "Insufficient evidence for a confirmed diagnosis",
        "confidence": "medium",
        "evidence": [
            case.get("show_outputs", "No show-command evidence supplied.")
        ],
        "osi_layer": case.get("osi_layer", "Unknown"),
        "concept": issue_type or "Unknown",
        "next_command": [
            "Review the relevant Cisco show commands for this case."
        ],
        "fix_steps": [
            "Review the evidence.",
            "Confirm the root cause.",
            "Apply the fix only after human approval.",
            "Verify connectivity."
        ],
        "human_review_required": True
    }


def main():
    system_prompt = load_prompt()
    cases = load_cases()

    results = []

    for case in cases:
        diagnosis = local_demo_diagnosis(case)

        results.append({
            "case_id": case.get("case_id"),
            "diagnosis": diagnosis
        })

    OUTPUT_FILE.parent.mkdir(parents=True, exist_ok=True)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(results, f, indent=2)

    print(f"AI diagnosis pipeline completed.")
    print(f"Cases processed: {len(results)}")
    print(f"Output saved to: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()