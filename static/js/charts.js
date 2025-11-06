class SecurityCharts {
    constructor() {
        this.trafficChart = null;
        this.threatChart = null;
        this.init();
    }

    init() {
        this.createTrafficChart();
        this.createThreatChart();
        this.startChartUpdates();
    }

    createTrafficChart() {
        const ctx = document.getElementById('trafficChart').getContext('2d');
        
        this.trafficChart = new Chart(ctx, {
            type: 'line',
            data: {
                labels: this.generateHourLabels(),
                datasets: [{
                    label: 'Network Traffic',
                    data: this.generateSampleTrafficData(),
                    borderColor: '#00f5ff',
                    backgroundColor: 'rgba(0, 245, 255, 0.1)',
                    borderWidth: 3,
                    fill: true,
                    tension: 0.4,
                    pointBackgroundColor: '#00f5ff',
                    pointBorderColor: '#ffffff',
                    pointBorderWidth: 2,
                    pointRadius: 6,
                    pointHoverRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        labels: {
                            color: '#ffffff',
                            font: {
                                size: 14
                            }
                        }
                    }
                },
                scales: {
                    x: {
                        ticks: {
                            color: '#cccccc'
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        }
                    },
                    y: {
                        ticks: {
                            color: '#cccccc'
                        },
                        grid: {
                            color: 'rgba(255, 255, 255, 0.1)'
                        }
                    }
                }
            }
        });
    }

    createThreatChart() {
        const ctx = document.getElementById('threatChart').getContext('2d');
        
        this.threatChart = new Chart(ctx, {
            type: 'doughnut',
            data: {
                labels: ['Port Scans', 'Malware', 'Brute Force', 'DDoS', 'Clean'],
                datasets: [{
                    data: [25, 15, 10, 5, 45],
                    backgroundColor: [
                        '#ff4757',
                        '#ff6b35', 
                        '#ffa502',
                        '#ff3838',
                        '#00ff88'
                    ],
                    borderColor: '#ffffff',
                    borderWidth: 2
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: {
                    legend: {
                        position: 'bottom',
                        labels: {
                            color: '#ffffff',
                            padding: 20,
                            font: {
                                size: 12
                            }
                        }
                    }
                }
            }
        });
    }

    generateHourLabels() {
        const labels = [];
        const now = new Date();
        
        for (let i = 23; i >= 0; i--) {
            const hour = new Date(now.getTime() - (i * 60 * 60 * 1000));
            labels.push(hour.getHours().toString().padStart(2, '0') + ':00');
        }
        
        return labels;
    }

    generateSampleTrafficData() {
        const data = [];
        for (let i = 0; i < 24; i++) {
            // Generate realistic-looking traffic data
            const baseTraffic = 50;
            const variation = Math.random() * 100;
            const timeOfDay = i;
            
            // Higher traffic during business hours
            let multiplier = 1;
            if (timeOfDay >= 9 && timeOfDay <= 17) {
                multiplier = 2.5;
            } else if (timeOfDay >= 18 && timeOfDay <= 22) {
                multiplier = 1.8;
            }
            
            data.push(Math.floor((baseTraffic + variation) * multiplier));
        }
        return data;
    }

    async updateTrafficChart() {
        try {
            const response = await fetch('/api/traffic');
            const data = await response.json();
            
            if (data.hourly_traffic && data.hourly_traffic.length > 0) {
                const labels = data.hourly_traffic.map(item => item.hour + ':00');
                const values = data.hourly_traffic.map(item => item.count);
                
                this.trafficChart.data.labels = labels;
                this.trafficChart.data.datasets[0].data = values;
                this.trafficChart.update();
            }
        } catch (error) {
            console.log('Using simulated traffic data');
            // Keep using simulated data if API is not available
        }
    }

    updateThreatChart() {
        // Simulate some threat data changes
        const data = this.threatChart.data.datasets[0].data;
        for (let i = 0; i < data.length - 1; i++) {
            data[i] += Math.floor((Math.random() - 0.5) * 5);
            if (data[i] < 0) data[i] = 0;
        }
        this.threatChart.update();
    }

    startChartUpdates() {
        // Update charts every 30 seconds
        setInterval(() => {
            this.updateTrafficChart();
            this.updateThreatChart();
        }, 30000);
    }
}

// Initialize charts when page loads
document.addEventListener('DOMContentLoaded', () => {
    window.charts = new SecurityCharts();
});
