# NetSage AI

## Applied AI + Network Troubleshooting with Human Review

NetSage AI is an AI-assisted troubleshooting helper for Cisco-style Packet Tracer network labs.

The system analyzes network symptoms, topology information, and show-command evidence to suggest:

- Likely root cause
- Confidence level
- Evidence supporting the diagnosis
- OSI layer
- Networking concept
- Next Cisco command to run
- Recommended fix steps

Every AI diagnosis requires human review before a fix is accepted.

---

## Problem Statement

Junior network engineers may know individual Cisco commands but can struggle to connect a network symptom to the actual root cause.

For example, when a PC receives an IP address but cannot reach a server, the fault could involve:

- VLAN configuration
- Default gateway
- DHCP
- DNS
- Routing
- ACL
- NAT
- Wireless configuration

NetSage AI helps connect the observed symptom and command evidence to a structured troubleshooting recommendation.

---

## Project Objectives

1. Build a dataset of at least 30 network troubleshooting cases.
2. Cover common Cisco networking faults.
3. Use evidence-based AI diagnosis.
4. Provide deterministic rule-based checks for common configuration mistakes.
5. Require human review for every AI diagnosis.
6. Record accepted, edited, and rejected AI recommendations.
7. Provide a dashboard showing troubleshooting patterns and review results.
8. Demonstrate the complete troubleshooting workflow using Packet Tracer.

---

## Project Structure

```text
NetSage_AI_READY/
│
├── data/
│   └── cases.csv
│
├── src/
│   ├── rule_checker.py
│   ├── ai_diagnosis.py
│   └── human_review.py
│
├── prompts/
│   └── diagnose_prompt.md
│
├── dashboard/
│   └── dashboard.py
│
├── logs/
│   └── human_review.csv
│
├── packet_tracer/
│   └── C001_VLAN_Gateway_Troubleshooting.pkt
│
├── outputs/
│   ├── ai_diagnosis_output.json
│   └── rule_checker_output.json
│
├── README.md
├── requirements.txt
└── .env.example