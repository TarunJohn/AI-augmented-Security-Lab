# Development Log: Phish-Tank-Analyzer

## Version History & Agentic Synthesis

### v1.0.0 - Initial Build & Core Architecture
**Date**: Q2 2026
**Lead**: Principal Security Architect & Project Documentation Lead

#### Feature: EML Artifact Parsing Pipeline
* **Security Rationale**: Security personnel need to extract payloads, URLs, and sender metadata rapidly without directly opening potentially malicious artifacts. An automated text extractor bypasses standard UI renders, lowering accidental execution risk.
* **AI Tooling**: **Claude Code** was utilized to build the foundational parsing engine via Python's standard `email.policy` module to securely dissect complex multipart MIME structures into clean metadata strings.
* **Human Orchestration**: Supervised the extraction logic, explicitly mandating the exclusion of HTML rendering or automated URL resolution to prevent server-side request forgery (SSRF) or inadvertent beacon triggers during the initial triage phase.

#### Feature: NLP Heuristic Threat Evaluator (`Gemini Pro`)
* **Security Rationale**: Analysts spend excessive time reading emails to determine the "sophistication" of an attack. Passing the extracted textual body to a live LLM enables immediate behavioral categorization (e.g., urgency signaling, BEC patterns, domain spoofing).
* **AI Tooling**: **Gemini 2.5 Pro** serves as the live Heuristic Engine. Development involved **NotebookLM** loaded with extensive Business Email Compromise intelligence to inform the prompts on what IOCs to explicitly search for.
* **Human Orchestration**: Engineered the architectural prompt to assign the AI a specific persona ("Level-2 SOC Malware Analyst") to enforce analytical rigor. I designed the data pipeline to clearly segregate Metadata from Body Content, ensuring the AI consistently cross-references sender identity against the linguistic payload.

### v1.1.0 - Architectural Validation *(Remediated)*
**Date**: Q2 2026
**Lead**: Principal Security Architect / Senior Engineer

* **Security Audit Findings**: The Principal Security Architect identified an abstraction flaw: the parsing engine discards HTML payloads and file attachments by isolating only plain-text body content. Since modern phishing heavily utilizes HTML `href` obfuscation and malicious attachments, this creates an unacceptable blind spot yielding false negatives.
* **Remediation Status**: The engineering team successfully integrated the `BeautifulSoup` logic to extract and list embedded URLs from HTML payload blocks, and integrated `hashlib` to generate accurate MD5 hashes of any file attachments. These artifacts are now successfully piped to the LLM context, entirely resolving the blind spot in heuristic analysis.
