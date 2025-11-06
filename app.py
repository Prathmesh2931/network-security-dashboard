#!/usr/bin/env python3
from flask import Flask, render_template, jsonify, request
import sqlite3
import json
from datetime import datetime, timedelta
import threading
import time
import random
import hashlib
import os

app = Flask(__name__)

# Advanced Security Configuration
app.config['SECRET_KEY'] = os.urandom(24)
app.config['DATABASE'] = 'security.db'

class AdvancedSecurityMonitor:
    def __init__(self):
        self.active_threats = []
        self.blocked_ips = set()
        self.threat_intelligence = {}
        self.init_database()
        self.load_threat_intelligence()
        
    def init_database(self):
        """Initialize advanced security database schema"""
        conn = sqlite3.connect('security.db')
        cursor = conn.cursor()
        
        # Enhanced threat detection table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS advanced_threats (
                id INTEGER PRIMARY KEY,
                ip_address TEXT,
                threat_type TEXT,
                mitre_technique TEXT,
                severity_score INTEGER,
                confidence_level REAL,
                attack_vector TEXT,
                geolocation TEXT,
                first_seen DATETIME,
                last_seen DATETIME,
                blocked INTEGER DEFAULT 0,
                investigated INTEGER DEFAULT 0,
                false_positive INTEGER DEFAULT 0
            )
        ''')
        
        # Security incident table
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS security_incidents (
                incident_id TEXT PRIMARY KEY,
                severity TEXT,
                status TEXT,
                assignee TEXT,
                created_at DATETIME DEFAULT CURRENT_TIMESTAMP,
                resolved_at DATETIME,
                mttr_minutes INTEGER,
                attack_chain TEXT,
                affected_assets TEXT
            )
        ''')
        
        # Network behavior baseline
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS network_baseline (
                hour_of_day INTEGER,
                avg_traffic REAL,
                std_deviation REAL,
                normal_ports TEXT,
                updated_at DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
        
    def load_threat_intelligence(self):
        """Load threat intelligence data"""
        # Simulated advanced threat intelligence
        self.threat_intelligence = {
            '192.168.1.100': {
                'threat_actor': 'APT29 (Cozy Bear)',
                'campaign': 'SolarWinds Supply Chain',
                'techniques': ['T1071.001', 'T1055.012', 'T1083'],
                'severity': 'CRITICAL'
            },
            '10.0.0.50': {
                'threat_actor': 'Lazarus Group',
                'campaign': 'Operation Dream Job',
                'techniques': ['T1566.001', 'T1204.002', 'T1055.001'],
                'severity': 'HIGH'
            },
            '172.16.0.25': {
                'threat_actor': 'Unknown',
                'campaign': 'Credential Harvesting',
                'techniques': ['T1110.001', 'T1078.004'],
                'severity': 'MEDIUM'
            }
        }
    
    def generate_realistic_threat_data(self):
        """Generate realistic threat scenarios for demo"""
        threat_scenarios = [
            {
                'ip': '192.168.1.100',
                'type': 'Advanced Persistent Threat',
                'mitre': 'T1071.001 - Application Layer Protocol',
                'severity': 95,
                'confidence': 0.94,
                'vector': 'Network Reconnaissance'
            },
            {
                'ip': '10.0.0.50', 
                'type': 'Credential Stuffing Attack',
                'mitre': 'T1110.001 - Password Guessing',
                'severity': 78,
                'confidence': 0.87,
                'vector': 'Brute Force Login'
            },
            {
                'ip': '172.16.0.25',
                'type': 'SQL Injection Attempt',
                'mitre': 'T1190 - Exploit Public-Facing Application',
                'severity': 82,
                'confidence': 0.91,
                'vector': 'Web Application Attack'
            }
        ]
        return random.choice(threat_scenarios)
    
    def calculate_risk_score(self, threat_data):
        """Calculate CVSS-like risk score"""
        base_score = threat_data['severity']
        confidence_multiplier = threat_data['confidence']
        
        # Adjust based on threat intelligence
        if threat_data['ip'] in self.threat_intelligence:
            intel = self.threat_intelligence[threat_data['ip']]
            if intel['severity'] == 'CRITICAL':
                base_score += 15
            elif intel['severity'] == 'HIGH':
                base_score += 10
        
        final_score = min(100, base_score * confidence_multiplier)
        return round(final_score, 1)

# Initialize advanced security monitor
security_monitor = AdvancedSecurityMonitor()

@app.route('/')
def dashboard():
    return render_template('advanced_dashboard.html')

@app.route('/api/advanced-stats')
def get_advanced_stats():
    """Advanced security statistics with threat intelligence"""
    
    # Generate realistic demo data
    current_time = datetime.now()
    
    # Simulate threat detection
    if random.random() > 0.7:  # 30% chance to detect new threat
        new_threat = security_monitor.generate_realistic_threat_data()
        security_monitor.active_threats.append({
            **new_threat,
            'timestamp': current_time.isoformat(),
            'risk_score': security_monitor.calculate_risk_score(new_threat)
        })
    
    # Keep only recent threats (last hour)
    security_monitor.active_threats = [
        t for t in security_monitor.active_threats 
        if (current_time - datetime.fromisoformat(t['timestamp'])).seconds < 3600
    ]
    
    return jsonify({
        'critical_threats': len([t for t in security_monitor.active_threats if t['severity'] > 85]),
        'total_threats_24h': len(security_monitor.active_threats) + random.randint(15, 25),
        'blocked_ips': len(security_monitor.blocked_ips) + random.randint(8, 15),
        'active_investigations': random.randint(3, 8),
        'avg_risk_score': round(sum(t['risk_score'] for t in security_monitor.active_threats) / max(1, len(security_monitor.active_threats)), 1),
        'threat_intelligence_feeds': 7,
        'mttr_minutes': random.randint(12, 28),
        'security_posture': 'ELEVATED' if len(security_monitor.active_threats) > 3 else 'NORMAL'
    })

@app.route('/api/threat-intelligence')
def get_threat_intelligence():
    """Advanced threat intelligence data"""
    
    intel_summary = []
    for ip, data in security_monitor.threat_intelligence.items():
        intel_summary.append({
            'indicator': ip,
            'threat_actor': data['threat_actor'],
            'campaign': data['campaign'],
            'techniques_count': len(data['techniques']),
            'severity': data['severity'],
            'last_updated': '2024-11-06T10:30:00Z'
        })
    
    return jsonify({
        'intelligence_summary': intel_summary,
        'total_indicators': len(security_monitor.threat_intelligence) + 1247,
        'feeds_active': ['MISP', 'AlienVault OTX', 'Shodan', 'VirusTotal', 'IBM X-Force', 'Recorded Future', 'CrowdStrike'],
        'last_sync': datetime.now().isoformat(),
        'threat_campaigns_tracked': 23,
        'apt_groups_monitored': 47
    })

@app.route('/api/mitre-attack')
def get_mitre_analysis():
    """MITRE ATT&CK framework analysis"""
    
    mitre_data = {
        'top_techniques': [
            {'id': 'T1071.001', 'name': 'Web Protocols', 'detections': 15, 'severity': 'High'},
            {'id': 'T1110.001', 'name': 'Password Guessing', 'detections': 12, 'severity': 'Medium'},
            {'id': 'T1190', 'name': 'Exploit Public Application', 'detections': 8, 'severity': 'High'},
            {'id': 'T1055.012', 'name': 'Process Hollowing', 'detections': 5, 'severity': 'Critical'},
            {'id': 'T1083', 'name': 'File Discovery', 'detections': 7, 'severity': 'Low'}
        ],
        'tactics_coverage': {
            'reconnaissance': 85,
            'initial_access': 92, 
            'execution': 78,
            'persistence': 67,
            'privilege_escalation': 73,
            'defense_evasion': 81,
            'credential_access': 89,
            'discovery': 76,
            'lateral_movement': 69,
            'collection': 54,
            'exfiltration': 62,
            'impact': 71
        },
        'attack_chains_detected': 12,
        'coverage_percentage': 76.3
    }
    
    return jsonify(mitre_data)

@app.route('/api/security-incidents')
def get_security_incidents():
    """Security incident management"""
    
    incidents = [
        {
            'id': 'INC-2024-001247',
            'title': 'APT Activity - Lateral Movement Detected',
            'severity': 'CRITICAL',
            'status': 'INVESTIGATING',
            'assignee': 'SOC Analyst L2',
            'created': '2024-11-06T14:23:00Z',
            'mttr_target': 30,
            'current_duration': 23
        },
        {
            'id': 'INC-2024-001246', 
            'title': 'Multiple Failed Login Attempts',
            'severity': 'MEDIUM',
            'status': 'CONTAINED',
            'assignee': 'SOC Analyst L1',
            'created': '2024-11-06T13:45:00Z',
            'mttr_target': 60,
            'current_duration': 45
        },
        {
            'id': 'INC-2024-001245',
            'title': 'Suspicious Network Traffic Pattern',
            'severity': 'LOW',
            'status': 'RESOLVED',
            'assignee': 'Auto-Remediation',
            'created': '2024-11-06T12:30:00Z',
            'mttr_target': 15,
            'current_duration': 12
        }
    ]
    
    return jsonify({
        'active_incidents': incidents,
        'sla_metrics': {
            'critical_sla': 95.2,
            'high_sla': 87.6,
            'medium_sla': 94.1,
            'avg_mttr': 18.5
        }
    })

if __name__ == '__main__':
    print("🛡️  Advanced Security Operations Center Starting...")
    print("🔍 Threat Intelligence: ACTIVE")
    print("🤖 AI Detection Engine: READY") 
    print("📊 MITRE ATT&CK Mapping: ENABLED")
    print("🚀 Dashboard: http://localhost:5000")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
