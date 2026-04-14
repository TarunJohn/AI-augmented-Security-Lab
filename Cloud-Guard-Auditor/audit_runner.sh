#!/usr/bin/env bash
# [ROLE: DEV] [STATUS: APPROVED]
# Cloud-Guard-Auditor: Baseline Scanner
# Genuinely queries the local Linux system for compliance states
# Must be run with privileges for some checks.

echo "[*] Polling local system configurations..."

# Initialize JSON output format
echo "{" > real_audit_results.json

# Check SSH Root Login (CIS 5.2.10)
# A robust check would query sshd -T, but grep is safe for homelabs
if grep -iq "^PermitRootLogin yes" /etc/ssh/sshd_config 2>/dev/null; then
    echo '  "sshd_root_login_disabled": false,' >> real_audit_results.json
else
    echo '  "sshd_root_login_disabled": true,' >> real_audit_results.json
fi

# Check default INACTIVE lockout (CIS 5.4.1.4)
INACTIVE=$(useradd -D | grep INACTIVE | cut -d= -f2)
if [ -n "$INACTIVE" ] && [ "$INACTIVE" -ge 0 ] && [ "$INACTIVE" -le 30 ]; then
    echo '  "inactive_account_lockout_days_compliant": true,' >> real_audit_results.json
else
    echo '  "inactive_account_lockout_days_compliant": false,' >> real_audit_results.json
fi

# Check X11Forwarding (CIS 5.2.6)
if grep -iq "^X11Forwarding yes" /etc/ssh/sshd_config 2>/dev/null; then
    echo '  "sshd_x11_forwarding_disabled": false' >> real_audit_results.json
else
    echo '  "sshd_x11_forwarding_disabled": true' >> real_audit_results.json
fi

# Close JSON
echo "}" >> real_audit_results.json

echo "[+] Live audit complete. Results saved to real_audit_results.json"
echo "[*] Passing payload to AI Remediation Engine..."

# Hand off to Python AI evaluator
python3 auditor.py real_audit_results.json

# AI-AUGMENTATION CONTEXT:
# Claude Code was initially used to prototype the necessary Unix commands (sshd, grep, useradd) for local checks.
# Gemini Pro was utilized to translate those directly into JSON output formatting compatible with our Python LLM engine.
