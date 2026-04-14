# Phish-Tank-Analyzer

## Overview
Phish-Tank-Analyzer is a dedicated tool for dissecting suspected phishing emails. By parsing standard `.eml` headers and bodies cleanly via Python, it organizes metadata so a connected AI can accurately categorize its "sophistication level" (Low/Commodity vs. High/Spear-phishing) based on NLP (Natural Language Processing) analysis of the body text and header anomalies.

## Tech Stack
*   **Python 3.x**: Parsing libraries (`email.policy`) and JSON structuring.
*   **AI (NotebookLM/Claude)**: Lexical evaluation and IoC extraction.

## Installation
1.  Navigate to the `Phish-Tank-Analyzer` directory.
2.  Run the script: `python3 phish_analyzer.py sample_email.eml`

## AI-Augmented Development
This project represents a modern, AI-integrated approach to security engineering. Artificial Intelligence was leveraged as a force multiplier throughout the software development lifecycle to engineer an advanced artifact extraction and evaluation pipeline:

*   **Logic Refactoring & Extraction Engine**: Used **Claude Code** to seamlessly traverse the edge-cases inherent to Python's standard `email` library. Discarding the tediousness of managing multipart MIME permutations, the AI rapidly structured the raw `.eml` headers and bodies into clean dictionary objects for down-stream processing.
*   **Threat Intelligence Integration**: Loaded **NotebookLM** with modern Threat Intelligence feeds detailing Business Email Compromise (BEC). Using RAG queries, we engineered the LLM prompting to discern High-Target Spear-Phishing (e.g., lookalike domains) from standard generic spray-and-pray attacks.
*   **Human Orchestration**: The AI was directed to not just analyze text, but explicitly extract Indicators of Compromise (IOCs). I enforced the prompt constraints ensuring the Agent reliably delivers structured "Recommended Actions" directly applicable to a SOC Analyst.
