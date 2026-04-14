# Portfolio Master Guide: AI-Augmented Security Engineering

## Executive Summary
This portfolio consists of 4 distinct, highly-functional, agentic projects designed to demonstrate proficiency in cybersecurity engineering augmented by Artificial Intelligence APIs. These are not simulations. These scripts actively query operating systems, parse live logs, process real emails, and hook directly into OpenAI endpoints to perform Level-1 and Level-2 Security Operations Center (SOC) functionality autonomously.

By leveraging tools like Claude Code (for agentic script refinement and optimization) and NotebookLM (for RAG-based integration and logic research), I was able to build an automated architecture that rapidly detects and remediates threats.

**Note:** All Python integrations natively request a `GEMINI_API_KEY` from the environment to successfully bridge the gap between hard system configurations and dynamic AI analysis.

## The Core Application Suite

### 1. Log-Loom
*   **Domain**: Incident Response & SIEM triage.
*   **Core Concept**: Actively extracts and parses live Linux authentication logs (`auth.log`/`secure`) using complex Regex to isolate anomalies. It streams this payload to Gemini Pro to generate actionable, dynamic Incident Response playbooks with syntax (like `iptables` rules) uniquely targeted at the attacking IP.
*   **Skills Demonstrated**: Regex engineering, Linux logging architectures, LLM API integration.

### 2. Cloud-Guard-Auditor
*   **Domain**: Cloud Configuration & Compliance Auditing.
*   **Core Concept**: Actively audits a live Linux system state by securely checking privileged configurations (`sshd_config`, inactive password lockouts, etc.). The raw data JSON is shipped to an AI evaluator, which replies with a raw, fully functional bash script explicitly designed to patch the vulnerabilities it just discovered.
*   **Skills Demonstrated**: OS-level auditing routines, Automated patching loops, prompt engineering for raw code generation.

### 3. Phish-Tank-Analyzer
*   **Domain**: Email Security & IOC Triage.
*   **Core Concept**: Parses authentic, raw `.eml` files using standard python libraries. It transmits the isolated header properties and body text payload directly to Gemini Pro serving as a Malware Analyst. The result is real-time sentiment analysis, IoC extraction (malicious IPs/domains), and threat categorization.
*   **Skills Demonstrated**: `email` library handling, MIME processing, NLP text categorization.

### 4. Hydra-Healer
*   **Domain**: Endpoint Detection and Response (EDR).
*   **Core Concept**: An authentic automated surveillance agent using `psutil` to actively poll host system processes. Upon detecting anomalous CPU spikes (common in cryptominers), it pulls that program's full command-line arguments, queries the AI for heuristic zero-day behavioral evaluation, and executes a literal `os.kill()` system call to terminate the threat if deemed malicious. 
*   **Skills Demonstrated**: System process orchestration, EDR pipeline logic, process memory/state analysis.

---

## The Homelab Testing Methodology
Security tools must be proven dynamically. Each project is accompanied by a `Test_Guide_*.md` document. These guides provide reproducible instructions for executing these automated scripts on live machines or within a 5-6 VM homelab array.

---

## ⚠️ AI & Execution Disclaimer
**DO NOT RUN THESE SCRIPTS ON YOUR PERSONAL OR HOME MACHINE.** 
This portfolio features live, AI-augmented security agents capable of initiating `os.kill` commands and auto-generating root-level bash remediations. Running these tools outside of a strictly snapshotted Virtual Machine environment may result in severe system instability or data loss. For comprehensive safety guidelines, please review the [AI_DISCLAIMER.md](AI_DISCLAIMER.md) document.
