# AI Safety and Usage Disclaimer

## 1. AI-Generated Code Warning
The code, architectural blueprints, and workflows within this repository have been developed directly in collaboration with Agentic AI systems (including Claude Code, Google Gemini Pro, and NotebookLM). While the codebase has been subjected to logical review by a simulated "Principal Security Architect" persona, **this software is highly experimental**. 

AI language models can and do hallucinate syntax, logic paths, and remediation scripts. Do not implicitly trust the safety or functionality of these scripts without performing your own rigorous, line-by-line static analysis. 

## 2. Execution Peril: Do Not Run on Personal or Home Machines
This portfolio contains functional **Endpoint Detection and Response (EDR) kill paths, live system auditing tools, and raw bash script generation**.

* **Hydra-Healer** leverages `os.kill()` with `SIGKILL` capabilities and may inadvertently terminate critical operating system services (e.g., `systemd`, `explorer.exe`) if the AI heuristic hallucinates a false positive.
* **Cloud-Guard-Auditor** instructs an LLM to generate and potentially execute raw, `sudo`-level bash scripts designed to rewrite core configurations like `/etc/ssh/sshd_config`. 

**WARNING**: Executing these scripts on your personal host machine, a home network, or any production environment could result in catastrophic data loss, kernel panics, or locking yourself out of critical services.

## 3. Safe Execution Guidelines
If you intend to test these automated pipelines, you must:
1. Execute them **exclusively** within a sandboxed, snapshotted Virtual Machine (VM) array or ephemeral containerized environment (e.g., Docker, Proxmox, VMware ESXi).
2. Never supply a production AI API key with billing enabled without setting strict expenditure limitations.
3. Review the `Test Guides` provided for safe, localized simulation protocols over live execution.

By interacting with this repository, you acknowledge the inherent risks of autonomous security tooling and assume all liability for system damage or workflow disruptions.
