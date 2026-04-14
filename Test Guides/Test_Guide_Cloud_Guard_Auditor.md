# Test Guide: Cloud-Guard-Auditor

This guide explains how to test Cloud-Guard-Auditor dynamically in your environment.

## Lab Environment Readiness
You can designate **VM-2** as the target node for configuration auditing. The script queries live system states, so its behavior changes depending on how the VM is configured.

**CRITICAL REQUIREMENT:** You must export your Gemini Pro API key before running the script so it can communicate with the backend LLM.
`export GEMINI_API_KEY="your-api-key"`

## Testing Steps
1.  **Install Dependencies**: Install `pip install google-genai`.
2.  **Ensure Executable**: Run `chmod +x Cloud-Guard-Auditor/audit_runner.sh`.
3.  **Run the Audit**: Execute `sudo ./audit_runner.sh`. (Sudo is required because it reads protected files like `sshd_config`).
4.  **Observe AI Generation**: The script dumps real configurations to a `.json` file. The Python agent then pushes those failures to the LLM, returning a dynamically generated bash script (e.g. executing `useradd -D -f 30`) specifically designed to path your machine's failures.

## Full Pipeline Patching Test
1.  Temporarily weaken VM-2 by modifying `/etc/ssh/sshd_config` and setting `PermitRootLogin yes` and `X11Forwarding yes`. Restart SSH.
2.  Run `sudo ./audit_runner.sh | grep -v '\[\*\]' | grep -v '\-\-\-' > remediate.sh` (Pipe the raw AI output into a file).
3.  Execute the LLM-generated patch script: `sudo bash remediate.sh`.
4.  Run `./audit_runner.sh` one more time. The AI should determine that `remediate.sh` successfully patched the vulnerabilities and report "All scanned controls are compliant. No remediation necessary."
