# Test Guide: Phish-Tank-Analyzer

This guide explains how to test the Phish-Tank-Analyzer robustly in a real-world scenario.

## Lab Environment Readiness
You can use **VM-1 (Management Box)** or any VM that has Python installed.

**CRITICAL REQUIREMENT:** You must explicitly export your Gemini Pro API key before running the script so it can communicate with the backend LLM.
`export GEMINI_API_KEY="your-api-key"`

## Testing Steps
1.  **Deploy code**: Copy `Phish-Tank-Analyzer` directly to the VM. Ensure dependencies are satisfied (`pip install google-genai`).
2.  **Run the Analyzer**: Execute `python3 phish_analyzer.py sample_email.eml`.
3.  **Validate the Live AI Response**: The script parses the raw header components and dynamically queries Gemini Pro for an IoC (Indicator of Compromise) extraction context. It will uniquely point out the spoofed domain `c0mpany.local` that it inferred from language logic.
4.  **Extrapolate to Real Scenarios**:
    *   Find a real spam/phishing email in your personal inbox, download it as a raw `.eml` file, and drop it into the folder. 
    *   Run `python3 phish_analyzer.py super_sus_email.eml`. 
    *   Watch the AI act as a Level 1 SOC Analyst, extracting URLs, domains, and text sentiment in real-time.
