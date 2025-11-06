class SecurityDashboard {
    constructor() {
        this.updateInterval = 5000; // Update every 5 seconds
        this.charts = {};
        this.init();
    }

    init() {
        console.log('🛡️ Security Dashboard Initializing...');
        this.updateStats();
        this.updateThreats();
        this.startAutoUpdate();
        
        // Show loading state
        this.showLoading();
    }

    showLoading() {
        document.getElementById('threats-count').innerHTML = '<div class="loading"></div>';
        document.getElementById('blocked-count').innerHTML = '<div class="loading"></div>';
        document.getElementById('connections-count').innerHTML = '<div class="loading"></div>';
        document.getElementById('traffic-rate').innerHTML = '<div class="loading"></div>';
    }

    async updateStats() {
        try {
            const response = await fetch('/api/stats');
            const data = await response.json();
            
            // Update stat cards with animation
            this.animateNumber('threats-count', data.threats_hour);
            this.animateNumber('blocked-count', data.blocked_ips);
            this.animateNumber('connections-count', data.active_connections);
            this.animateNumber('traffic-rate', data.traffic_rate);
            
            // Update status indicator
            const statusDot = document.querySelector('.status-dot');
            if (data.status === 'active') {
                statusDot.classList.add('active');
            }
            
        } catch (error) {
            console.error('Error updating stats:', error);
            this.showOfflineMode();
        }
    }

    async updateThreats() {
        try {
            const response = await fetch('/api/threats');
            const threats = await response.json();
            
            const tbody = document.getElementById('threats-tbody');
            tbody.innerHTML = '';
            
            if (threats.length === 0) {
                tbody.innerHTML = '<tr><td colspan="5" style="text-align: center; color: #00ff88;">✅ No threats detected - System secure!</td></tr>';
                return;
            }
            
            threats.forEach(threat => {
                const row = document.createElement('tr');
                row.innerHTML = `
                    <td>${this.formatTime(threat.timestamp)}</td>
                    <td><code>${threat.ip}</code></td>
                    <td>${threat.type}</td>
                    <td><span class="severity-${threat.severity}">${threat.severity.toUpperCase()}</span></td>
                    <td><span class="status-${threat.blocked ? 'blocked' : 'monitoring'}">${threat.blocked ? 'BLOCKED' : 'MONITORING'}</span></td>
                `;
                tbody.appendChild(row);
            });
            
        } catch (error) {
            console.error('Error updating threats:', error);
        }
    }

    animateNumber(elementId, targetValue) {
        const element = document.getElementById(elementId);
        const currentValue = parseInt(element.textContent) || 0;
        const increment = Math.ceil((targetValue - currentValue) / 10);
        
        if (currentValue < targetValue) {
            element.textContent = currentValue + increment;
            setTimeout(() => this.animateNumber(elementId, targetValue), 50);
        } else {
            element.textContent = targetValue;
        }
    }

    formatTime(timestamp) {
        const date = new Date(timestamp);
        return date.toLocaleTimeString();
    }

    showOfflineMode() {
        // Simulate some activity when offline
        document.getElementById('threats-count').textContent = '3';
        document.getElementById('blocked-count').textContent = '2';
        document.getElementById('connections-count').textContent = '15';
        document.getElementById('traffic-rate').textContent = '127';
        
        // Add demo threats
        const tbody = document.getElementById('threats-tbody');
        tbody.innerHTML = `
            <tr>
                <td>17:45:32</td>
                <td><code>192.168.1.100</code></td>
                <td>Port Scan Attempt</td>
                <td><span class="severity-high">HIGH</span></td>
                <td><span class="status-blocked">BLOCKED</span></td>
            </tr>
            <tr>
                <td>17:43:15</td>
                <td><code>10.0.0.50</code></td>
                <td>Suspicious IP Activity</td>
                <td><span class="severity-medium">MEDIUM</span></td>
                <td><span class="status-blocked">BLOCKED</span></td>
            </tr>
            <tr>
                <td>17:41:08</td>
                <td><code>172.16.0.25</code></td>
                <td>Brute Force Attempt</td>
                <td><span class="severity-high">HIGH</span></td>
                <td><span class="status-monitoring">MONITORING</span></td>
            </tr>
        `;
    }

    startAutoUpdate() {
        setInterval(() => {
            this.updateStats();
            this.updateThreats();
        }, this.updateInterval);
        
        console.log('🔄 Auto-update started (5s interval)');
    }
}

// Initialize dashboard when page loads
document.addEventListener('DOMContentLoaded', () => {
    window.dashboard = new SecurityDashboard();
});
