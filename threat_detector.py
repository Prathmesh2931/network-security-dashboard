#!/usr/bin/env python3
import sqlite3
import requests
import json
from datetime import datetime
import ipaddress

class ThreatDetector:
    def __init__(self):
        self.blocked_ips = set()
        self.threat_signatures = {
            'port_scan': ['multiple_syn_packets', 'sequential_ports'],
            'ddos': ['high_packet_rate', 'multiple_sources'],
            'malware': ['known_bad_domains', 'suspicious_ports']
        }
    
    def is_private_ip(self, ip):
        """Check if IP is private/internal"""
        try:
            return ipaddress.ip_address(ip).is_private
        except:
            return False
    
    def analyze_ip_reputation(self, ip):
        """Analyze IP reputation (mock function - you can integrate real APIs)"""
        # This is a mock function - in reality you'd use services like:
        # - AbuseIPDB API
        # - VirusTotal API  
        # - AlienVault OTX
        
        suspicious_patterns = [
            '192.168.1.100',  # Example suspicious IP
            '10.0.0.50',      # Another example
        ]
        
        if ip in suspicious_patterns:
            return {
                'is_malicious': True,
                'threat_type': 'Known Bad Actor',
                'confidence': 85,
                'country': 'Unknown'
            }
        
        return {
            'is_malicious': False,
            'threat_type': None,
            'confidence': 0,
            'country': 'Unknown'
        }
    
    def detect_port_scan(self, connections):
        """Detect port scanning attempts"""
        port_scan_threshold = 10
        ip_port_count = {}
        
        for conn in connections:
            if conn['src_ip'] not in ip_port_count:
                ip_port_count[conn['src_ip']] = set()
            ip_port_count[conn['src_ip']].add(conn['dst_port'])
        
        scanners = []
        for ip, ports in ip_port_count.items():
            if len(ports) > port_scan_threshold:
                scanners.append({
                    'ip': ip,
                    'ports_scanned': len(ports),
                    'threat_level': 'high' if len(ports) > 50 else 'medium'
                })
        
        return scanners
    
    def detect_ddos(self, traffic_data):
        """Detect potential DDoS attacks"""
        packet_threshold = 1000  # packets per minute
        current_rate = sum(1 for packet in traffic_data if 
                          (datetime.now() - packet['timestamp']).seconds < 60)
        
        if current_rate > packet_threshold:
            return {
                'detected': True,
                'packet_rate': current_rate,
                'severity': 'critical' if current_rate > 5000 else 'high'
            }
        
        return {'detected': False}
    
    def block_ip(self, ip, reason):
        """Block malicious IP (mock function)"""
        self.blocked_ips.add(ip)
        
        conn = sqlite3.connect('security.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO threats (ip, threat_type, severity, description, blocked)
            VALUES (?, ?, ?, ?, ?)
        ''', (ip, 'IP Block', 'high', f"Blocked {ip}: {reason}", 1))
        conn.commit()
        conn.close()
        
        print(f"🚫 BLOCKED IP: {ip} - Reason: {reason}")
        return True
    
    def get_threat_summary(self):
        """Get summary of detected threats"""
        conn = sqlite3.connect('security.db')
        cursor = conn.cursor()
        
        cursor.execute('''
            SELECT threat_type, COUNT(*) as count, MAX(timestamp) as last_seen
            FROM threats 
            WHERE timestamp > datetime('now', '-24 hours')
            GROUP BY threat_type
        ''')
        
        threats = cursor.fetchall()
        conn.close()
        
        return [{'type': t[0], 'count': t[1], 'last_seen': t[2]} for t in threats]
