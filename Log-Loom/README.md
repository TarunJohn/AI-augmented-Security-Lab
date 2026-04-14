# Log-Loom

## Overview
Log-Loom is an ELK-lite, localized log parser that identifies security anomalies (such as brute force attacks) in Linux logs and dynamically leverages an AI integration to draft tailored Incident Response (IR) playbooks based on those specific threats.

## Tech Stack
*   **Python 3.x**: Regex text processing and log parsing logic.
*   **Linux Logging**: Understanding standard `auth.log` formats.
*   **AI (NotebookLM/Claude)**: For contextual log analysis and response generation.

## Installation
1.  Navigate into the `Log-Loom` directory.
2.  Run the parser against the provided sample log: `python3 log_loom.py sample_auth.log`

## AI-Augmented Development
This project represents a modern, AI-integrated approach to security engineering. Artificial Intelligence was leveraged as a force multiplier throughout the software development lifecycle to achieve robust threat detection and mitigation faster than traditional methods:

*   **Log Generation & Regex Architecture**: **Claude Code** was directed to analyze standard Linux log formats and synthesize the comprehensive Python `re` constructs needed to defensively parse `sshd` and `syslog` artifacts.
*   **Playbook Engineering**: **NotebookLM** was loaded with authoritative SANS Incident Response procedures. Through targeted RAG queries, we engineered the prompts ensuring the AI output strictly aligns with industry-standard triage phrasing.
*   **Human Orchestration**: As the Architect, I deliberately segregated the AI playbook logic into modular functions, ensuring reliable unit testing and facilitating future integration with live SOAR platforms.
