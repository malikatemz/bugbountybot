"""
bugbountybot.py - Automated recon + AI analysis for bug bounty targets.
Usage: python bugbountybot.py --target example.com
"""
import argparse, os, json, socket, requests
import anthropic
from datetime import datetime

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", ""))

def get_subdomains(domain: str) -> list[str]:
    try:
        r = requests.get(f"https://crt.sh/?q=%25.{domain}&output=json", timeout=15)
        subs = {e["name_value"].strip().lstrip("*.") for e in r.json()}
        return sorted(subs)
    except Exception:
        return []

def resolve(sub: str) -> str | None:
    try:
        return socket.gethostbyname(sub)
    except Exception:
        return None

def get_headers(url: str) -> dict:
    try:
        r = requests.head(f"https://{url}", timeout=5, allow_redirects=True)
        return dict(r.headers)
    except Exception:
        return {}

def ai_triage(findings: dict) -> str:
    summary = json.dumps(findings, indent=2)[:3000]
    msg = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=600,
        messages=[{"role": "user", "content":
            f"You are a bug bounty hunter. Review these recon findings and identify the 3 most interesting attack surfaces to investigate. Be specific about what to test and why.\n\nFindings:\n{summary}"}],
    )
    return msg.content[0].text

def recon(target: str) -> dict:
    print(f"\n[*] Starting recon on {target}...")
    findings = {"target": target, "timestamp": datetime.now().isoformat(), "subdomains": [], "headers": {}}

    print("[*] Enumerating subdomains...")
    subs = get_subdomains(target)
    for sub in subs[:30]:
        ip = resolve(sub)
        findings["subdomains"].append({"subdomain": sub, "ip": ip})
        if ip:
            print(f"  {sub} -> {ip}")

    print("\n[*] Grabbing HTTP headers...")
    findings["headers"] = get_headers(target)
    for k, v in list(findings["headers"].items())[:8]:
        print(f"  {k}: {v}")

    print("\n[*] AI triage...")
    findings["ai_analysis"] = ai_triage(findings)
    print("\n" + findings["ai_analysis"])

    out_dir = "output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = f"{out_dir}/recon_{target.replace('.','_')}.json"
    with open(out_path, "w") as f:
        json.dump(findings, f, indent=2)
    print(f"\n[*] Saved to {out_path}")
    return findings

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--target", required=True, help="Domain to recon (must be in-scope)")
    args = p.parse_args()
    recon(args.target)
