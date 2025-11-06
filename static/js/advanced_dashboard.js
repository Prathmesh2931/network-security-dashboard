class AdvancedSOC {
    constructor() {
        this.updateInterval = 3000; // 3 seconds for demo
        this.alertShown = false;
        this.init();
    }

    init() {
        console.log('🛡️ Advanced SOC Dashboard Initializing...');
        this.updateClock();
        this.updateAllData();
        this.startAutoUpdate();
        this.simulateRealTimeActivity();
        
        // Show critical alert occasionally
        setTimeout(() => this.showCriticalAlert(), 15000);
    }

    updateClock() {
        const now = new Date();
        const timeString = now.toLocaleString('en-US', {
            hour12: false,
            year: 'numeric',
            month: '2-digit',
            day: '2-digit',
            hour: '2-digit',
            minute: '2-digit',
            second: '2-digit'
        });
        document.getElementById('current-time').textContent = timeString;
    }

    async updateAllData() {
        try {
            await Promise.all([
                this.updateAdvancedStats(),
                this.updateThreatIntelligence(),
                this.updateMitreAnalysis(),
                this.updateSecurityIncidents()
            ]);
        } catch (error) {
            console.log('Using simulated data for demo');
            this.simulateData();
        }
    }

    async updateAdvancedStats() {
        try {
            const response = await fetch('/api/advanced-stats');
            const data = await response.json();
            
            this.animateMetric('critical-threats', data.critical_threats);
            this.animateMetric('intel-indicators', data.total_threats_24h);
            this.animateMetric('active-investigations', data.active_investigations);
            this.animateMetric('risk-score', data.avg_risk_score);
            this.animateMetric('mttr-minutes', data.mttr_minutes);
            this.animateMetric('blocked-ips', data.blocked_ips);
            
            // Update threat level
            const threatLevel = document.getElementById('threat-level');
            threatLevel.textContent = data.security_posture;
            threatLevel.className = `threat-level ${data.security_posture}`;
            
        } catch (error) {
            console.error('Stats update error:', error);
        }
    }

    async updateThreatIntelligence() {
        try {
            const response = await fetch('/api/threat-intelligence');
            const data = await response.json();
            
            const intelFeed = document.getElementById('intel-feed');
            if (intelFeed && data.intelligence_summary) {
                intelFeed.innerHTML = data.intelligence_summary.slice(0, 3).map(intel => `
                    <div class="intel-item">
                        <div class="actor">${intel.threat_actor}</div>
                        <div class="campaign">${intel.campaign}</div>
                        <div class="severity ${intel.severity.toLowerCase()}">${intel.severity}</div>
                    </div>
                `).join('');
            }
            
        } catch (error) {
            console.error('Threat intel update error:', error);
        }
    }

    async updateMitreAnalysis() {
        try {
            const response = await fetch('/api/mitre-attack');
            const data = await response.json();
            
            // Update MITRE coverage bars
            if (data.tactics_coverage) {
                Object.keys(data.tactics_coverage).forEach(tactic => {
                    const tacticElement = document.querySelector(`[data-tactic="${tactic}"]`);
                    if (tacticElement) {
                        const coverage = data.tactics_coverage[tactic];
                        const fillBar = tacticElement.querySelector('.coverage-fill');
                        if (fillBar) {
                            fillBar.style.width = `${coverage}%`;
                        }
                    }
                });
            }
            
        } catch (error) {
            console.error('MITRE update error:', error);
        }
    }

    async updateSecurityIncidents() {
        try {
            const response = await fetch('/api/security-incidents');
            const data = await response.json();
            
            const tbody = document.getElementById('incidents-tbody');
            if (tbody && data.active_incidents) {
                tbody.innerHTML = data.active_incidents.map(incident => `
                    <tr>
                        <td><code>${incident.id}</code></td>
                        <td>${incident.title}</td>
                        <td><span class="severity-badge ${incident.severity}">${incident.severity}</span></td>
                        <td><span class="status-badge ${incident.status}">${incident.status}</span></td>
                        <td>${incident.assignee}</td>
                        <td>${incident.current_duration}m</td>
                        <td>${incident.current_duration < incident.mttr_target ? '✅ On Track' : '⚠️ At Risk'}</td>
                    </tr>
                `).join('');
            }
            
        } catch (error) {
            console.error('Incidents update error:', error);
        }
    }

    simulateData() {
        // Fallback simulation for demo purposes
        this.animateMetric('critical-threats', Math.floor(Math.random() * 5) + 1);
        this.animateMetric('intel-indicators', 1247 + Math.floor(Math.random() * 50));
        this.animateMetric('active-investigations', Math.floor(Math.random() * 8) + 2);
        this.animateMetric('risk-score', (70 + Math.random() * 25).toFixed(1));
        this.animateMetric('mttr-minutes', Math.floor(Math.random() * 20) + 15);
        this.animateMetric('blocked-ips', Math.floor(Math.random() * 15) + 20);
        
        // Simulate incidents
        const tbody = document.getElementById('incidents-tbody');
        if (tbody) {
            tbody.innerHTML = `
                <tr>
                    <td><code>INC-2024-001247</code></td>
                    <td>APT Activity - Lateral Movement Detected</td>
                    <td><span class="severity-badge CRITICAL">CRITICAL</span></td>
                    <td><span class="status-badge INVESTIGATING">INVESTIGATING</span></td>
                    <td>SOC Analyst L2</td>
                    <td>23m</td>
                    <td>✅ On Track</td>
                </tr>
                <tr>
                    <td><code>INC-2024-001246</code></td>
                    <td>Multiple Failed Login Attempts</td>
                    <td><span class="severity-badge MEDIUM">MEDIUM</span></td>
                    <td><span class="status-badge CONTAINED">CONTAINED</span></td>
                    <td>SOC Analyst L1</td>
                    <td>45m</td>
                    <td>✅ On Track</td>
                </tr>
                <tr>
                    <td><code>INC-2024-001245</code></td>
                    <td>Suspicious Network Traffic Pattern</td>
                    <td><span class="severity-badge MEDIUM">MEDIUM</span></td>
                    <td><span class="status-badge RESOLVED">RESOLVED</span></td>
                    <td>Auto-Remediation</td>
                    <td>12m</td>
                    <td>✅ Resolved</td>
                </tr>
            `;
        }
    }

    animateMetric(elementId, targetValue) {
        const element = document.getElementById(elementId);
        if (!element) return;
        
        const currentValue = parseFloat(element.textContent) || 0;
        const increment = (targetValue - currentValue) / 20;
        
        let current = currentValue;
        const animation = setInterval(() => {
            current += increment;
            if ((increment > 0 && current >= targetValue) || (increment < 0 && current <= targetValue)) {
                current = targetValue;
                clearInterval(animation);
            }
            
            if (elementId === 'risk-score') {
                element.textContent = current.toFixed(1);
            } else {
                element.textContent = Math.round(current).toLocaleString();
            }
        }, 50);
    }

    showCriticalAlert() {
        if (this.alertShown) return;
        
        const alertBanner = document.getElementById('alert-banner');
        const alertText = document.getElementById('alert-text');
        
        const alerts = [
            'CRITICAL: APT Activity Detected - Immediate Response Required',
            'HIGH: Credential Stuffing Attack in Progress - 15 IPs Blocked',
            'MEDIUM: Unusual Network Traffic Pattern Detected - Investigating'
        ];
        
        alertText.textContent = alerts[Math.floor(Math.random() * alerts.length)];
        alertBanner.style.display = 'flex';
        this.alertShown = true;
        
        // Auto-hide after 10 seconds
        setTimeout(() => this.hideAlert(), 10000);
    }

    hideAlert() {
        const alertBanner = document.getElementById('alert-banner');
        alertBanner.style.display = 'none';
        this.alertShown = false;
    }

    simulateRealTimeActivity() {
        // Simulate real-time threat detection
        setInterval(() => {
            const indicators = document.querySelectorAll('.indicator.active');
            indicators.forEach(indicator => {
                indicator.style.opacity = '0.5';
                setTimeout(() => {
                    indicator.style.opacity = '1';
                }, 200);
            });
        }, 5000);
    }

    startAutoUpdate() {
        setInterval(() => {
            this.updateClock();
            this.updateAllData();
        }, this.updateInterval);
        
        // Update clock every second
        setInterval(() => this.updateClock(), 1000);
        
        console.log('🔄 Auto-update enabled (3s interval)');
    }
}

// Global function for alert close button
function hideAlert() {
    document.getElementById('alert-banner').style.display = 'none';
}

// Initialize Advanced SOC Dashboard
document.addEventListener('DOMContentLoaded', () => {
    window.advancedSOC = new AdvancedSOC();
    console.log('🚀 Advanced SOC Dashboard Ready!');
});
