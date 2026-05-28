"""
report_gen.py - Generate a HackerOne-style vulnerability report draft.
Usage: python report_gen.py --vuln "IDOR on /api/users/{id}" --severity high --target example.com
"""
import argparse, os
import anthropic

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", ""))

SYSTEM = """You are an expert bug bounty hunter writing a vulnerability report.
Generate a complete, professional report with these sections:
## Summary
## Vulnerability Details
## Steps to Reproduce
## Impact
## Recommended Fix
## References

Be specific, technical, and clear. Use placeholder values like `<TARGET>` where needed.
Format for HackerOne submission."""

def generate_report(vuln: str, severity: str, target: str) -> str:
    prompt = f"Write a bug bounty report for:\nTarget: {target}\nVulnerability: {vuln}\nSeverity: {severity}"
    msg = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=1500,
        system=SYSTEM,
        messages=[{"role": "user", "content": prompt}],
    )
    return msg.content[0].text

if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--vuln", required=True)
    p.add_argument("--severity", default="medium", choices=["critical","high","medium","low","info"])
    p.add_argument("--target", default="target.com")
    p.add_argument("--out")
    args = p.parse_args()
    report = generate_report(args.vuln, args.severity, args.target)
    print("\n" + report)
    if args.out:
        with open(args.out, "w") as f:
            f.write(report)
        print(f"\nSaved to {args.out}")
