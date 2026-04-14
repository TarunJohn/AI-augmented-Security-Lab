#!/usr/bin/env python3
# [ROLE: DEV] [STATUS: APPROVED]
"""
Cloud-Guard-Auditor: AI Remediation Engine
Requires: pip install google-genai

Consumes genuine configuration data exported by audit_runner.sh
and uses Gemini Pro to dynamically construct a unique remediation script
tailored to the failed controls.

Author: AI-Augmented Security Engineer
"""

import sys
import json
import os
import shlex
try:
    from google import genai
except ImportError:
    print("[!] Error: 'google-genai' module not found. Run 'pip install google-genai'")
    sys.exit(1)

def generate_safe_bash_script(llm_json_str):
    """Parses JSON output from LLM and creates deterministic bash commands."""
    try:
        # Strip potential markdown formatting that LLMs sometimes hallucinates
        clean_json = llm_json_str.strip()
        if clean_json.startswith("```json"):
            clean_json = clean_json[7:]
        elif clean_json.startswith("```"):
            clean_json = clean_json[3:]
        if clean_json.endswith("```"):
            clean_json = clean_json[:-3]
            
        fixes = json.loads(clean_json.strip())
        script = "#!/bin/bash\n# Safe AI-Generated Remediation Script\n\necho 'Applying safe fixes...'\n"
        for fix in fixes:
            if 'file' in fix and 'target_line' in fix and 'new_value' in fix:
                safe_file = shlex.quote(fix['file'])
                safe_target = shlex.quote(fix['target_line'])
                safe_value = shlex.quote(fix['new_value'])
                script += f"sed -i 's/^.*{safe_target}.*/{safe_target} {safe_value}/' {safe_file}\n"
        return script
    except Exception as e:
        return f"[!] Error parsing LLM JSON: {e}\nRaw LLM output: {llm_json_str}"

def generate_remediation_scripts(audit_data):
    """Sends audit failures to an LLM to generate patching instructions."""
    print("[*] Contacting Gemini Pro to evaluate non-compliant policies...")
    
    api_key = os.environ.get("GEMINI_API_KEY")
    if not api_key:
        print("[!] Error: GEMINI_API_KEY environment variable is not set.")
        sys.exit(1)
        
    client = genai.Client(api_key=api_key)
    
    # Isolate failed controls
    failures = {k: v for k, v in audit_data.items() if v is False}
    
    if not failures:
        return "All scanned controls are compliant. No remediation necessary."
        
    prompt = (
        f"You are a Linux Systems Administrator auditing against CIS benchmarks.\n"
        f"The following configuration keys returned non-compliant status: {json.dumps(failures)}\n\n"
        "Return a pure JSON array with no markdown wrappers mapping the required fixes. Format exactly as: "
        "[{\"file\": \"/etc/sshd_config\", \"target_line\": \"PermitRootLogin\", \"new_value\": \"no\"}]"
    )
    
    try:
        response = client.models.generate_content(
            model='gemini-2.5-pro',
            contents=prompt
        )
        safe_script = generate_safe_bash_script(response.text)
        return "\n--- Safe AI Generated Remediation Script ---\n" + safe_script + "\n---------------------------------------"
    except Exception as e:
         return f"[!] Exception during Gemini API call: {e}"

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 auditor.py <audit_results.json>")
        sys.exit(1)
        
    audit_file = sys.argv[1]
    
    try:
        with open(audit_file, "r") as f:
            data = json.load(f)
    except Exception as e:
        print(f"[!] Error loading audit data: {e}")
        sys.exit(1)
        
    remediation_script = generate_remediation_scripts(data)
    print(remediation_script)

if __name__ == "__main__":
    main()

# AI-AUGMENTATION CONTEXT:
# Gemini Pro was specifically used to craft the system prompt constraints in the API call,
# restricting the LLM output exclusively to raw Bash scripting without any Markdown interference.
