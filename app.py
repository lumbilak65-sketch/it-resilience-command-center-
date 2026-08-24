from flask import Flask, render_template, request, redirect, url_for, flash
import sqlite3
from datetime import datetime

app = Flask(__name__)
app.secret_key = "portfolio-demo-key"
DB = "resilience.db"

def get_db():
    conn = sqlite3.connect(DB)
    conn.row_factory = sqlite3.Row
    return conn

def init_db():
    conn = get_db()
    conn.executescript("""
    CREATE TABLE IF NOT EXISTS incidents (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        title TEXT NOT NULL,
        category TEXT NOT NULL,
        severity TEXT NOT NULL,
        status TEXT NOT NULL,
        affected_service TEXT NOT NULL,
        owner TEXT NOT NULL,
        created_at TEXT NOT NULL
    );

    CREATE TABLE IF NOT EXISTS assets (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        name TEXT NOT NULL,
        asset_type TEXT NOT NULL,
        criticality TEXT NOT NULL,
        backup_status TEXT NOT NULL,
        owner TEXT NOT NULL
    );
    """)
    if conn.execute("SELECT COUNT(*) FROM incidents").fetchone()[0] == 0:
        conn.executemany("""
        INSERT INTO incidents
        (title, category, severity, status, affected_service, owner, created_at)
        VALUES (?, ?, ?, ?, ?, ?, ?)
        """, [
            ("VPN authentication failures", "Network", "High", "Investigating", "Remote Access", "Network Team", "2026-08-24 09:12"),
            ("Backup job failed", "Recovery", "Critical", "Open", "Backup Infrastructure", "Infrastructure Team", "2026-08-24 08:41"),
            ("Suspicious login activity", "Security", "High", "Contained", "Identity Platform", "Security Team", "2026-08-23 16:20"),
        ])
    if conn.execute("SELECT COUNT(*) FROM assets").fetchone()[0] == 0:
        conn.executemany("""
        INSERT INTO assets (name, asset_type, criticality, backup_status, owner)
        VALUES (?, ?, ?, ?, ?)
        """, [
            ("Active Directory", "Identity", "Critical", "Verified", "Infrastructure"),
            ("File Server 01", "Server", "High", "Verified", "Infrastructure"),
            ("VPN Gateway", "Network", "High", "Not Verified", "Network"),
            ("Finance Database", "Database", "Critical", "Verified", "Database"),
            ("HR SaaS Platform", "SaaS", "Medium", "Vendor Managed", "Applications"),
        ])
    conn.commit()
    conn.close()

def risk_score():
    conn = get_db()
    critical_assets = conn.execute("SELECT COUNT(*) FROM assets WHERE criticality='Critical'").fetchone()[0]
    unverified = conn.execute("SELECT COUNT(*) FROM assets WHERE backup_status='Not Verified'").fetchone()[0]
    open_critical = conn.execute(
        "SELECT COUNT(*) FROM incidents WHERE severity='Critical' AND status NOT IN ('Resolved')"
    ).fetchone()[0]
    conn.close()
    score = 100 - min(100, critical_assets * 5 + unverified * 15 + open_critical * 20)
    return max(score, 0)

@app.route("/")
def dashboard():
    conn = get_db()
    incidents = conn.execute("SELECT * FROM incidents ORDER BY id DESC").fetchall()
    assets = conn.execute("SELECT * FROM assets ORDER BY criticality DESC").fetchall()
    stats = {
        "incidents": len(incidents),
        "open": sum(i["status"] not in ("Resolved", "Contained") for i in incidents),
        "critical": sum(i["severity"] == "Critical" and i["status"] != "Resolved" for i in incidents),
        "unverified": sum(a["backup_status"] == "Not Verified" for a in assets),
    }
    conn.close()
    return render_template("dashboard.html", incidents=incidents, assets=assets, stats=stats, score=risk_score())

@app.route("/incidents/new", methods=["GET", "POST"])
def new_incident():
    if request.method == "POST":
        title = request.form["title"].strip()
        if not title:
            flash("Incident title is required.", "error")
            return redirect(url_for("new_incident"))
        conn = get_db()
        conn.execute("""
            INSERT INTO incidents
            (title, category, severity, status, affected_service, owner, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            title, request.form["category"], request.form["severity"],
            "Open", request.form["affected_service"],
            request.form["owner"], datetime.now().strftime("%Y-%m-%d %H:%M")
        ))
        conn.commit()
        conn.close()
        flash("Incident created.", "success")
        return redirect(url_for("dashboard"))
    return render_template("incident_form.html")

@app.route("/incidents/<int:incident_id>/resolve", methods=["POST"])
def resolve_incident(incident_id):
    conn = get_db()
    conn.execute("UPDATE incidents SET status='Resolved' WHERE id=?", (incident_id,))
    conn.commit()
    conn.close()
    flash("Incident marked as resolved.", "success")
    return redirect(url_for("dashboard"))

@app.route("/assets/new", methods=["GET", "POST"])
def new_asset():
    if request.method == "POST":
        conn = get_db()
        conn.execute("""
            INSERT INTO assets (name, asset_type, criticality, backup_status, owner)
            VALUES (?, ?, ?, ?, ?)
        """, (
            request.form["name"], request.form["asset_type"],
            request.form["criticality"], request.form["backup_status"],
            request.form["owner"]
        ))
        conn.commit()
        conn.close()
        flash("Asset added.", "success")
        return redirect(url_for("dashboard"))
    return render_template("asset_form.html")

@app.route("/assets/<int:asset_id>/verify-backup", methods=["POST"])
def verify_backup(asset_id):
    conn = get_db()
    conn.execute("UPDATE assets SET backup_status='Verified' WHERE id=?", (asset_id,))
    conn.commit()
    conn.close()
    flash("Backup status verified.", "success")
    return redirect(url_for("dashboard"))

if __name__ == "__main__":
    init_db()
    app.run(debug=True)
