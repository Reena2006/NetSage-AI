import json
from pathlib import Path

import pandas as pd
import streamlit as st


# --------------------------------------------------
# PROJECT PATHS
# --------------------------------------------------

ROOT = Path(__file__).resolve().parent.parent

CASES_FILE = ROOT / "data" / "cases.csv"
REVIEW_FILE = ROOT / "logs" / "human_review.csv"
AI_FILE = ROOT / "outputs" / "ai_diagnosis_output.json"


# --------------------------------------------------
# PAGE SETTINGS
# --------------------------------------------------

st.set_page_config(
    page_title="NetSage AI",
    page_icon="🌐",
    layout="wide"
)


# --------------------------------------------------
# TITLE
# --------------------------------------------------

st.title("🌐 NetSage AI")
st.subheader("AI-Assisted Network Troubleshooting with Human Review")

st.write(
    "NetSage AI analyzes Cisco-style troubleshooting cases, "
    "provides evidence-based recommendations, and requires "
    "human review before accepting a fix."
)


# --------------------------------------------------
# LOAD CASE DATA
# --------------------------------------------------

try:
    cases = pd.read_csv(
        CASES_FILE,
        encoding="utf-8",
        on_bad_lines="skip"
    )
except Exception as e:
    st.error(f"Could not load cases.csv: {e}")
    cases = pd.DataFrame()


# --------------------------------------------------
# LOAD HUMAN REVIEW DATA
# --------------------------------------------------

try:
    reviews = pd.read_csv(
        REVIEW_FILE,
        encoding="utf-8",
        on_bad_lines="skip"
    )
except Exception:
    reviews = pd.DataFrame()


# --------------------------------------------------
# LOAD AI DIAGNOSIS DATA
# --------------------------------------------------

try:
    with open(AI_FILE, "r", encoding="utf-8") as f:
        ai_results = json.load(f)
except Exception:
    ai_results = []


# --------------------------------------------------
# SUMMARY METRICS
# --------------------------------------------------

total_cases = len(cases)

if "issue_type" in cases.columns:
    issue_types = cases["issue_type"].value_counts()
else:
    issue_types = pd.Series(dtype="int64")

if "severity" in cases.columns:
    severity_counts = cases["severity"].value_counts()
else:
    severity_counts = pd.Series(dtype="int64")


if not reviews.empty and "ai_status" in reviews.columns:
    accepted = int((reviews["ai_status"] == "Accepted").sum())
    edited = int((reviews["ai_status"] == "Edited").sum())
    rejected = int((reviews["ai_status"] == "Rejected").sum())
else:
    accepted = 0
    edited = 0
    rejected = 0

# --------------------------------------------------
# DASHBOARD METRICS
# --------------------------------------------------

st.markdown("## Project Summary")

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Cases",
    total_cases
)

col2.metric(
    "AI Diagnoses",
    len(ai_results)
)

col3.metric(
    "Accepted",
    accepted
)

col4.metric(
    "Edited / Rejected",
    edited + rejected
)


# --------------------------------------------------
# ISSUE TYPES
# --------------------------------------------------

st.markdown("## Issue Types")

if not issue_types.empty:
    st.bar_chart(issue_types)
else:
    st.info("No issue type data available.")


# --------------------------------------------------
# SEVERITY
# --------------------------------------------------

st.markdown("## Severity")

if not severity_counts.empty:
    st.bar_chart(severity_counts)
else:
    st.info("No severity data available.")


# --------------------------------------------------
# HUMAN REVIEW
# --------------------------------------------------

st.markdown("## Human Review")

if not reviews.empty:
    st.dataframe(
        reviews,
        use_container_width=True
    )
else:
    st.info("No human review records available.")


# --------------------------------------------------
# CASE EXPLORER
# --------------------------------------------------

st.markdown("## Case Explorer")

if not cases.empty and "case_id" in cases.columns:

    selected_case = st.selectbox(
        "Select a troubleshooting case",
        cases["case_id"].tolist()
    )

    case = cases[
        cases["case_id"] == selected_case
    ].iloc[0]

    st.markdown(f"### Case {selected_case}")

    if "issue_type" in case:
        st.write("**Issue Type:**", case["issue_type"])

    if "severity" in case:
        st.write("**Severity:**", case["severity"])

    if "symptom" in case:
        st.write("**Symptom:**")
        st.info(str(case["symptom"]))

    if "topology_note" in case:
        st.write("**Topology:**")
        st.write(str(case["topology_note"]))

    if "show_outputs" in case:
        st.write("**Show Command Evidence:**")
        st.code(str(case["show_outputs"]))

    if "expected_fault" in case:
        st.write("**Expected Fault:**")
        st.warning(str(case["expected_fault"]))

    if "osi_layer" in case:
        st.write("**OSI Layer:**", case["osi_layer"])

    if "concept" in case:
        st.write("**Concept:**", case["concept"])


# --------------------------------------------------
# C001 DEMO
# --------------------------------------------------

st.markdown("## C001 Demonstration")

st.write(
    "C001 demonstrates a VLAN troubleshooting scenario "
    "where PC1 initially could not reach its default gateway."
)

demo_col1, demo_col2 = st.columns(2)

with demo_col1:
    st.error("Initial result: PC1 → Gateway = 100% packet loss")

with demo_col2:
    st.success("After fix: PC1 → Gateway = 0% packet loss")


st.markdown("---")

st.success(
    "Human review is mandatory before accepting any AI-recommended fix."
)

st.caption(
    "NetSage AI — Cisco-style Applied AI + Network Troubleshooting"
)