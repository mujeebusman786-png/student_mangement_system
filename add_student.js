document.getElementById('addStudentForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const student = {
        id: document.getElementById('id').value,
        name: document.getElementById('name').value,
        department: document.getElementById('department').value,
        semester: document.getElementById('semester').value,
        email: document.getElementById('email').value
    };
    
    try {
        const response = await fetch('/api/students', {
            method: 'POST',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(student)
        });
        
        if (response.ok) {
            window.location.href = '/students';
        } else {
            const data = await response.json();
            alert(data.error || 'Error adding student');
        }
    } catch (error) {
        alert('An error occurred');
    }
});
