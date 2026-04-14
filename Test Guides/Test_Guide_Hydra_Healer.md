# Test Guide: Hydra-Healer

This guide explains how to test Hydra-Healer across your 5-VM home lab environment.

## Lab Environment Readiness
*   **VM-5** will act as the "infected" node.

**CRITICAL REQUIREMENT:** You must explicitly export your Gemini Pro API key before running the script so it can communicate with the backend LLM.
`export GEMINI_API_KEY="your-api-key"`

## Testing Steps
1.  **Install Dependencies**: Push the `Hydra-Healer` directory to **VM-5**. Run `pip install psutil google-genai`.
2.  **Understand the Live Monitoring**: This agent uses *actual* OS hooks via `psutil` to read every running process on VM-5. It watches for a CPU spike. 
3.  **Execute the Simulated Malware**:
    *   Open one terminal on VM-5 and execute `bash suspicious_process_sim.sh`. This uses a `while true` loop and deliberately sets a process name parameter designed to look like a cryptominer (`./xmrig -o stratum+tcp...`).
    *   Open a second terminal on VM-5 and execute `sudo python3 hydra_healer.py`. (Sudo is often required to pull full `cmdline` args and send `SIGKILL` to other users' processes).
4.  **Observe the EDR Action**:
    *   The Python script will catch the CPU spike live.
    *   It bundles the process metadata and invokes Gemini Pro dynamically.
    *   Gemini Pro's underlying logic will recognize the `stratum+tcp` arguments typical of illegal cryptominers, flag it as `MALICIOUS`, and instruct `hydra_healer.py` to trigger.
    *   The Python script will execute a literal `os.kill()` command, instantly killing the bash loop in your other terminal window.
