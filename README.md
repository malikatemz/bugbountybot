# 🤖 BugBountyBot — AI-Powered Recon & Report Generator

Automated bug bounty recon pipeline with AI-generated vulnerability report drafts.
Replaces hours of manual enumeration and write-up work.

## Features
- Automated recon: subdomains, ports, endpoints, tech stack detection
- AI analysis: flags interesting findings worth investigating
- Auto-generates HackerOne/Bugcrowd-style report drafts
- Scope checker: ensures you stay in-bounds

## Setup
```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=your_key
```

## Usage
```bash
# Full recon on a target
python bugbountybot.py --target example.com --scope scope.txt

# Generate a report from findings
python report_gen.py --findings findings.json --vuln "IDOR on /api/user/{id}" --severity high

# Check if a URL is in scope
python scope_checker.py --url https://api.example.com/v2/users --scope scope.txt
```

## Output
- `output/recon_<target>.json` — all raw findings
- `output/report_<target>.md` — AI-drafted vulnerability report

## ⚠️ Legal
Only use on targets you have explicit permission to test.
Always check the program's scope before testing.

## Part of
[Cybersecurity + Automation + AI 5-Month Roadmap](https://github.com/malikatemz) — Month 4
