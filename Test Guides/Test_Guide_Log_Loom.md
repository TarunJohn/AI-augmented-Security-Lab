# Test Guide: Log-Loom

This guide explains how to test Log-Loom robustly.

## Lab Environment Readiness
You can use **VM-1** as the SIEM/Log Aggregation node where Log-Loom runs, while **VM-2** through **VM-5** act as the infrastructure targets.
**CRITICAL REQUIREMENT:** You must explicitly export your Gemini Pro API key before running the script so it can communicate with the backend LLM.
`export GEMINI_API_KEY="your-api-key"`

## Testing Steps
1.  **Install Dependencies**: Install the required `google-genai` library: `pip install google-genai`.
2.  **Basic Test**: Run `python3 log_loom.py sample_auth.log`. Note the actual, dynamically generated AI playbook responding to the mock IPs in the sample file. It should give you literal `iptables` or `ufw` block commands. 
3.  **Live VM Testing**:
    *   Find the live auth logs on VM-1 (typically `/var/log/auth.log` on Debian/Ubuntu or `/var/log/secure` on RHEL/CentOS).
    *   From **VM-2**, purposefully generate failed logins to VM-1 (e.g., `ssh nonexistentuser@<VM-1-IP>`).
    *   Run Log-Loom against the live log: `sudo python3 log_loom.py /var/log/auth.log`.
    *   Since it dynamically queries the LLM, the output playbook will now specifically mention the IP of your VM-2 attacker. Run the commanded `iptables` remediation snippet provided directly by the AI to block the VM-2 attacker in real-time.
