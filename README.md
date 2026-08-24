# IT Resilience Command Center

A portfolio-ready web application for a real-world IT operations problem: **keeping critical business services available and recoverable during cyber incidents, outages, and infrastructure failures.**

## Why this problem matters

Organizations increasingly depend on cloud platforms, identity systems, networks, SaaS applications, and interconnected vendors. That creates concentration and recovery risks. Recent industry research highlights ransomware, cloud dependency, backup/recovery readiness, and cascading outages as major resilience concerns in 2026.

This project turns those concerns into a practical IT operations workflow instead of being just a theoretical cybersecurity demo.

## What the application does

### Incident management
- Create incidents
- Categorize incidents
- Assign severity
- Track status
- Assign an owner
- Resolve incidents

### Asset resilience
- Track critical infrastructure
- Record asset criticality
- Track backup verification
- Mark backups as verified
- Assign asset ownership

### Resilience scoring
The dashboard calculates a simple portfolio risk score based on:
- Critical assets
- Unverified backups
- Active critical incidents

The scoring model is intentionally transparent and can be replaced with a more sophisticated risk model.

### Response playbook

The dashboard provides a four-stage operational workflow:

1. Identify
2. Contain
3. Recover
4. Learn

## Technology

- Python
- Flask
- SQLite
- HTML/CSS
- REST-style routes
- Automated tests with `unittest`

## Run locally

```bash
python -m venv .venv
source .venv/bin/activate
```

Windows:

```powershell
.venv\Scripts\activate
```

Install:

```bash
pip install -r requirements.txt
```

Start:

```bash
python app.py
```

Open:

```text
http://127.0.0.1:5000
```

Run tests:

```bash
python -m unittest discover -s tests
```

## Example use case

A company discovers that its VPN is failing while a critical backup job has also failed.

An IT administrator can:
1. Record the VPN incident.
2. Assign severity and ownership.
3. Identify the VPN gateway as a critical asset.
4. Notice its backup configuration has not been verified.
5. Verify the backup.
6. Resolve the incident.
7. Use the playbook to document recovery and prevention actions.

## Portfolio value

This project demonstrates practical skills relevant to:

- IT administration
- Network administration
- Incident management
- Cybersecurity operations
- Business continuity
- Disaster recovery
- Python development
- SQL/database fundamentals
- Web application development
- Troubleshooting and operational thinking

## Future roadmap

Potential production-oriented extensions:

- User authentication and role-based access control
- Email/Slack incident notifications
- Service dependency mapping
- SLA timers
- Audit logs
- CSV/PDF reporting
- Real monitoring integrations
- Cloud deployment
- AWS CloudWatch integration
- Automated backup verification
- Vulnerability/patch tracking

## Data and safety

The included incidents and assets are **synthetic demonstration data**. Do not connect this demo to production systems without implementing authentication, authorization, secrets management, logging, input validation, and security review.

## Research context

The problem focus was informed by current 2026 reporting on cyber resilience, cloud concentration risk, ransomware recovery, and operational continuity. Sources include the World Economic Forum, U.S. Government Accountability Office, Google Cloud, and IDC.
