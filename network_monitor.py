#!/usr/bin/env python3
import psutil
import time
import sqlite3
from datetime import datetime
import json
import socket
from scapy.all import *

class NetworkMonitor:
    def __init__(self):
        self.is_monitoring = False
        self.traffic_data = []
        self.init_database()
        
    def init_database(self):
        conn = sqlite3.connect('security.db')
        cursor = conn.cursor()
        
        # Create tables
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS network_traffic (
                id INTEGER PRIMARY KEY,
                src_ip TEXT,
                dst_ip TEXT,
                src_port INTEGER,
                dst_port INTEGER,
                protocol TEXT,
                bytes_sent INTEGER,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        cursor.execute('''
            CREATE TABLE IF NOT EXISTS threats (
                id INTEGER PRIMARY KEY,
                ip TEXT,
                threat_type TEXT,
                severity TEXT,
                description TEXT,
                blocked INTEGER DEFAULT 0,
                timestamp DATETIME DEFAULT CURRENT_TIMESTAMP
            )
        ''')
        
        conn.commit()
        conn.close()
    
    def get_active_connections(self):
        """Get current active network connections"""
        connections = psutil.net_connections(kind='inet')
        active_count = len([c for c in connections if c.status == 'ESTABLISHED'])
        return active_count
    
    def get_network_interfaces(self):
        """Get network interface statistics"""
        stats = psutil.net_io_counters(pernic=True)
        return stats
    
    def monitor_traffic(self, packet):
        """Monitor network packets"""
        try:
            if IP in packet:
                src_ip = packet[IP].src
                dst_ip = packet[IP].dst
                protocol = packet[IP].proto
                
                # Log to database
                conn = sqlite3.connect('security.db')
                cursor = conn.cursor()
                cursor.execute('''
                    INSERT INTO network_traffic (src_ip, dst_ip, protocol, bytes_sent)
                    VALUES (?, ?, ?, ?)
                ''', (src_ip, dst_ip, str(protocol), len(packet)))
                conn.commit()
                conn.close()
                
                # Check for threats
                self.check_for_threats(src_ip, dst_ip, packet)
                
        except Exception as e:
            print(f"Error monitoring packet: {e}")
    
    def check_for_threats(self, src_ip, dst_ip, packet):
        """Basic threat detection"""
        threat_detected = False
        threat_type = ""
        severity = "low"
        
        # Check for port scanning
        if TCP in packet:
            flags = packet[TCP].flags
            if flags == 2:  # SYN flag only - potential port scan
                threat_detected = True
                threat_type = "Port Scan Attempt"
                severity = "medium"
        
        # Check for suspicious IPs (you can add your own IP blacklist)
        suspicious_ips = ['192.168.1.100', '10.0.0.50']  # Example suspicious IPs
        if src_ip in suspicious_ips:
            threat_detected = True
            threat_type = "Suspicious IP Activity"
            severity = "high"
        
        if threat_detected:
            self.log_threat(src_ip, threat_type, severity)
    
    def log_threat(self, ip, threat_type, severity):
        """Log detected threat to database"""
        conn = sqlite3.connect('security.db')
        cursor = conn.cursor()
        cursor.execute('''
            INSERT INTO threats (ip, threat_type, severity, description, blocked)
            VALUES (?, ?, ?, ?, ?)
        ''', (ip, threat_type, severity, f"{threat_type} detected from {ip}", 1))
        conn.commit()
        conn.close()
        print(f"🚨 THREAT DETECTED: {threat_type} from {ip} - Severity: {severity}")
    
    def start_monitoring(self):
        """Start network monitoring"""
        print("🔍 Starting Network Security Monitor...")
        self.is_monitoring = True
        try:
            sniff(prn=self.monitor_traffic, store=0)
        except Exception as e:
            print(f"Error starting packet capture: {e}")
            print("Note: Run with sudo for full packet capture capabilities")
    
    def get_traffic_stats(self):
        """Get traffic statistics for dashboard"""
        conn = sqlite3.connect('security.db')
        cursor = conn.cursor()
        
        # Get traffic by hour for last 24 hours
        cursor.execute('''
            SELECT 
                strftime('%H', timestamp) as hour,
                COUNT(*) as packet_count
            FROM network_traffic 
            WHERE timestamp > datetime('now', '-24 hours')
            GROUP BY strftime('%H', timestamp)
            ORDER BY hour
        ''')
        
        traffic_data = cursor.fetchall()
        conn.close()
        
        return {
            'hourly_traffic': [{'hour': row[0], 'count': row[1]} for row in traffic_data],
            'total_packets': len(traffic_data)
        }
