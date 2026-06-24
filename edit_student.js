const pathSegments = window.location.pathname.split('/');
const studentId = pathSegments[pathSegments.length - 1];

async function loadStudent() {
    try {
        const response = await fetch(`/api/students/${studentId}`);
        const student = await response.json();
        
        document.getElementById('id').value = student.id;
        document.getElementById('name').value = student.name;
        document.getElementById('department').value = student.department;
        document.getElementById('semester').value = student.semester;
        document.getElementById('email').value = student.email;
    } catch (error) {
        console.error('Error loading student:', error);
        alert('Student not found');
    }
}

document.getElementById('editStudentForm').addEventListener('submit', async function(e) {
    e.preventDefault();
    
    const student = {
        name: document.getElementById('name').value,
        department: document.getElementById('department').value,
        semester: document.getElementById('semester').value,
        email: document.getElementById('email').value
    };
    
    try {
        const response = await fetch(`/api/students/${studentId}`, {
            method: 'PUT',
            headers: { 'Content-Type': 'application/json' },
            body: JSON.stringify(student)
        });
        
        if (response.ok) {
            window.location.href = '/students';
        } else {
            alert('Error updating student');
        }
    } catch (error) {
        alert('An error occurred');
    }
});

loadStudent();
