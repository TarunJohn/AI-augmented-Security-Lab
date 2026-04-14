# Cloud-Guard-Auditor

## Overview
Cloud-Guard-Auditor is a hybrid shell and Python tool designed to automate compliance checks. Originally built to audit cloud instances (like AWS EC2/Azure VMs) against CIS (Center for Internet Security) benchmarks, it gathers OS-level configuration states and uses an AI remediation engine to construct custom shell scripts that will automatically patch the vulnerabilities found.

## Tech Stack
*   **Bash scripting**: For lightweight, dependent-free system state gathering.
*   **Python 3.x**: Parsing data and managing the AI logic.
*   **AI (NotebookLM/Claude)**: Remediation script generation.

## Installation
1.  Navigate to the `Cloud-Guard-Auditor` directory.
2.  Make the shell script executable: `chmod +x audit_runner.sh`
3.  Execute the audit: `./audit_runner.sh`

## AI-Augmented Development
This project represents a modern, AI-integrated approach to security engineering. Artificial Intelligence was leveraged as a force multiplier throughout the software development lifecycle to engineer robust compliance tooling:

*   **Architecture & IPC Modeling**: **Claude Code** was instrumental in designing the Inter-Process Communication (IPC). The AI guided the architectural decision to utilize lightweight Bash for high-speed OS querying, structuring the payload into standard `json`, and piping it to a Python-based evaluation engine.
*   **RAG Compliance Engineering**: Loaded **NotebookLM** with Center for Internet Security (CIS) Benchmark PDFs for Ubuntu 22.04 and CentOS. Through detailed RAG queries, we verified that the remediation operations output by the logic engine aligned perfectly with strict auditor expectations.
*   **Human Orchestration**: Driven by the Architect's directive, the AI's standard conversational outputs were strictly constrained. The parsing engine requires raw JSON and the remediation agent emits exclusively pure bash instructions, enforcing strict machine-to-machine modularity and security.
