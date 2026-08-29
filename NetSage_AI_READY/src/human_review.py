import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent.parent
REVIEW_FILE = BASE_DIR / "logs" / "human_review.csv"


def add_review(case_id, ai_diagnosis, status, correction, reviewer_note):
    """
    Record a human review of an AI diagnosis.

    status must be:
    Accepted
    Edited
    Rejected
    """

    valid_statuses = ["Accepted", "Edited", "Rejected"]

    if status not in valid_statuses:
        raise ValueError(
            "Status must be Accepted, Edited, or Rejected."
        )

    file_exists = REVIEW_FILE.exists()

    with open(
        REVIEW_FILE,
        "a",
        newline="",
        encoding="utf-8"
    ) as file:

        writer = csv.writer(file)

        if not file_exists:
            writer.writerow([
                "case_id",
                "ai_diagnosis",
                "status",
                "human_correction",
                "reviewer_note"
            ])

        writer.writerow([
            case_id,
            ai_diagnosis,
            status,
            correction,
            reviewer_note
        ])


def display_review_options():
    print()
    print("================================")
    print("       NETSAGE AI REVIEW")
    print("================================")
    print()
    print("1. Accepted")
    print("2. Edited")
    print("3. Rejected")
    print()
    print("Human review is mandatory.")
    print()


if __name__ == "__main__":

    display_review_options()

    case_id = "C001"

    ai_diagnosis = "Router-facing switch port was assigned to the wrong VLAN."

    status = "Accepted"

    correction = "No correction required."

    reviewer_note = (
        "Human reviewer confirmed the VLAN mismatch using Packet Tracer "
        "evidence. After assigning the router-facing port to VLAN 10, "
        "PC1 successfully pinged the gateway with 0% packet loss."
    )

    add_review(
        case_id,
        ai_diagnosis,
        status,
        correction,
        reviewer_note
    )

    print()
    print("C001 human review recorded.")
    print("Status:", status)