# 🌐 NetSage AI

## AI-Assisted Network Troubleshooting with Human Review

NetSage AI is an AI-assisted network troubleshooting system designed to help identify and diagnose common Cisco-style network problems using symptoms, topology information, and show-command evidence.

The system combines rule-based network analysis with AI-assisted diagnosis and requires human review before accepting a recommended fix.

---

## 🎯 Problem Statement

Network troubleshooting often requires analyzing multiple pieces of information such as device configuration, connectivity symptoms, topology, and command outputs.

NetSage AI aims to make this process faster and more structured by analyzing troubleshooting cases, identifying possible root causes, providing evidence, and suggesting the next troubleshooting step.

---

## 🚀 Objectives

- Analyze Cisco-style network troubleshooting cases.
- Identify possible network faults from available evidence.
- Provide AI-assisted root-cause diagnosis.
- Recommend suitable next troubleshooting commands.
- Suggest corrective actions.
- Include mandatory human review before accepting an AI recommendation.
- Demonstrate troubleshooting using Cisco Packet Tracer.
- Provide a Streamlit-based dashboard for case analysis and results.

---

## 🧠 System Workflow

```text
Network Troubleshooting Case
            ↓
      Rule Checker
            ↓
      AI Diagnosis
            ↓
   Evidence & Recommendation
            ↓
       Human Review
            ↓
   Accepted / Edited / Rejected
            ↓
      Dashboard Results

📊 Test Cases

The project contains 30 network troubleshooting cases covering:

VLAN
Trunking
Gateway
DHCP
DNS
Routing
OSPF
ACL
NAT / PAT
Wireless
Interface
Subnet Mask
Duplicate IP
Port Security
🛠️ Technologies Used
Python
Pandas
Streamlit
JSON
CSV
Cisco Packet Tracer
AI-assisted diagnosis
📁 Project Structure
NetSage-AI/
│
├── data/
│   └── cases.csv
│
├── src/
│   ├── rule_checker.py
│   ├── ai_diagnosis.py
│   └── human_review.py
│
├── outputs/
│   └── ai_diagnosis_output.json
│
├── logs/
│   └── human_review.csv
│
├── dashboard/
│   └── dashboard.py
│
└── README.md
🔍 Demonstration Case – C001

C001 demonstrates a VLAN troubleshooting scenario using Cisco Packet Tracer.

PC1 could communicate with PC2 but could not reach its default gateway.

Investigation showed that the router-facing switch port was assigned to the wrong VLAN.

After correcting the VLAN configuration:

Before Fix:
PC1 → Gateway = 100% packet loss

After Fix:
PC1 → Gateway = 0% packet loss

The case was then processed through the NetSage AI workflow and reviewed by a human.

▶️ How to Run
1. Run the rule checker
python src/rule_checker.py data/cases.csv
2. Run AI diagnosis
python src/ai_diagnosis.py
3. Run human review
python src/human_review.py
4. Start the Streamlit dashboard
python -m streamlit run dashboard/dashboard.py

The dashboard can then be opened in the browser using the local Streamlit URL.

👤 Human Review

Human review is a mandatory part of the system.

Each AI recommendation can be:

Accepted
Edited
Rejected

This ensures that AI recommendations are reviewed before a troubleshooting fix is accepted.
