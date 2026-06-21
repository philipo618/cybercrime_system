/**
 * Cybercrime Management System - Dashboard JavaScript
 * Advanced Dashboard with Charts and UI Logic
 */

// ==========================================
// CHART INSTANCES - Keep track of created charts
// ==========================================
var chartInstances = {
    bar: null,
    pie: null,
    line: null
};

// ==========================================
// 4. BAR CHART - Monthly Complaints with ALL Statuses
// ==========================================

function initBarChart() {
    var canvas = document.getElementById('barChart');
    if (!canvas) {
        console.warn('barChart canvas not found');
        return;
    }
    
    // Destroy existing chart if it exists
    if (chartInstances.bar) {
        chartInstances.bar.destroy();
        chartInstances.bar = null;
    }
    
    var ctx = canvas.getContext('2d');
    
    // Check if data exists
    if (typeof chartMonths === 'undefined' || !chartMonths.length) {
        console.warn('Chart data not available');
        return;
    }
    
    // Prepare datasets - only include those with data
    var datasets = [];
    
    // Total Complaints - Blue
    if (chartComplaints && chartComplaints.some(function(v) { return v > 0; })) {
        datasets.push({
            label: 'Total Complaints',
            data: chartComplaints || [],
            backgroundColor: 'rgba(102, 126, 234, 0.8)',
            borderColor: '#667eea',
            borderWidth: 2,
            borderRadius: 4,
            barPercentage: 0.6
        });
    }
    
    // Pending - Yellow
    if (chartPending && chartPending.some(function(v) { return v > 0; })) {
        datasets.push({
            label: 'Pending',
            data: chartPending || [],
            backgroundColor: 'rgba(253, 203, 110, 0.8)',
            borderColor: '#fdcb6e',
            borderWidth: 2,
            borderRadius: 4,
            barPercentage: 0.6
        });
    }
    
    // Investigating - Purple
    if (chartInvestigating && chartInvestigating.some(function(v) { return v > 0; })) {
        datasets.push({
            label: 'Investigating',
            data: chartInvestigating || [],
            backgroundColor: 'rgba(108, 92, 231, 0.8)',
            borderColor: '#6c5ce7',
            borderWidth: 2,
            borderRadius: 4,
            barPercentage: 0.6
        });
    }
    
    // Resolved - Green
    if (chartResolved && chartResolved.some(function(v) { return v > 0; })) {
        datasets.push({
            label: 'Resolved',
            data: chartResolved || [],
            backgroundColor: 'rgba(0, 184, 148, 0.8)',
            borderColor: '#00b894',
            borderWidth: 2,
            borderRadius: 4,
            barPercentage: 0.6
        });
    }
    
    // Rejected - Red
    if (chartRejected && chartRejected.some(function(v) { return v > 0; })) {
        datasets.push({
            label: 'Rejected',
            data: chartRejected || [],
            backgroundColor: 'rgba(225, 112, 85, 0.8)',
            borderColor: '#e17055',
            borderWidth: 2,
            borderRadius: 4,
            barPercentage: 0.6
        });
    }
    
    // If no data, show placeholder
    if (datasets.length === 0) {
        datasets.push({
            label: 'No Data',
            data: [0, 0, 0, 0, 0, 0],
            backgroundColor: 'rgba(200, 200, 200, 0.5)',
            borderColor: '#999',
            borderWidth: 1,
            borderRadius: 4,
            barPercentage: 0.6
        });
    }
    
    chartInstances.bar = new Chart(ctx, {
        type: 'bar',
        data: {
            labels: chartMonths || [],
            datasets: datasets
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    display: datasets.length > 1,
                    position: 'top',
                    labels: {
                        usePointStyle: true,
                        padding: 20,
                        font: { size: 12, weight: '500' }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(255,255,255,0.9)',
                    titleColor: '#2d3436',
                    bodyColor: '#636e72',
                    borderColor: '#e9ecef',
                    borderWidth: 1,
                    cornerRadius: 10,
                    padding: 12
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: { 
                        stepSize: 1, 
                        font: { size: 11 } 
                    },
                    grid: { color: 'rgba(0,0,0,0.05)' }
                },
                x: {
                    grid: { display: false }
                }
            }
        }
    });
    
    console.log('Bar chart created successfully with', datasets.length, 'datasets');
}

// ==========================================
// 2. PIE CHART - Status Distribution
// ==========================================

