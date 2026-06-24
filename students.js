let studentToDelete = null;
const deleteModal = document.getElementById('deleteModal');
const cancelDeleteBtn = document.getElementById('cancelDelete');
const confirmDeleteBtn = document.getElementById('confirmDelete');

async function loadStudents() {
    const loadingSpinner = document.getElementById('loading-spinner');
    const studentTable = document.getElementById('student-table');
    const tbody = document.getElementById('studentTableBody');

    try {
        const response = await fetch('/api/students');
        const students = await response.json();
        tbody.innerHTML = '';
        
        students.forEach(student => {
            const row = document.createElement('tr');
            row.innerHTML = `
                <td>${student.id}</td>
                <td>${student.name}</td>
                <td>${student.department}</td>
                <td>${student.semester}</td>
                <td>${student.email}</td>
                <td>
                    <a href="/edit-student/${student.id}" class="btn-small btn-edit">Edit</a>
                    <button class="btn-small btn-delete" onclick="showDeleteModal('${student.id}')">Delete</button>
                </td>
            `;
            tbody.appendChild(row);
        });
    } catch (error) {
        console.error('Error loading students:', error);
    } finally {
        loadingSpinner.style.display = 'none';
        studentTable.style.display = 'table';
    }
}

function showDeleteModal(id) {
    studentToDelete = id;
    deleteModal.style.display = 'block';
}

cancelDeleteBtn.addEventListener('click', () => {
    deleteModal.style.display = 'none';
    studentToDelete = null;
});

confirmDeleteBtn.addEventListener('click', async () => {
    if (studentToDelete) {
        try {
            const response = await fetch(`/api/students/${studentToDelete}`, {
                method: 'DELETE'
            });
            if (response.ok) {
                deleteModal.style.display = 'none';
                studentToDelete = null;
                loadStudents();
            }
        } catch (error) {
            console.error('Error deleting student:', error);
        }
    }
});

window.onclick = function(e) {
    if (e.target == deleteModal) {
        deleteModal.style.display = 'none';
        studentToDelete = null;
    }
}

loadStudents();
