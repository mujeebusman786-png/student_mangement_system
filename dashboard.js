// Count-up animation
function countUp(element, target) {
    let current = 0;
    const increment = target / 60;
    const timer = setInterval(() => {
        current += increment;
        if (current >= target) {
            element.textContent = target;
            clearInterval(timer);
        } else {
            element.textContent = Math.ceil(current);
        }
    }, 25);
}

// Initialize chart
function initChart() {
    const ctx = document.getElementById('performance-chart').getContext('2d');
    new Chart(ctx, {
        type: 'bar',
        data: {
            labels: ['Math', 'Science', 'English', 'Computer', 'History'],
            datasets: [{
                label: 'Average Marks (%)',
                data: [85, 90, 78, 92, 80],
                backgroundColor: [
                    'rgba(30, 60, 114, 0.8)',
                    'rgba(42, 82, 152, 0.8)',
                    'rgba(30, 60, 114, 0.7)',
                    'rgba(42, 82, 152, 0.7)',
                    'rgba(30, 60, 114, 0.6)'
                ],
                borderColor: [
                    'rgba(30, 60, 114, 1)',
                    'rgba(42, 82, 152, 1)',
                    'rgba(30, 60, 114, 1)',
                    'rgba(42, 82, 152, 1)',
                    'rgba(30, 60, 114, 1)'
                ],
                borderWidth: 2,
                borderRadius: 8
            }]
        },
        options: {
            responsive: true,
            plugins: {
                legend: {
                    display: true,
                    position: 'top'
                }
            },
            animation: {
                duration: 1500,
                easing: 'easeOutQuart'
            },
            scales: {
                y: {
                    beginAtZero: true,
                    max: 100
                }
            }
        }
    });
}

async function loadTotalStudents() {
    try {
        const response = await fetch('/api/students');
        const students = await response.json();
        const studentCount = students.length;
        document.getElementById('total-students').setAttribute('data-target', studentCount);
        countUp(document.getElementById('total-students'), studentCount);
    } catch (error) {
        console.error('Error loading students:', error);
        countUp(document.getElementById('total-students'), 0);
    }
    
    // Animate other counters
    countUp(document.getElementById('total-courses'), 4);
    countUp(document.getElementById('total-results'), 85);
}

window.addEventListener('load', () => {
    loadTotalStudents();
    initChart();
});