function initPieChart() {
    var canvas = document.getElementById('pieChart');
    if (!canvas) {
        console.warn('pieChart canvas not found');
        return;
    }
    
    // Destroy existing chart if it exists
    if (chartInstances.pie) {
        chartInstances.pie.destroy();
        chartInstances.pie = null;
    }
    
    var ctx = canvas.getContext('2d');
    
    if (typeof chartStatusLabels === 'undefined' || !chartStatusLabels.length) {
        console.warn('Pie chart data not available');
        return;
    }
    
    var colors = ['#fdcb6e', '#0984e3', '#6c5ce7', '#00b894', '#e17055'];
    var labels = chartStatusLabels || [];
    var data = chartStatusData || [];
    
    var statusMap = {
        'pending': 'Pending',
        'reviewing': 'Under Review',
        'investigating': 'Investigating',
        'resolved': 'Resolved',
        'rejected': 'Rejected'
    };
    
    var readableLabels = labels.map(function(label) {
        return statusMap[label] || label;
    });
    
    chartInstances.pie = new Chart(ctx, {
        type: 'doughnut',
        data: {
            labels: readableLabels,
            datasets: [{
                data: data,
                backgroundColor: colors.slice(0, data.length),
                borderWidth: 0,
                hoverOffset: 8
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: {
                    position: 'bottom',
                    labels: {
                        padding: 12,
                        usePointStyle: true,
                        pointStyle: 'circle',
                        font: { size: 11, weight: '500' }
                    }
                },
                tooltip: {
                    backgroundColor: 'rgba(255,255,255,0.9)',
                    titleColor: '#2d3436',
                    bodyColor: '#636e72',
                    borderColor: '#e9ecef',
                    borderWidth: 1,
                    cornerRadius: 10,
                    padding: 12,
                    callbacks: {
                        label: function(context) {
                            var total = context.dataset.data.reduce(function(a, b) { return a + b; }, 0);
                            var percentage = ((context.parsed / total) * 100).toFixed(1);
                            return context.label + ': ' + context.parsed + ' (' + percentage + '%)';
                        }
                    }
                }
            },
            cutout: '70%'
        }
    });
    
    console.log('Pie chart created successfully');
}

// ==========================================
// 3. LINE CHART - Weekly Trends
// ==========================================

function initLineChart() {
    var canvas = document.getElementById('lineChart');
    if (!canvas) {
        console.warn('lineChart canvas not found');
        return;
    }
    
    // Destroy existing chart if it exists
    if (chartInstances.line) {
        chartInstances.line.destroy();
        chartInstances.line = null;
    }
    
    var ctx = canvas.getContext('2d');
    
    if (typeof chartWeekdays === 'undefined' || !chartWeekdays.length) {
        console.warn('Line chart data not available');
        return;
    }
    
    chartInstances.line = new Chart(ctx, {
        type: 'line',
        data: {
            labels: chartWeekdays || [],
            datasets: [{
                label: 'Complaints This Week',
                data: chartWeeklyData || [],
                backgroundColor: 'rgba(102, 126, 234, 0.1)',
                borderColor: '#667eea',
                borderWidth: 3,
                tension: 0.4,
                fill: true,
                pointBackgroundColor: '#667eea',
                pointBorderColor: 'white',
                pointBorderWidth: 2,
                pointRadius: 4,
                pointHoverRadius: 6
            }]
        },
        options: {
            responsive: true,
            maintainAspectRatio: true,
            plugins: {
                legend: { display: false },
                tooltip: {
                    backgroundColor: 'rgba(255,255,255,0.9)',
                    titleColor: '#2d3436',
                    bodyColor: '#636e72',
                    borderColor: '#e9ecef',
                    borderWidth: 1,
                    cornerRadius: 10,
                    padding: 12
                }
            },
            scales: {
                y: {
                    beginAtZero: true,
                    ticks: { stepSize: 1, font: { size: 11 } },
                    grid: { color: 'rgba(0,0,0,0.05)' }
                },
                x: {
                    grid: { display: false }
                }
            }
        }
    });
    
    console.log('Line chart created successfully');
}

// ==========================================
// 4. INITIALIZE ALL CHARTS
// ==========================================

function initAllCharts() {
    // Clear any existing charts
    for (var key in chartInstances) {
        if (chartInstances[key]) {
            chartInstances[key].destroy();
            chartInstances[key] = null;
        }
    }
    
    // Create charts with delay to ensure DOM is ready
    setTimeout(function() {
        initBarChart();
        initPieChart();
        initLineChart();
    }, 200);
}

// Wait for DOM to be ready
document.addEventListener('DOMContentLoaded', function() {
    console.log('DOM ready, initializing charts...');
    initAllCharts();
});

// Re-initialize when page is shown (in case of tab switching)
document.addEventListener('visibilitychange', function() {
    if (!document.hidden) {
        console.log('Page visible, reinitializing charts...');
        // Don't recreate, just ensure they exist
        if (!chartInstances.bar && !chartInstances.pie && !chartInstances.line) {
            initAllCharts();
        }
    }
});