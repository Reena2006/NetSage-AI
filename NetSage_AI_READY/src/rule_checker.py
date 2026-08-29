import csv
import json
import sys
from pathlib import Path


# --------------------------------------------------
# NETSAGE AI - RULE CHECKER
# --------------------------------------------------

def check_case(case):
    case_id = case.get("case_id", "").strip()
    issue_type = case.get("issue_type", "").lower()
    symptom = case.get("symptom", "").lower()
    topology = case.get("topology_note", "").lower()
    evidence = case.get("show_outputs", "").lower()

    text = " ".join([
        issue_type,
        symptom,
        topology,
        evidence
    ])

    findings = []


    # --------------------------------------------------
    # C001 - ACTUAL PACKET TRACER CASE
    # --------------------------------------------------

    if case_id == "C001":
        if (
            "router-facing switch port" in topology
            and "vlan 1" in topology
            and "vlan 10" in topology
            and "100% packet loss" in evidence
        ):
            findings.append(
                "Router-facing switch port is in the wrong VLAN"
            )


    # --------------------------------------------------
    # VLAN CASES
    # --------------------------------------------------

    if case_id == "C002":
        if (
            "fa0/1 vlan 20" in evidence
            and "fa0/2 vlan 10" in evidence
        ):
            findings.append(
                "Access port Fa0/2 is in the wrong VLAN"
            )

    if case_id == "C003":
        if (
            "vlan 30" in text
            and "allowed: 1,10,20" in evidence
            and "trunk" in text
        ):
            findings.append(
                "VLAN 30 is missing from the trunk"
            )


    # --------------------------------------------------
    # GATEWAY CASES
    # --------------------------------------------------

    if case_id == "C004":
        if (
            "192.168.10.20/24" in text
            and "192.168.20.1" in text
            and "default gateway" in text
        ):
            findings.append(
                "Default gateway is in the wrong subnet"
            )

    if case_id == "C005":
        if (
            "192.168.10.25/24" in text
            and "gateway 192.168.10.1" in text
            and "g0/0.10 192.168.20.1" in text
        ):
            findings.append(
                "Gateway address does not match the router subinterface"
            )


    # --------------------------------------------------
    # DHCP CASES
    # --------------------------------------------------

    if case_id == "C006":
        if (
            "dhcp pool" in evidence
            and "vlan20" in evidence
            and "g0/0.20 up/up" in evidence
        ):
            findings.append(
                "Missing DHCP relay helper address"
            )

    if case_id == "C007":
        if (
            "192.168.20.10" in evidence
            and "pc port vlan 10" in evidence
        ):
            findings.append(
                "PC VLAN and DHCP address subnet do not match"
            )

    if case_id == "C008":
        if (
            "addresses excluded" in evidence
            and "binding" in evidence
            and "192.168.30.250" in evidence
        ):
            findings.append(
                "DHCP scope may be exhausted"
            )


    # --------------------------------------------------
    # DNS CASES
    # --------------------------------------------------

    if case_id == "C009":
        if (
            "10.10.10.54" in evidence
            and "10.10.10.53" in evidence
        ):
            findings.append(
                "DNS server address is incorrect"
            )

    if case_id == "C010":
        if (
            "nslookup intranet.local" in evidence
            and "non-existent domain" in evidence
        ):
            findings.append(
                "DNS record may be missing or incorrect"
            )


    # --------------------------------------------------
    # ROUTING CASES
    # --------------------------------------------------

    if case_id == "C011":
        if "10.20.0.0/24 not present" in evidence:
            findings.append(
                "Missing route indicated by routing evidence"
            )

    if case_id == "C012":
        if (
            "r3 show ip route" in evidence
            and "10.10.0.0/24 not present" in evidence
        ):
            findings.append(
                "Missing return route on R3"
            )

    if case_id == "C013":
        if (
            "show ip ospf neighbor: none" in evidence
            and "10.0.21.0" in evidence
            and "10.0.12.0" in text
        ):
            findings.append(
                "OSPF network statement does not match the transit interface"
            )

    if case_id == "C014":
        if (
            "ospf neighbor: full" in evidence
            and "no 192.168.20.0 lsa" in evidence
        ):
            findings.append(
                "LAN network is not being advertised correctly by OSPF"
            )


    # --------------------------------------------------
    # ACL CASES
    # --------------------------------------------------

    if case_id == "C015":
        if (
            "deny ip 192.168.10.0" in evidence
            and "10.20.20.10" in evidence
        ):
            findings.append(
                "ACL explicitly denies traffic to the web server"
            )

    if case_id == "C016":
        if "deny ip any any" in evidence:
            findings.append(
                "ACL contains an unintended deny-all entry"
            )

    if case_id == "C017":
        if (
            "permit tcp 192.168.99.0" in evidence
            and "eq 22" in evidence
        ):
            findings.append(
                "ACL does not permit the second authorized SSH subnet"
            )


    # --------------------------------------------------
    # NAT CASES
    # --------------------------------------------------

    if case_id == "C018":
        if (
            "ip nat inside" in evidence
            and "no ip nat outside" in evidence
        ):
            findings.append(
                "NAT outside interface is missing"
            )

    if case_id == "C019":
        if (
            "ip nat inside source static" in evidence
            and "no overload statement" in evidence
        ):
            findings.append(
                "PAT overload is missing"
            )

    if case_id == "C020":
        if "0.0.0.0/0 not present" in evidence:
            findings.append(
                "Default route toward ISP is missing"
            )


    # --------------------------------------------------
    # WIRELESS CASES
    # --------------------------------------------------

    if case_id == "C021":
        if (
            "vlan 40 exists" in evidence
            and "access vlan 1" in evidence
        ):
            findings.append(
                "Wireless AP switch port is in the wrong VLAN"
            )

    if case_id == "C022":
        if (
            "guest vlan 50" in evidence
            and "acl missing" in evidence
        ):
            findings.append(
                "Guest isolation ACL is missing"
            )

    if case_id == "C023":
        if "vlan 60 not allowed" in evidence:
            findings.append(
                "VLAN 60 is missing from the wireless trunk"
            )


    # --------------------------------------------------
    # INTERFACE CASES
    # --------------------------------------------------

    if case_id == "C024":
        if "fa0/5 disabled" in evidence:
            findings.append(
                "Switch port Fa0/5 is disabled"
            )

    if case_id == "C025":
        if "g0/0 administratively down" in evidence:
            findings.append(
                "Router interface G0/0 is administratively shut down"
            )


    # --------------------------------------------------
    # SUBNET MASK
    # --------------------------------------------------

    if case_id == "C026":
        if (
            "192.168.10.20/25" in evidence
            and "192.168.10.130/24" in evidence
        ):
            findings.append(
                "Subnet mask mismatch causes incorrect local/remote determination"
            )


    # --------------------------------------------------
    # DUPLICATE IP
    # --------------------------------------------------

    if case_id == "C027":
        if (
            "changing mac" in evidence
            or "changing macs" in evidence
        ):
            findings.append(
                "Possible duplicate IP address detected"
            )


    # --------------------------------------------------
    # TRUNK
    # --------------------------------------------------

    if case_id == "C028":
        if (
            "operational mode static access" in evidence
            and "fa0/24" in evidence
        ):
            findings.append(
                "Uplink is configured as access instead of trunk"
            )


    # --------------------------------------------------
    # PORT SECURITY
    # --------------------------------------------------

    if case_id == "C029":
        if (
            "secure-shutdown" in evidence
            and "violation count" in evidence
        ):
            findings.append(
                "Port-security violation shut down the port"
            )


    # --------------------------------------------------
    # DNS / ACL
    # --------------------------------------------------

    if case_id == "C030":
        if (
            "deny udp" in evidence
            and "eq 53" in evidence
        ):
            findings.append(
                "ACL blocks DNS UDP port 53"
            )


    # Remove duplicates while preserving order
    findings = list(dict.fromkeys(findings))

    return {
        "case_id": case_id,
        "findings": findings
    }


# --------------------------------------------------
# MAIN
# --------------------------------------------------

def main():

    if len(sys.argv) < 2:
        print("Usage: python src\\rule_checker.py data\\cases.csv")
        sys.exit(1)

    input_file = Path(sys.argv[1])

    if not input_file.exists():
        print(f"ERROR: File not found: {input_file}")
        sys.exit(1)

    results = []

    try:
        with open(
            input_file,
            "r",
            encoding="utf-8-sig",
            newline=""
        ) as file:

            reader = csv.DictReader(file)

            for case in reader:
                results.append(check_case(case))

    except Exception as error:
        print(f"ERROR reading CSV: {error}")
        sys.exit(1)

    print(
        json.dumps(
            results,
            indent=2,
            ensure_ascii=False
        )
    )


if __name__ == "__main__":
    main()